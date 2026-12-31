#!/usr/bin/env python3
"""Guess-and-probe candidate ALLEN "test" endpoints (no auth used).

Two families are probed unauthenticated, recording the exact HTTP status
so "endpoint exists but needs a student token" (401/403) can be told
apart from "no such route" (404) and "wrong method" (405):

1. REST guesses on the known API hosts
   - ``allen.in/api/*``           (Next.js API routes; /api/health is real)
   - ``api.allen-live.in/api/v1`` (student-app API; public clients use
     ``/tests/student-tests:byCompletionStatus``,
     ``POST /tests/{id}/syllabus?test_id={id}`` and
     ``GET /tests/{id}/result-insights?attempt=0`` behind a Bearer token)
   - ``api.allen.in/api/v1``      (alternate host from certificate data)

2. Catalog pages via the confirmed public endpoint
   ``POST https://api.allen-live.in/api/v1/pages/getPage``
   with test-series listing/detail ``page_url`` values (guessed paths
   included) — HTTP 200 + envelope status 200 means the page exists.

Uses curl_cffi Chrome impersonation when available (CloudFront bot
rules 403 plain datacenter TLS fingerprints), else urllib.
Standard-library fallback otherwise. No credentials are sent or needed.
"""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
import uuid

TIMEOUT = 25

HEADERS = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
    "Cache-Control": "no-cache",
    "Origin": "https://allen.in",
    "Referer": "https://allen.in/",
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/137.0.0.0 Safari/537.36"
    ),
    "X-Client-Type": "web",
    "X-Locale": "en",
    "X-Device-Id": str(uuid.uuid4()),
    "X-Visitor-Id": str(uuid.uuid4()),
}

# (method, url, json_body_or_None, label)
CANDIDATES: list[tuple[str, str, dict | None, str]] = [
    # --- allen.in Next.js API guesses (GET) ---
    ("GET", "https://allen.in/api/tests", None, "next-tests"),
    ("GET", "https://allen.in/api/test-series", None, "next-test-series"),
    ("GET", "https://allen.in/api/online-test-series", None, "next-online-test-series"),
    ("GET", "https://allen.in/api/v1/tests", None, "next-v1-tests"),
    ("GET", "https://allen.in/api/student-tests", None, "next-student-tests"),
    ("GET", "https://allen.in/api/tests/list", None, "next-tests-list"),
    ("GET", "https://allen.in/api/health", None, "next-health-control"),
    # --- api.allen-live.in student API guesses (GET, no auth) ---
    ("GET", "https://api.allen-live.in/api/v1/tests/student-tests:byCompletionStatus", None, "known-list-tests"),
    ("GET", "https://api.allen-live.in/api/v1/tests", None, "tests-root"),
    ("GET", "https://api.allen-live.in/api/v1/tests/student-tests", None, "student-tests"),
    ("GET", "https://api.allen-live.in/api/v1/tests/list", None, "tests-list"),
    ("GET", "https://api.allen-live.in/api/v1/test-series", None, "test-series"),
    ("GET", "https://api.allen-live.in/api/v1/online-test-series", None, "online-test-series"),
    ("GET", "https://api.allen-live.in/api/v1/mock-tests", None, "mock-tests"),
    ("GET", "https://api.allen-live.in/api/v1/user/tests", None, "user-tests"),
    ("GET", "https://api.allen-live.in/api/v1/student/tests", None, "student-path-tests"),
    ("GET", "https://api.allen-live.in/api/v1/tests/achiever", None, "tests-achiever"),
    ("GET", "https://api.allen-live.in/api/v1/tests/1/result-insights?attempt=0", None, "known-result-insights-guess-id"),
    # --- known POST syllabus endpoint (no auth, dummy id) ---
    ("POST", "https://api.allen-live.in/api/v1/tests/probe123/syllabus?test_id=probe123", {}, "known-syllabus-post"),
    # --- api.allen.in alternate host ---
    ("GET", "https://api.allen.in/api/v1/tests", None, "alt-host-tests"),
    ("GET", "https://api.allen.in/api/v1/tests/student-tests:byCompletionStatus", None, "alt-host-known-list"),
]

GETPAGE = "https://api.allen-live.in/api/v1/pages/getPage"
CATALOG_PAGES = [
    "/online-test-series",
    "/test-series/neet/class-12",
    "/test-series/neet/droppers",
    "/neet/achiever-online-test-series-for-droppers",
    "/neet/achiever-cbt-test-series-for-droppers",
    "/neet/major-online-test-series-for-droppers",
    "/neet/major-test-series-for-droppers",
    "/test-series/neet/class-11",
    "/test-series/neet/class-12-plus",
    "/neet/online-test-series",
    "/test-series",
]


def _snippet(text: str) -> str:
    flat = " ".join(text.split())
    return flat[:140]


def probe_impersonated(method: str, url: str, body: dict | None) -> tuple[int, str, str]:
    from curl_cffi import requests as imp_requests

    response = imp_requests.request(
        method, url, json=body, headers=HEADERS, impersonate="chrome", timeout=TIMEOUT
    )
    return response.status_code, response.headers.get("content-type", ""), _snippet(response.text or "")


def probe_urllib(method: str, url: str, body: dict | None) -> tuple[int, str, str]:
    data = json.dumps(body).encode() if body is not None else None
    headers = dict(HEADERS)
    if data is not None:
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            text = response.read(4096).decode("utf-8-sig", "replace")
            return response.status, response.headers.get("Content-Type", ""), _snippet(text)
    except urllib.error.HTTPError as error:
        text = error.read(4096).decode("utf-8-sig", "replace")
        return error.code, error.headers.get("Content-Type", ""), _snippet(text)


def probe(method: str, url: str, body: dict | None, use_impersonation: bool) -> tuple[int, str, str]:
    try:
        if use_impersonation:
            return probe_impersonated(method, url, body)
        return probe_urllib(method, url, body)
    except Exception as error:  # network/TLS/parse errors: report, keep going
        return 0, "", _snippet(str(error))


def main() -> int:
    try:
        import curl_cffi  # noqa: F401

        use_impersonation = True
    except Exception:
        use_impersonation = False
    print(f"Impersonation: {'curl_cffi/chrome' if use_impersonation else 'urllib fallback'}")
    print(f"Auth: none (unauthenticated probes only)\n")

    print("== REST candidates ==")
    for method, url, body, label in CANDIDATES:
        status, ctype, snippet = probe(method, url, body, use_impersonation)
        print(f"{label:32s} {method:4s} {status:3d} {ctype[:40]:40s} {url}")
        if snippet:
            print(f"{'':32s}      body: {snippet}")

    print("\n== Catalog pages via POST /api/v1/pages/getPage ==")
    gt_headers = dict(HEADERS)
    gt_headers["Content-Type"] = "application/json"
    for page in CATALOG_PAGES:
        status, ctype, snippet = probe(
            "POST", GETPAGE, {"page_url": page}, use_impersonation
        )
        verdict = ""
        if status == 200 and "ERROR" not in snippet.upper():
            verdict = "(see envelope check in raw run)"
        print(f"{page:55s} HTTP {status} {verdict}")
        if snippet:
            print(f"{'':55s} body: {snippet[:160]}")

    print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
