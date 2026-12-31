#!/usr/bin/env python3
"""Probe question-bank / practice API endpoints for 10 NEET practice sites.

For each target site: fetch the NEET landing page with a browser TLS
fingerprint (curl_cffi Chrome impersonation when available, else
urllib), extract script bundle URLs, then grep the bundles for
API base assignments, absolute API URLs and quoted paths mentioning
questions/practice/tests/mocks. Finally probes a small set of
read-only GET candidates per site (same-domain /api guesses plus any
discovered absolute question-bank URLs without template placeholders).

Unauthenticated only. Write/auth endpoints that appear in bundles are
listed from source but never called. No credentials are used.
"""

from __future__ import annotations

import re
import urllib.error
import urllib.parse
import urllib.request

TIMEOUT = 25
MAX_BUNDLES_PER_SITE = 22
MAX_BYTES = 2_500_000
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/137.0.0.0 Safari/537.36"
)
HEADERS = {"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}

TARGETS: list[tuple[str, str]] = [
    ("NTA ExamPrepKaro", "https://examprepkaro.nta.gov.in/"),
    ("Embibe", "https://www.embibe.com/exams/neet"),
    ("ALLEN", "https://allen.in/neet"),
    ("Aakash Digital", "https://aakashdigital.com/neet"),
    ("Physics Wallah", "https://www.pw.live/neet"),
    ("Vedantu", "https://www.vedantu.com/neet"),
    ("Unacademy", "https://unacademy.com/goal/neet-ug"),
    ("Careers360", "https://www.careers360.com/exams/neet"),
    ("Doubtnut", "https://www.doubtnut.com/neet"),
    ("NEETshala", "https://neetshala.com/"),
]

NOISE_HOSTS = (
    "googletagmanager.com",
    "google-analytics.com",
    "fonts.googleapis.com",
    "fonts.gstatic.com",
    "facebook.net",
    "connect.facebook.net",
    "sentry.io",
    "w3.org",
    "schema.org",
    "twitter.com",
    "youtube.com",
    "instagram.com",
    "linkedin.com",
    "tiktok.com",
)
KEYWORDS_RE = re.compile(
    r"(question|practice|mock|quiz|test-series|testseries|mcq)", re.I
)


def fetch(url: str, impersonate: bool, accept: str = "text/html,*/*") -> tuple[int, str, str]:
    headers = dict(HEADERS, Accept=accept)
    try:
        if impersonate:
            from curl_cffi import requests as imp_requests

            response = imp_requests.get(
                url, headers=headers, impersonate="chrome", timeout=TIMEOUT
            )
            return response.status_code, response.headers.get("content-type", ""), response.text or ""
        request = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            body = response.read(MAX_BYTES).decode("utf-8-sig", "replace")
            return response.status, response.headers.get("Content-Type", ""), body
    except urllib.error.HTTPError as error:
        return error.code, "", error.read(4096).decode("utf-8-sig", "replace")
    except Exception as error:
        return 0, "", str(error)


def short(text: str, limit: int = 180) -> str:
    return " ".join(text.split())[:limit]


def api_refs(text: str) -> tuple[list[str], list[str]]:
    """Return (absolute api-like URLs, quoted api paths)."""
    urls: set[str] = set()
    for match in re.finditer(r"https?://[^\s\"'`<>\\]+", text):
        url = match.group(0).rstrip("),;")
        host = urllib.parse.urlsplit(url).netloc
        if any(noise in host for noise in NOISE_HOSTS):
            continue
        if "api" in url or KEYWORDS_RE.search(url):
            urls.add(url)
    paths: set[str] = set()
    for match in re.finditer(r"""["'`]([^"'`\s]{2,120})["'`]""", text):
        candidate = match.group(1)
        if candidate.startswith(("/", "http")) and KEYWORDS_RE.search(candidate):
            if "api" in candidate or "/v1/" in candidate or candidate.startswith("/api"):
                paths.add(candidate)
    return sorted(urls), sorted(paths)


def base_assignments(text: str) -> list[str]:
    found: list[str] = []
    for match in re.finditer(r'([A-Za-z_$][\w$]{0,20})\s*=\s*"(https?://[^"]+)"', text):
        found.append(f'{match.group(1)} = {match.group(2)}')
    for match in re.finditer(r"([A-Za-z_$][\w$]{0,20})\s*=\s*`(https?://[^`]+)`", text):
        found.append(f"{match.group(1)} = `{match.group(2)}`")
    return found[:15]


def probe_site(name: str, start_url: str, impersonate: bool) -> None:
    print(f"\n{'=' * 78}\nSITE {name}  start={start_url}")
    status, ctype, html = fetch(start_url, impersonate)
    print(f"GET start -> HTTP {status} {ctype[:40]} ({len(html)} bytes)")
    if not html:
        print("  (no HTML fetched; skipping bundle scan)")
        return

    domain = urllib.parse.urlsplit(start_url).netloc.replace("www.", "")
    script_srcs = [
        urllib.parse.urljoin(start_url, src)
        for src in re.findall(r'<script[^>]+src="([^"]+)"', html)
    ]
    # Prioritise bundles whose names hint at question/test/api code.
    script_srcs.sort(
        key=lambda u: 0
        if KEYWORDS_RE.search(u) or "api" in u
        else 1
    )
    script_srcs = script_srcs[:MAX_BUNDLES_PER_SITE]
    print(f"Bundles scanned: {len(script_srcs)}")

    hosts: set[str] = set()
    bases: list[str] = []
    abs_urls: set[str] = set()
    paths: set[str] = set()
    contexts: list[str] = []

    for src in script_srcs:
        bstatus, _bt, js = fetch(src, impersonate, accept="*/*")
        if bstatus != 200 or not js:
            continue
        for url_match in re.finditer(r"https?://[A-Za-z0-9.\-]+", js):
            hosts.add(urllib.parse.urlsplit(url_match.group(0)).netloc)
        bases.extend(base_assignments(js))
        urls, pths = api_refs(js)
        abs_urls.update(urls)
        paths.update(pths)
        for kw in ("question-bank", "questionBank", "practice-questions", "/questions", "mock-test"):
            pos = js.lower().find(kw.lower())
            if pos >= 0 and len(contexts) < 6:
                contexts.append(short(js[max(0, pos - 90) : pos + 160], 260))

    interesting_hosts = sorted(
        h
        for h in hosts
        if "api" in h or domain.split(".")[0] in h
    )
    print(f"API-like hosts: {interesting_hosts[:12]}")
    if bases:
        print("Base assignments:")
        for base in bases[:10]:
            print(f"  {base}")
    print("Absolute API/question URLs in bundles:")
    for url in sorted(abs_urls)[:25]:
        print(f"  {url}")
    print("Quoted API paths in bundles:")
    for path in sorted(paths)[:25]:
        print(f"  {path}")
    if contexts:
        print("Keyword contexts:")
        for ctx in contexts:
            print(f"  ...{ctx}")

    print("Read-only GET probes:")
    probe_urls: list[str] = [
        f"https://{domain}/api/health",
        f"https://{domain}/api/questions",
        f"https://{domain}/api/v1/questions",
        f"https://{domain}/api/practice-questions",
        f"https://{domain}/api/neet/questions",
        f"https://{domain}/api/mock-tests",
    ]
    for url in sorted(abs_urls):
        if "${" not in url and KEYWORDS_RE.search(url) and "api" in url:
            probe_urls.append(url)
        if len(probe_urls) >= 14:
            break
    # Second-pass candidates: exact paths/hosts discovered in bundles
    # during the first pass (read-only GETs only; no submit/write paths).
    extra = {
        "NTA ExamPrepKaro": [
            "https://abhyas-be.nta.gov.in/",
            "https://abhyas-be.nta.gov.in/api/health",
        ],
        "Embibe": [
            "https://api.embibe.com/",
            "https://api.embibe.com/api/health",
        ],
        "Physics Wallah": [
            "https://api.penpencil.co/",
            "https://api.penpencil.co/gcms-svc",
            "https://admin-api.penpencil.co/v1/admin/gcms-svc",
            "https://unleash-edge-prod.penpencil.co/api/frontend",
        ],
        "Vedantu": [
            "https://www.vedantu.com/api/v1/quiz/open/topic/",
            "https://www.vedantu.com/api/v1/quiz/open/questionSet/",
            "https://www.vedantu.com/api/v1/quiz/open/recommendations?quizId=1",
            "https://www.vedantu.com/neet/neet-previous-year-question-paper",
        ],
        "Unacademy": [
            "https://api.unacademy.com/",
            "https://live-quiz.unacademy.com/",
            "https://api.unacademy.com/api/v1/questions",
        ],
        "Careers360": [
            "https://www.careers360.com/api/1/previous-year-questions/",
            "https://www.careers360.com/api/2/qna-questions/",
            "https://www.careers360.com/api/1/qna-ask-question/",
        ],
        "NEETshala": [
            "https://neetshala.com/api/",
            "https://api.neetshala.com/",
        ],
        "Doubtnut": [
            "https://api.doubtnut.com/",
            "https://www.doubtnut.com/api/v1/questions",
        ],
    }
    probe_urls.extend(extra.get(name, []))

    seen: set[str] = set()
    for url in probe_urls:
        if url in seen:
            continue
        seen.add(url)
        pstatus, pctype, body = fetch(url, impersonate, accept="application/json,*/*")
        preview = short(body) if body else ""
        line = f"  HTTP {pstatus:3d} {pctype[:30]:30s} {url}"
        print(line)
        if preview and pstatus != 404:
            print(f"      {preview[:200]}")


def main() -> int:
    try:
        import curl_cffi  # noqa: F401

        impersonate = True
    except Exception:
        impersonate = False
    print(
        f"Impersonation: {'curl_cffi/chrome' if impersonate else 'urllib fallback'} (auth: none, GET probes only)"
    )
    for name, url in TARGETS:
        try:
            probe_site(name, url, impersonate)
        except Exception as error:  # keep going across sites
            print(f"\nSITE {name} ERROR: {error}")
    print("\nDone.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
