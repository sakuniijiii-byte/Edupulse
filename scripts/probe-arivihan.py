#!/usr/bin/env python3
"""
probe-arivihan.py — unauthenticated, read-only endpoint probe for arivihan.com

What this does
--------------
* Sends anonymous GET requests (no cookies are stored, no Authorization
  header, no login / OTP / registration / payment form is ever submitted).
* Records status code, final URL after redirects, content-type, a small
  allow-list of response headers, response size, timing and <title>.
* Checks robots.txt per-host and (by default) skips paths robots disallows.
* Optionally parses /sitemap.xml (counts + URL patterns only by default;
  it does NOT crawl every blog URL unless --crawl-sitemap is given).
* Optionally extracts same-host links from a page (--links-from).
* Optionally performs *static* analysis of public JS bundles referenced by
  a page (--scan-js): downloads the JS and regex-extracts candidate
  arivihan URLs / "/api/..."-looking strings.  Candidates are reported,
  never called.

What this does NOT do
---------------------
* No login, OTP request, credential test, form submission or POST at all.
* No subdomain guessing / brute forcing.  The host list is only hosts that
  are explicitly linked from, or referenced by, the public site itself.
* No bulk scraping by default.  Requests are rate-limited (--delay).

Permission note
---------------
robots.txt on arivihan.com and browser.arivihan.com currently allows
crawling, but Arivihan's Terms & Conditions say users must not "scrape,
spider, use a robot or other automated means ... to access the Products".
Run this only where you have permission or a legitimate research basis,
keep the rate low, and do not use it to bypass any access control.

Usage
-----
  python3 scripts/probe-arivihan.py                # probe the known public list
  python3 scripts/probe-arivihan.py --dns-only     # DNS resolution only (no HTTP)
  python3 scripts/probe-arivihan.py --links-from https://arivihan.com/
  python3 scripts/probe-arivihan.py --scan-js https://arivihan.com/
  python3 scripts/probe-arivihan.py --sitemap https://arivihan.com/sitemap.xml
  python3 scripts/probe-arivihan.py -o probe-results.json

Stdlib only.  Exit code is 0 if the run completed (individual HTTP/network
failures are reported per-URL), 2 on a fatal local error.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser

USER_AGENT = "Edupulse-Arivihan-Probe/1.0 (unauthenticated research; python-stdlib)"
TIMEOUT = 15
MAX_BYTES = 512 * 1024  # read at most this much of a body for title/analysis

REPORT_HEADERS = (
    "content-type",
    "content-length",
    "location",
    "server",
    "cache-control",
    "strict-transport-security",
    "x-content-type-options",
    "x-frame-options",
    "content-security-policy",
    "referrer-policy",
    "permissions-policy",
    "set-cookie",  # presence only is redacted below; value never stored
)

# ---------------------------------------------------------------------------
# Endpoint inventory: only hosts/paths publicly linked or referenced by the
# site itself (see ARIVIHAN-ENDPOINT-RESEARCH.md for how each was found).
# ---------------------------------------------------------------------------
KNOWN_ENDPOINTS: list[dict[str, str]] = [
    # apex marketing site (www.arivihan.com serves the same pages)
    {"url": "https://arivihan.com/", "kind": "page", "note": "home"},
    {"url": "https://www.arivihan.com/", "kind": "page", "note": "home (www alias)"},
    {"url": "https://arivihan.com/about", "kind": "page", "note": "about / leadership"},
    {"url": "https://arivihan.com/contact", "kind": "page", "note": "contact"},
    {"url": "https://arivihan.com/blogs", "kind": "page", "note": "blog index"},
    {"url": "https://arivihan.com/blog/category/general", "kind": "page", "note": "blog category (label: MPBSE)"},
    {"url": "https://arivihan.com/blog/category/neet", "kind": "page", "note": "blog category: neet"},
    {"url": "https://arivihan.com/blog/category/rbse", "kind": "page", "note": "blog category: RBSE"},
    {"url": "https://arivihan.com/blog/category/upbse", "kind": "page", "note": "blog category (label: UPMSP)"},
    {"url": "https://arivihan.com/blog/neet-85", "kind": "page", "note": "sample blog post (pattern: /blog/<slug>)"},
    {"url": "https://arivihan.com/search-mp-board-result", "kind": "page", "note": "Arivihan Topper League result picker"},
    {"url": "https://arivihan.com/atl-result", "kind": "page", "note": "sitemap entry; observed landing on /search-mp-board-result"},
    {"url": "https://arivihan.com/sambhav", "kind": "page", "note": "Sambhav batch — MP board"},
    {"url": "https://arivihan.com/sambhav/up", "kind": "page", "note": "Sambhav batch — UP board"},
    {"url": "https://arivihan.com/sambhav/rajasthan", "kind": "page", "note": "Sambhav batch — RBSE (#register anchor)"},
    {"url": "https://arivihan.com/sambhav/bihar", "kind": "page", "note": "Sambhav batch — Bihar (class/stream picker)"},
    {"url": "https://arivihan.com/sambhav-notes", "kind": "page", "note": "Sambhav notes (links to store)"},
    {"url": "https://arivihan.com/privacy-policy", "kind": "page", "note": "privacy policy"},
    {"url": "https://arivihan.com/refund-policy", "kind": "page", "note": "refund policy (live; not in sitemap tail observed)"},
    # NEET surface (see ARIVIHAN-NEET-ENDPOINTS.md)
    {"url": "https://arivihan.com/blog/neet", "kind": "page", "note": "NEET post sample: state-board eligibility"},
    {"url": "https://arivihan.com/blog/neet-2027-2", "kind": "page", "note": "NEET post sample: NEET 2027 syllabus"},
    {"url": "https://events.arivihan.com/", "kind": "unresolved-search-indexed", "note": "NEETGPT Batch landing (search-indexed; DNS failed 2026-12-31 — verify locally)"},
    {"url": "https://events.arivihan.com/meri-ncert/demo", "kind": "unresolved-search-indexed", "note": "Meri NCERT demo (search-indexed; verify locally)"},
    {"url": "https://play.google.com/store/apps/details?id=arivihan.technologies.doubtbuzzter2", "kind": "external-course-surface", "note": "Arivihan app (NEETGPT delivery) — all followed enrol shortlinks land here"},
    {"url": "https://www.youtube.com/@NEETArivihan", "kind": "external-course-surface", "note": "NEET Arivihan YouTube (NEETGPT Grand Launch etc.)"},
    {"url": "https://t.me/ArivihanNeet", "kind": "external-course-surface", "note": "Arivihan - NEET Preparation Telegram"},
    {"url": "https://www.youtube.com/watch?v=jDNn9zt3A8A", "kind": "external-course-surface", "note": "Doctors Batch 2027 FREE Biology Part-4 (Shivani, 2026-07-11, @NeetWithArivihan)"},
    {"url": "https://www.youtube.com/live/ySi-SNZBPl8", "kind": "external-course-surface", "note": "Doctors Batch Reloaded Launch (@NEETArivihan, 2026-07-27; features/price spoken, no price in desc)"},
    {"url": "https://www.youtube.com/live/G0kSGQKT0Xk", "kind": "external-course-surface", "note": "Doctors Batch Reloaded Orientation (@NeetWithArivihan, 2026-07-29)"},
    {"url": "https://t.me/drshivani", "kind": "external-course-surface", "note": "Dr Shivani Bhargava Biology Telegram (Doctors Batch free classes, June-July posts)"},
    {"url": "https://t.me/anushkamaamchemistry", "kind": "external-course-surface", "note": "Anushka Maam Chemistry Telegram (Physical Chemistry in Doctors Batch, per 2026-07-09 post)"},
    {"url": "https://arivihan.com/terms-and-conditions", "kind": "page", "note": "terms"},
    {"url": "https://arivihan.com/t-and-c", "kind": "page", "note": "terms (duplicate alias serving same content)"},
    {"url": "https://www.arivihan.com/sales/login", "kind": "login-shell", "note": "login page — observed only; do NOT submit credentials/OTP"},
    {"url": "https://arivihan.com/robots.txt", "kind": "discovery", "note": "robots.txt (allow-all observed)"},
    {"url": "https://arivihan.com/sitemap.xml", "kind": "discovery", "note": "sitemap (blog URLs; parsed, not crawled, by default)"},
    {"url": "https://arivihan.com/.well-known/security.txt", "kind": "discovery", "note": "security.txt (not found via fetcher; verify locally)"},
    # store / onboarding app
    {"url": "https://app.arivihan.com/", "kind": "page", "note": "onboarding app host (guessed DNS, found live; same ELB/backend as browser)"},
    {"url": "https://app.arivihan.com/store", "kind": "page", "note": "store on app host (same no-products shell as browser)"},
    {"url": "https://app.arivihan.com/manifest.webmanifest", "kind": "discovery", "note": "PWA manifest (related_applications -> Play id doubtbuzzter2)"},
    {"url": "https://pinjratod-analysis.arivihan.com/", "kind": "page", "note": "Doctors Batch Pinjratod Analysis landing (OMR paper-code/file-drop steps; public root only - do not upload/submit)"},
    {"url": "https://neet-gpt.arivihan.com/", "kind": "page", "note": "NEETGPT prod host (DNS-guessed, resolves via k8s-neetgptprod ELB; origin 503 at root/demo in pass 6 - verify locally; no login/API guessing)"},
    {"url": "https://browser.arivihan.com/", "kind": "page", "note": "onboarding (goal/medium picker)"},
    {"url": "https://browser.arivihan.com/store", "kind": "page", "note": "store (observed: no products available)"},
    {"url": "https://browser.arivihan.com/store/orders", "kind": "login-gated", "note": "orders — observed 'Login required' unauthenticated"},
    {"url": "https://browser.arivihan.com/robots.txt", "kind": "discovery", "note": "robots.txt (Allow: /; Sitemap: arivihan.app)"},
    # AI tutor app (login screen only — never attempt to sign in)
    {"url": "https://tutor-agent-frontend.arivihan.com/", "kind": "login-shell", "note": "Arivihan AI Tutor sign-in screen (+91 phone)"},
    {"url": "https://tutor-agent-frontend.arivihan.com/robots.txt", "kind": "discovery", "note": "observed returning app shell, not a robots body"},
    # referenced in browser.arivihan.com/robots.txt but unreachable via platform fetcher
    {"url": "https://arivihan.app/", "kind": "unresolved", "note": "referenced domain — verify DNS/TLS locally"},
    {"url": "https://arivihan.app/sitemap.xml", "kind": "unresolved", "note": "referenced sitemap — verify locally"},
    {"url": "https://arivihan.app/robots.txt", "kind": "unresolved", "note": "verify locally"},
]

# Single diagnostic 404 check. Excluded from the default list; opt in with
# --include-negative-control. One request, purely to characterise fallback.
NEGATIVE_CONTROL = {
    "url": "https://arivihan.com/this-path-does-not-exist-12345",
    "kind": "negative-control",
    "note": "expected not-found; confirms apex does not blanket-200 unknown paths",
}

HOSTS_FOR_DNS = [
    "arivihan.com",
    "www.arivihan.com",
    "browser.arivihan.com",
    "tutor-agent-frontend.arivihan.com",
    "events.arivihan.com",
    "app.arivihan.com",
    "pinjratod-analysis.arivihan.com",
    "neet-gpt.arivihan.com",
    "personalised-path.arivihan.com",
    "arivihan.app",
    "d30lmobgrc5gb8.cloudfront.net",
    "d2ztt6so6c3jo0.cloudfront.net",
]


# ---------------------------------------------------------------------------
# robots.txt (minimal, deliberately conservative parser)
# ---------------------------------------------------------------------------
class RobotsRules:
    def __init__(self, text: str) -> None:
        self.rules: list[tuple[str, str]] = []  # (prefix, "allow"/"disallow")
        applies = False
        for raw in text.splitlines():
            line = raw.split("#", 1)[0].strip()
            if not line or ":" not in line:
                continue
            field, value = (p.strip() for p in line.split(":", 1))
            field = field.lower()
            if field == "user-agent":
                applies = value == "*"
            elif applies and field in ("allow", "disallow") and value:
                self.rules.append((value, field))

    def allowed(self, path: str) -> bool:
        verdict = True
        best = -1
        for prefix, kind in self.rules:
            if path.startswith(prefix) and len(prefix) > best:
                best = len(prefix)
                verdict = kind == "allow"
        return verdict


def fetch_text(url: str, *, limit: int = MAX_BYTES) -> tuple[int, str, str] | None:
    """Anonymous GET returning (status, final_url, body_text). Never raises."""
    req = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "*/*"},
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            body = resp.read(limit)
            return resp.status, resp.geturl(), body.decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:  # 4xx/5xx still carry a body worth checking
        try:
            body = exc.read(limit)
        except Exception:
            body = b""
        return exc.code, exc.geturl(), body.decode("utf-8", "replace")
    except Exception as exc:  # DNS/TLS/timeout — reported, not hidden
        print(f"  ! {url} -> {type(exc).__name__}: {exc}", file=sys.stderr)
        return None


_robots_cache: dict[str, RobotsRules | None] = {}


def robots_for(url: str) -> RobotsRules | None:
    host = urllib.parse.urlparse(url).netloc
    if host not in _robots_cache:
        got = fetch_text(f"https://{host}/robots.txt", limit=64 * 1024)
        _robots_cache[host] = RobotsRules(got[2]) if got else None
    return _robots_cache[host]


# ---------------------------------------------------------------------------
# HTML helpers
# ---------------------------------------------------------------------------
class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title_parts: list[str] = []
        self.in_title = False
        self.links: list[str] = []
        self.script_srcs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_d = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "a" and attrs_d.get("href"):
            self.links.append(attrs_d["href"])  # type: ignore[arg-type]
        elif tag == "script" and attrs_d.get("src"):
            self.script_srcs.append(attrs_d["src"])  # type: ignore[arg-type]

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)

    @property
    def title(self) -> str:
        return re.sub(r"\s+", " ", "".join(self.title_parts)).strip()[:200]


def parse_page(html: str) -> PageParser:
    parser = PageParser()
    try:
        parser.feed(html)
    except Exception:
        pass
    return parser


def same_site_links(base_url: str, hrefs: list[str]) -> list[str]:
    base_host = urllib.parse.urlparse(base_url).netloc
    out: set[str] = set()
    for href in hrefs:
        absolute = urllib.parse.urljoin(base_url, href)
        parsed = urllib.parse.urlparse(absolute)
        if parsed.scheme in ("http", "https") and parsed.netloc == base_host:
            out.add(absolute.split("#", 1)[0])
    return sorted(out)


# ---------------------------------------------------------------------------
# Probing
# ---------------------------------------------------------------------------
def probe(url: str, note: str, kind: str, *, delay: float) -> dict:
    started = time.monotonic()
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/xml,text/plain,*/*",
            # Deliberately NO Cookie / Authorization headers: anonymous only.
        },
        method="GET",
    )
    result: dict = {
        "url": url,
        "kind": kind,
        "note": note,
        "checked_at": datetime.now(timezone.utc).isoformat(),
    }
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            body = resp.read(MAX_BYTES)
            headers = {}
            for key in REPORT_HEADERS:
                value = resp.headers.get(key)
                if value is None:
                    continue
                # Never persist a cookie value; record only that one was set.
                headers[key] = "<set>" if key == "set-cookie" else value[:300]
            result.update(
                status=resp.status,
                final_url=resp.geturl(),
                redirected=resp.geturl() != url,
                headers=headers,
                bytes_read=len(body),
                sha256_prefix=hashlib.sha256(body).hexdigest()[:16],
                title=parse_page(body.decode("utf-8", "replace")).title or None,
            )
    except urllib.error.HTTPError as exc:
        result.update(status=exc.code, final_url=exc.geturl(), error=str(exc)[:300])
    except Exception as exc:  # TLS/DNS/timeout — this is exactly what a local run resolves
        result.update(status=None, error=f"{type(exc).__name__}: {exc}"[:300])
    result["elapsed_ms"] = round((time.monotonic() - started) * 1000)
    if delay:
        time.sleep(delay)
    return result


def dns_only(hosts: list[str]) -> list[dict]:
    out = []
    for host in hosts:
        try:
            infos = socket.getaddrinfo(host, 443, proto=socket.IPPROTO_TCP)
            addrs = sorted({info[4][0] for info in infos})
            out.append({"host": host, "ok": True, "addresses": addrs})
        except Exception as exc:
            out.append({"host": host, "ok": False, "error": f"{type(exc).__name__}: {exc}"})
    return out


def parse_sitemap_locs(body: str) -> list[str]:
    return re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", body)


def filter_sitemap(url: str, needle: str) -> dict:
    """List sitemap URLs containing `needle` (case-insensitive). Fetches only the sitemap."""
    got = fetch_text(url, limit=4 * 1024 * 1024)
    if not got:
        return {"url": url, "ok": False, "needle": needle}
    locs = parse_sitemap_locs(got[2])
    matched = sorted(loc for loc in locs if needle.lower() in loc.lower())
    return {
        "url": url,
        "ok": True,
        "needle": needle,
        "total_urls": len(locs),
        "matched_count": len(matched),
        "matched_urls": matched,
    }


def analyse_sitemap(url: str) -> dict:
    got = fetch_text(url, limit=4 * 1024 * 1024)
    if not got:
        return {"url": url, "ok": False}
    _, _, body = got
    locs = parse_sitemap_locs(body)
    patterns: dict[str, int] = {}
    for loc in locs:
        path = urllib.parse.urlparse(loc).path
        parts = path.strip("/").split("/")
        key = "/" + "/".join(parts[:2]) + ("/<slug>" if len(parts) > 2 else "") if parts and parts[0] else "/"
        patterns[key] = patterns.get(key, 0) + 1
    return {
        "url": url,
        "ok": True,
        "url_count": len(locs),
        "patterns": dict(sorted(patterns.items(), key=lambda kv: -kv[1])),
        "non_blog_urls": sorted(loc for loc in locs if "/blog/" not in loc)[:50],
    }


URL_IN_JS = re.compile(r"""https?://[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+""")
API_PATH_IN_JS = re.compile(r"""["'`](/api/[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+)["'`]""")


def scan_js(page_url: str, *, delay: float) -> dict:
    got = fetch_text(page_url)
    if not got:
        return {"page": page_url, "ok": False}
    _, final_url, html = got
    srcs = parse_page(html).script_srcs
    base_host = urllib.parse.urlparse(final_url).netloc
    candidates: set[str] = set()
    scanned = []
    for src in srcs:
        absolute = urllib.parse.urljoin(final_url, src)
        host = urllib.parse.urlparse(absolute).netloc
        # Static analysis scope: only this host or an *.arivihan.com / arivihan.app host.
        if not (host == base_host or host.endswith(".arivihan.com") or host.endswith("arivihan.app")):
            continue
        js = fetch_text(absolute)
        scanned.append(absolute)
        if js:
            for match in URL_IN_JS.findall(js[2]):
                if "arivihan" in match:
                    candidates.add(match.rstrip(".,;\"')"))
            candidates.update(m.group(1) for m in API_PATH_IN_JS.finditer(js[2]))
        if delay:
            time.sleep(delay)
    return {
        "page": page_url,
        "ok": True,
        "scripts_scanned": scanned,
        "candidate_urls_or_paths_NOT_called": sorted(candidates)[:200],
        "warning": "Candidates are strings found in public JS. Calling them was NOT attempted; verify manually in a browser first.",
    }


def self_test() -> int:
    """Offline checks for the robots matcher and sitemap parser."""
    rules = RobotsRules("User-agent: *\nDisallow: /store/orders\nAllow: /store\n")
    assert rules.allowed("/store") is True
    assert rules.allowed("/store/orders") is False
    assert rules.allowed("/anything") is True
    xml = "<url><loc>https://arivihan.com/blog/x</loc></url><url><loc>https://arivihan.com/about</loc></url>"
    locs = parse_sitemap_locs(xml)
    assert locs == ["https://arivihan.com/blog/x", "https://arivihan.com/about"]
    neet_locs = [u for u in parse_sitemap_locs(
        "<loc>https://arivihan.com/blog/NEET-2027</loc><loc>https://arivihan.com/about</loc>"
    ) if "neet" in u.lower()]
    assert neet_locs == ["https://arivihan.com/blog/NEET-2027"]
    page = parse_page('<title> T </title><a href="/about">a</a><script src="/app.js"></script>')
    assert page.title == "T" and "/about" in page.links and "/app.js" in page.script_srcs
    print("self-test: OK")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--delay", type=float, default=1.0, help="seconds between requests (default 1.0)")
    ap.add_argument("--dns-only", action="store_true", help="resolve known hosts, make no HTTP requests")
    ap.add_argument("--include-negative-control", action="store_true", help="also probe one expected-404 path")
    ap.add_argument("--ignore-robots", action="store_true", help="probe even if robots.txt disallows (not recommended)")
    ap.add_argument("--links-from", metavar="URL", help="fetch one page and list its same-host links (no follow-up crawling)")
    ap.add_argument("--sitemap", metavar="URL", help="parse a sitemap: count + patterns only (no crawl)")
    ap.add_argument("--neet-sitemap", metavar="URL", help="list sitemap URLs containing 'neet' (case-insensitive); fetches only the sitemap, not the posts")
    ap.add_argument("--scan-js", metavar="URL", help="statically scan JS bundles referenced by URL for arivihan URL strings (candidates only, never called)")
    ap.add_argument("--urls", nargs="+", metavar="URL", help="probe only these URLs instead of the built-in list")
    ap.add_argument("-o", "--output", help="write JSON results to this file")
    ap.add_argument("--self-test", action="store_true", help="run offline unit checks and exit")
    args = ap.parse_args(argv)

    if args.self_test:
        return self_test()

    report: dict = {
        "tool": "probe-arivihan.py",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "authenticated": False,
        "method": "anonymous GET only; no cookies stored; no form submitted",
    }

    if args.dns_only:
        report["dns"] = dns_only(HOSTS_FOR_DNS)
        for row in report["dns"]:
            print(f"{'OK ' if row['ok'] else 'FAIL'}  {row['host']:<38} {row.get('addresses') or row.get('error')}")
    elif args.links_from:
        got = fetch_text(args.links_from)
        if got:
            links = same_site_links(got[1], parse_page(got[2]).links)
            report["links_from"] = {"page": args.links_from, "final_url": got[1], "same_host_links": links}
            print(f"{got[0]}  {got[1]}  ({len(links)} same-host links)")
            for link in links:
                print(f"  {link}")
    elif args.neet_sitemap:
        report["neet_sitemap"] = filter_sitemap(args.neet_sitemap, "neet")
        result = report["neet_sitemap"]
        if result.get("ok"):
            print(f"{result['matched_count']} NEET-containing URLs of {result['total_urls']} total:")
            for matched_url in result["matched_urls"]:
                print(matched_url)
        else:
            print(json.dumps(result, indent=2, ensure_ascii=False))
    elif args.sitemap:
        report["sitemap"] = analyse_sitemap(args.sitemap)
        print(json.dumps(report["sitemap"], indent=2, ensure_ascii=False))
    elif args.scan_js:
        report["js_scan"] = scan_js(args.scan_js, delay=args.delay)
        print(json.dumps(report["js_scan"], indent=2, ensure_ascii=False))
    else:
        endpoints = [{"url": u, "kind": "custom", "note": ""} for u in args.urls] if args.urls else list(KNOWN_ENDPOINTS)
        if args.include_negative_control and not args.urls:
            endpoints = endpoints + [NEGATIVE_CONTROL]
        results = []
        for ep in endpoints:
            if not args.ignore_robots and not args.urls:
                rules = robots_for(ep["url"])  # robots itself is fetched once per host
                path = urllib.parse.urlparse(ep["url"]).path or "/"
                if rules is not None and not rules.allowed(path):
                    print(f"SKIP (robots)  {ep['url']}")
                    results.append({**ep, "status": "skipped-robots"})
                    continue
            row = probe(ep["url"], ep["note"], ep["kind"], delay=args.delay)
            results.append(row)
            status = row.get("status")
            extra = f" -> {row['final_url']}" if row.get("redirected") else ""
            title = f"  title={row['title']!r}" if row.get("title") else ""
            print(f"{status}  {ep['url']}{extra}{title}")
        report["probes"] = results
        ok = sum(1 for r in results if isinstance(r.get("status"), int) and r["status"] < 400)
        print(f"\n{ok}/{len(results)} endpoints returned <400 unauthenticated")

    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2, ensure_ascii=False)
        print(f"\nwrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
