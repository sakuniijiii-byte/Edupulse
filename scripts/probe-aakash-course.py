#!/usr/bin/env python3
"""Probe aakashdigital.com course-page endpoints (unauthenticated).

Fetches the course page HTML with a browser TLS fingerprint
(curl_cffi Chrome impersonation when available, else urllib), extracts
script bundle URLs, then greps the bundles + inline HTML for API base
URLs and ``/api/...`` paths. Finally probes a candidate list
(Next.js ``/_next/data/<buildId>/...`` JSON route when a buildId is
found in the HTML, same-domain ``/api/*`` guesses, and guessed API
hosts) and prints HTTP status/content-type for each.

No credentials are used. Auth-gated routes (e.g. /profile*, /myCourses*,
/checkout* per robots.txt) are listed from robots.txt only, not probed
with any token.
"""

from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

SITE = "https://aakashdigital.com"
COURSE_PATH = (
    "/neet/course/"
    "aakash-digital-ncert-revision-with-final-test-series-for-neet-2027"
)
COURSE_URL = SITE + COURSE_PATH
TIMEOUT = 25
MAX_JS_FILES = 30
MAX_JS_BYTES = 3_000_000

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/137.0.0.0 Safari/537.36"
)
HEADERS = {"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}


def fetch(
    url: str, impersonate: bool, accept: str = "text/html,*/*"
) -> tuple[int, str, str]:
    headers = dict(HEADERS, Accept=accept)
    try:
        if impersonate:
            from curl_cffi import requests as imp_requests

            response = imp_requests.get(
                url, headers=headers, impersonate="chrome", timeout=TIMEOUT
            )
            return (
                response.status_code,
                response.headers.get("content-type", ""),
                response.text or "",
            )
        request = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            body = response.read(MAX_JS_BYTES).decode("utf-8-sig", "replace")
            return response.status, response.headers.get("Content-Type", ""), body
    except urllib.error.HTTPError as error:
        return error.code, "", error.read(2048).decode("utf-8-sig", "replace")
    except Exception as error:
        return 0, "", str(error)


def short(text: str, limit: int = 160) -> str:
    return " ".join(text.split())[:limit]


def find_api_refs(text: str) -> list[str]:
    refs: set[str] = set()
    for match in re.finditer(r"https?://[^\s\"'`<>\\]+", text):
        url = match.group(0)
        if any(
            token in url
            for token in ("api", "aakash", "AESL", "ADW", "cloudfront", "imagekit")
        ):
            refs.add(url.rstrip("),;"))
    for match in re.finditer(r"""["'`](/api/[A-Za-z0-9_\-./?=&%]+)["'`]""", text):
        refs.add(match.group(1))
    for match in re.finditer(r"""(?:fetch|axios|get|post)\s*\(\s*["'`]([^"'`]+)["'`]""", text):
        target = match.group(1)
        if "api" in target or target.startswith("/"):
            refs.add(target)
    return sorted(refs)


def main() -> int:
    try:
        import curl_cffi  # noqa: F401

        impersonate = True
    except Exception:
        impersonate = False
    print(f"Impersonation: {'curl_cffi/chrome' if impersonate else 'urllib fallback'} (auth: none)\n")

    status, ctype, html = fetch(COURSE_URL, impersonate)
    print(f"GET {COURSE_URL} -> HTTP {status} {ctype} ({len(html)} bytes)")
    if not html:
        print("FAILED to fetch course page HTML; bundle discovery unavailable.")
        return 2

    # Inline data + build id (Next.js SSR pages embed __NEXT_DATA__)
    build_match = re.search(r'"buildId"\s*:\s*"([^"]+)"', html)
    build_id = build_match.group(1) if build_match else ""
    print(f"buildId: {build_id or '(none found)'}")
    next_data_match = re.search(
        r'<script[^>]+id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S
    )
    if next_data_match:
        try:
            payload = json.loads(next_data_match.group(1))
            page_props = payload.get("props", {}).get("pageProps", {})
            print(f"__NEXT_DATA__ pageProps keys: {sorted(page_props.keys())}")
            print(f"__NEXT_DATA__ query: {payload.get('query')}")
        except Exception as error:
            print(f"__NEXT_DATA__ parse error: {error}")
    else:
        print("__NEXT_DATA__: not present (client-rendered or non-Next page)")

    # Script bundles referenced by the page
    script_srcs = re.findall(r'<script[^>]+src="([^"]+)"', html)
    script_srcs = [urllib.parse.urljoin(COURSE_URL, src) for src in script_srcs]
    print(f"\nScript bundles on course page: {len(script_srcs)}")
    for src in script_srcs[:MAX_JS_FILES]:
        print(f"  {src}")

    discovered: dict[str, list[str]] = {}
    inline_refs = find_api_refs(html)
    if inline_refs:
        discovered["<inline-html>"] = inline_refs
    for src in script_srcs[:MAX_JS_FILES]:
        jstatus, _jctype, js = fetch(src, impersonate, accept="*/*")
        if jstatus != 200 or not js:
            print(f"  bundle fetch failed HTTP {jstatus}: {src}")
            continue
        refs = find_api_refs(js)
        # Keep only refs that look like APIs (drop pure asset CDN noise)
        refs = [
            ref
            for ref in refs
            if "api" in ref or ref.startswith("/api/")
        ]
        if refs:
            discovered[src] = refs

    print("\n== API-like references found in HTML/bundles ==")
    if not discovered:
        print("(none)")
    for source, refs in discovered.items():
        print(f"-- {source}")
        for ref in refs[:40]:
            print(f"   {ref}")

    print("\n== RSC flight payload snippets (course data embedded in HTML) ==")
    for needle in ("courseBrochure", "624X512", "Final Test Series", "ADW_CMS"):
        idx = html.find(needle)
        if idx >= 0:
            start = max(0, idx - 350)
            print(f"-- around {needle!r} @{idx}:")
            print(short(html[start : idx + 450], 900))
    print(f"self.__next_f.push chunks: {html.count('self.__next_f.push')}")

    print("\n== Broader bundle keyword hits ==")
    for src in script_srcs[:MAX_JS_FILES]:
        _s, _c, js = fetch(src, impersonate, accept="*/*")
        if not js:
            continue
        hits = set()
        for keyword in (
            "NEXT_PUBLIC",
            "leptonmaps",
            "ipdata",
            "imagekit",
            "graphql",
            "ADW_CMS",
            "/api/",
            "courseDetail",
            "courseListing",
            "bookdemo",
            "callback",
            "lead",
            "enroll",
            "checkout",
            "myCourses",
            "register",
            "webengage",
        ):
            pos = 0
            while True:
                pos = js.find(keyword, pos)
                if pos < 0:
                    break
                hits.add(short(js[max(0, pos - 60) : pos + 140], 220))
                pos += len(keyword)
                if len(hits) > 12:
                    break
        if hits:
            print(f"-- {src.rsplit('/', 1)[-1]}")
            for hit in sorted(hits)[:12]:
                print(f"   {hit}")

    print("\n== Chunk 8024 deep-dive (API client bases + functions) ==")
    _s, _c, chunk = fetch(
        f"{SITE}/_next/static/chunks/8024-81c63169fd3a7e79.js",
        impersonate,
        accept="*/*",
    )
    print(f"chunk bytes: {len(chunk)}")
    print("-- https base assignments:")
    for match in re.finditer(r'([A-Za-z_$][\w$]*)\s*=\s*"(https?://[^"]+)"', chunk):
        print(f"   {match.group(1)} = {match.group(2)}")
    for match in re.finditer(r'([A-Za-z_$][\w$]*)\s*=\s*`(https?://[^`]+)`', chunk):
        print(f"   {match.group(1)} = `{match.group(2)}`")
    print("-- all https hosts in chunk:")
    hosts = sorted(
        {
            urllib.parse.urlsplit(m.group(0)).netloc
            for m in re.finditer(r"https?://[A-Za-z0-9.\-]+", chunk)
        }
    )
    for host in hosts:
        print(f"   {host}")
    print("-- contexts:")
    for needle in ("enrollNow", "courseIds", "myCourses", "reset-password", "exploreOtherCategories"):
        pos = chunk.find(needle)
        if pos >= 0:
            print(f"-- @{pos} {needle}:")
            print(short(chunk[max(0, pos - 500) : pos + 500], 1100))

    print("\n== Candidate endpoint probes (GET, no auth) ==")
    candidates = [
        f"{SITE}/api/health",
        f"{SITE}/api/courses",
        f"{SITE}/api/course",
        f"{SITE}/api/v1/courses",
        f"{SITE}/api/neet",
        f"{SITE}/api/neet/courses",
        f"{SITE}/api/cms/courses",
        "https://api.aakashdigital.com/api/health",
        "https://api.aakashdigital.com/health",
        "https://api.aakashdigital.com/api/courses",
        "https://api.aakashdigital.com/api/v1/courses",
    ]
    if build_id:
        candidates.append(f"{SITE}/_next/data/{build_id}{COURSE_PATH}.json")
        candidates.append(f"{SITE}/_next/data/{build_id}/neet.json")
    # Read-only public GET endpoints resolved from bundle chunk 8024
    # (bases: p/h = https://cms-digital.aakash.ac.in[/cms],
    #  u = https://crystal-live01.aakash.ac.in/java/crystalApi/).
    # Auth/write endpoints in the same client (enrollNow, myCourses,
    # wishlist/add, reset-password, signUp, lead, uploadFile) are
    # documented from source only and deliberately NOT probed.
    candidates += [
        "https://cms-digital.aakash.ac.in/",
        "https://cms-digital.aakash.ac.in/cms/external/business-unit/get-course-map?BU=AESL",
        "https://cms-digital.aakash.ac.in/cms/external/business-unit/get-course-map",
        "https://cms-digital.aakash.ac.in/cms/external/courses?BU=AESL&courseIds=1",
        "https://cms-digital.aakash.ac.in/cms/external/courses",
        "https://crystal-live01.aakash.ac.in/java/crystalApi/courses/master/holidayForIcon",
    ]
    for url in candidates:
        pstatus, pctype, body = fetch(url, impersonate, accept="application/json,*/*")
        preview = short(body) if pstatus else short(body)
        print(f"HTTP {pstatus:3d} {pctype[:35]:35s} {url}")
        if preview:
            print(f"      {preview}")

    print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
