#!/usr/bin/env python3
"""Probe the allen.in online-courses catalog endpoints.

ALLEN's public website (Next.js, catch-all ``[[...slug]]`` route) renders
every marketing/catalog page from a single page-content API:

    POST https://api.allen-live.in/api/v1/pages/getPage
    {"page_url": "/jee", "query_params": "<optional query string>"}

The web client (see archived bundle chunk
``_next/static/chunks/pages/[[...slug]]-*.js`` + chunk 9679) calls this
endpoint with the current path on every route change and renders
``data.page_content.widgets``. Course catalog pages such as ``/jee``,
``/neet``, ``/classes-6-10``, ``/courses`` and individual course-detail
paths (``/online/.../jee-ultimate-2-year-online-course-target-2029``)
are therefore all served by this one endpoint.

This script POSTs a page_url for each requested catalog page (no auth
required for public pages; set ``ALLEN_AUTH_TOKEN`` to also send a
Bearer token), prints the envelope/widget summary plus any course-like
items (title + fee/price fields or course-link actions) found in the
widgets, and optionally saves the raw JSON responses.

Standard-library only. Example:

    python3 scripts/probe-allen-courses.py --out-dir /tmp/allen-probe
    python3 scripts/probe-allen-courses.py /neet /online/neet/...
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path
from typing import Any, Iterator

API_BASE = "https://api.allen-live.in"
GET_PAGE_URL = API_BASE + "/api/v1/pages/getPage"
SITE_BASE = "https://allen.in"
HEALTH_URL = SITE_BASE + "/api/health"

DEFAULT_PAGES = [
    "/jee",
    "/neet",
    "/classes-6-10",
    "/courses",
    "/ultimate-program-live-courses",
    "/online-test-series",
    "/online/jee-advanced/class-11/jee-ultimate-2-year-online-course-target-2029",
]

NAME_KEYS = ("title", "name", "card_title", "course_name", "heading", "label")
PRICE_KEYS = (
    "fee",
    "fees",
    "final_fee",
    "total_fee",
    "price",
    "final_price",
    "discounted_price",
    "selling_price",
    "strike_price",
    "mrp",
    "actual_price",
    "amount",
    "final_amount",
)
ACTION_KEYS = ("action", "card_action", "cta_action", "click_action")


def split_page_url(raw: str) -> tuple[str, str]:
    """Accept a path, path?query, or full allen.in URL; return (path, query)."""
    text = raw.strip()
    if text.startswith(("http://", "https://")):
        parsed = urllib.parse.urlsplit(text)
        text = parsed.path or "/"
        if parsed.query:
            text = f"{text}?{parsed.query}"
    path, _, query = text.partition("?")
    if not path.startswith("/"):
        path = "/" + path
    return path, query


def build_headers(auth_token: str | None) -> dict[str, str]:
    headers = {
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "en-US,en;q=0.9",
        "Cache-Control": "no-cache",
        "Content-Type": "application/json",
        "Origin": SITE_BASE,
        "Referer": SITE_BASE + "/",
        "Sec-Ch-Ua": 'Chromium";v="137", "Google Chrome";v="137", "Not/A)Brand";v="99',
        "Sec-Ch-Ua-Mobile": "?0",
        "Sec-Ch-Ua-Platform": '"Windows"',
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "cross-site",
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
    if auth_token:
        headers["Authorization"] = f"Bearer {auth_token}"
    return headers


def post_json(
    url: str,
    payload: dict[str, Any],
    headers: dict[str, str],
    timeout: int,
    impersonate: str | None = None,
) -> tuple[int, Any, str]:
    if impersonate:
        try:
            from curl_cffi import requests as imp_requests
        except Exception:
            print(f"  (curl_cffi not installed; falling back to urllib for --impersonate {impersonate})")
            impersonate = None
    if impersonate:
        last_error_det = ""
        for _attempt in range(2):
            try:
                response = imp_requests.post(
                    url, json=payload, headers=headers, impersonate=impersonate, timeout=timeout
                )
                text = response.text or ""
                try:
                    return response.status_code, response.json(), ""
                except Exception:
                    return response.status_code, None, text[:500]
            except Exception as error:  # curl_cffi raises its own error types
                last_error_det = str(error)
                time.sleep(1.5)
        return 0, None, last_error_det

    body = json.dumps(payload).encode("utf-8")
    last_error: Exception | None = None
    for attempt in range(3):
        try:
            request = urllib.request.Request(url, data=body, headers=headers, method="POST")
            with urllib.request.urlopen(request, timeout=timeout) as response:
                raw = response.read()
                return response.status, json.loads(raw.decode("utf-8-sig")), ""
        except urllib.error.HTTPError as error:
            detail = ""
            try:
                detail = error.read().decode("utf-8-sig", "replace")[:500]
            except Exception:
                pass
            return error.code, None, detail or str(error)
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as error:
            last_error = error
            if attempt < 2:
                time.sleep(1.5 * (2**attempt))
    return 0, None, str(last_error)


def get_text(url: str, timeout: int) -> tuple[int, str]:
    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "EduPulse-allen-catalog-probe/1.0", "Accept": "application/json, */*"},
        )
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, response.read().decode("utf-8-sig", "replace")[:300]
    except urllib.error.HTTPError as error:
        return error.code, ""
    except Exception:
        return 0, ""


def walk(value: Any) -> Iterator[Any]:
    yield value
    if isinstance(value, dict):
        for item in value.values():
            yield from walk(item)
    elif isinstance(value, list):
        for item in value:
            yield from walk(item)


def first_str(mapping: dict[str, Any], keys: tuple[str, ...]) -> str:
    for key in keys:
        value = mapping.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return ""


def action_uri(mapping: dict[str, Any]) -> str:
    for key in ACTION_KEYS:
        action = mapping.get(key)
        if isinstance(action, dict):
            data = action.get("data")
            if isinstance(data, dict):
                for uri_key in ("uri", "url", "link", "path"):
                    uri = data.get(uri_key)
                    if isinstance(uri, str) and uri:
                        return uri
    for key in ("uri", "url", "link"):
        value = mapping.get(key)
        if isinstance(value, str) and value.startswith("/"):
            return value
    return ""


def find_course_items(data: Any, limit: int = 60) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    for node in walk(data):
        if not isinstance(node, dict):
            continue
        name = first_str(node, NAME_KEYS)
        uri = action_uri(node)
        prices = {
            key: node[key]
            for key in PRICE_KEYS
            if key in node and isinstance(node[key], (int, float, str)) and str(node[key]).strip()
        }
        course_id = node.get("course_id") or node.get("courseId") or ""
        is_course_link = bool(uri) and ("course" in uri or "target-" in uri)
        if not name or not (prices or is_course_link or course_id):
            continue
        dedupe = (name, uri)
        if dedupe in seen:
            continue
        seen.add(dedupe)
        found.append({"name": name, "uri": uri, "course_id": course_id, "prices": prices})
        if len(found) >= limit:
            break
    return found


def summarize(page_path: str, status_code: int, payload: Any, error_detail: str) -> bool:
    print(f"\n{'=' * 72}")
    print(f"PAGE {page_path}  ->  HTTP {status_code}")
    if payload is None:
        print(f"  ERROR: {error_detail[:300]}")
        return False
    if not isinstance(payload, dict):
        print(f"  Unexpected non-object JSON: {type(payload).__name__}")
        return False

    print(f"  top-level keys: {sorted(payload.keys())}")
    status = payload.get("status")
    reason = payload.get("reason")
    print(f"  envelope: status={status!r} reason={reason!r}")

    data = payload.get("data") if isinstance(payload.get("data"), dict) else {}
    page_info = data.get("page_info") if isinstance(data.get("page_info"), dict) else {}
    info_data = page_info.get("data") if isinstance(page_info.get("data"), dict) else {}
    print(f"  page_info.name={page_info.get('name')!r} title={info_data.get('title')!r}")
    print(f"  data keys: {sorted(data.keys())}")

    page_content = data.get("page_content") if isinstance(data.get("page_content"), dict) else {}
    widgets = page_content.get("widgets") if isinstance(page_content.get("widgets"), list) else []
    print(f"  widgets: {len(widgets)}")
    for index, widget in enumerate(widgets[:40]):
        if not isinstance(widget, dict):
            continue
        wdata = widget.get("data") if isinstance(widget.get("data"), dict) else {}
        title = first_str(wdata, ("title", "translation_key", "heading", "name"))
        counts = {
            key: len(wdata[key])
            for key in ("items", "cards", "contents_list", "subjects", "courses", "tabs")
            if isinstance(wdata.get(key), list)
        }
        suffix = f" {counts}" if counts else ""
        print(f"    [{index}] type={widget.get('type')!r} title={title[:80]!r}{suffix}")
    if len(widgets) > 40:
        print(f"    ... and {len(widgets) - 40} more widgets")

    courses = find_course_items(data)
    print(f"  course-like items: {len(courses)}")
    for item in courses:
        prices = ", ".join(f"{k}={v}" for k, v in item["prices"].items())
        print(f"    - {item['name'][:100]}  uri={item['uri']} id={item['course_id']} {prices}")

    ok = str(status).lower() in {"success", "ok", "200"} or status_code == 200
    return ok


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("pages", nargs="*", help="Catalog page paths/URLs (default: built-in list)")
    parser.add_argument("--out-dir", default="", help="Save raw getPage JSON responses here")
    parser.add_argument("--timeout", type=int, default=30)
    parser.add_argument(
        "--impersonate",
        default="",
        help="Optional curl_cffi browser impersonation target (e.g. chrome) when "
        "CloudFront bot rules block the default TLS fingerprint",
    )
    args = parser.parse_args()

    auth_token = os.environ.get("ALLEN_AUTH_TOKEN") or None
    headers = build_headers(auth_token)
    out_dir = Path(args.out_dir) if args.out_dir else None
    if out_dir:
        out_dir.mkdir(parents=True, exist_ok=True)

    health_status, health_body = get_text(HEALTH_URL, args.timeout)
    print(f"GET {HEALTH_URL} -> HTTP {health_status} {health_body.strip()[:120]}")
    print(f"Catalog endpoint: POST {GET_PAGE_URL} (auth={'yes' if auth_token else 'no'})")

    pages = args.pages or DEFAULT_PAGES
    successes = 0
    for raw_page in pages:
        path, query = split_page_url(raw_page)
        payload_body: dict[str, Any] = {"page_url": path}
        if query:
            payload_body["query_params"] = query
        status_code, payload, error_detail = post_json(
            GET_PAGE_URL, payload_body, headers, args.timeout, impersonate=args.impersonate or None
        )
        if summarize(path, status_code, payload, error_detail):
            successes += 1
        if out_dir and payload is not None:
            safe_name = path.strip("/").replace("/", "__") or "root"
            (out_dir / f"{safe_name}.json").write_text(
                json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8"
            )

    print(f"\nDone: {successes}/{len(pages)} pages returned HTTP/envelope success.")
    return 0 if successes else 2


if __name__ == "__main__":
    sys.exit(main())
