#!/usr/bin/env python3
"""Probe GetMarks (web.getmarks.app) catalogue APIs for a book title.

Purpose: confirm or deny whether a book (default search: HC Verma) is
listed under the NEET UG catalogues of the MARKS app, using only
catalogue-level metadata endpoints. This script never downloads question
bodies: for the Textbook Solutions book endpoint (whose payload embeds
questions) it keeps only book metadata and chapter names/counts.

Endpoints (reverse-engineered 2026-12-31 from the public Next.js chunks
served by web.getmarks.app; see GETMARKS-PROBE-REPORT.md):

  NEET Book Bundle (API v4, Bearer)
    GET /api/v4/neet/books
    GET /api/v4/neet/books/{bookId}/subjects
    GET /api/v4/neet/subject/{subjectId}?platform=web&limit=100&offset=0
        &module=booksBundle&moduleId={bookId}   (chapter titles only)
    GET /api/v4/neet/progress/books/{bookId}
    GET /api/v4/neet/dashboard?platform=web
    GET /api/v4/neet/subjects?module=booksBundle

  Textbook Solutions / TBS (API v1 in the web JS, Bearer)
    GET /api/v1/tbs/dashboard/details
    GET /api/v1/tbs/dashboard/last-seen-books
    GET /api/v1/tbs/section/filters
    GET /api/v1/tbs/section/{sectionId}
    GET /api/v1/tbs/section/{sectionId}/book/{bookId}

Unauthenticated, every /api/v4/* path returns
  401 {"success":false,"error":{"code":"authTokenError", ...}}
and /api/v1/* returned 404 ("Can't find ... on this server!") when
probed server-side without a token, so a logged-in token is required
to actually list books. Pass your OWN account's Bearer token via the
GETMARKS_TOKEN environment variable (e.g. copied from the Network tab
of your own logged-in browser session). Never commit or share it.

Usage:
  GETMARKS_TOKEN=... python3 scripts/probe-getmarks.py
  GETMARKS_TOKEN=... python3 scripts/probe-getmarks.py --search verma
  python3 scripts/probe-getmarks.py --no-auth --output /tmp/probe.json

Standard-library only. GET requests only.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

DEFAULT_BASE = "https://production.getmarks.app"
USER_AGENT = "EduPulse-getmarks-probe/1.0"


def is_localhost(base: str) -> bool:
    host = urllib.parse.urlparse(base).hostname or ""
    return host in {"127.0.0.1", "localhost", "::1"}


def http_get_json(
    url: str, token: str | None, timeout: int
) -> tuple[int, Any, str]:
    """GET url, return (status, parsed_json_or_None, body_snippet)."""
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8", "replace")
            status = response.status
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")
        status = exc.code
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return 0, None, f"network error: {exc}"
    try:
        parsed = json.loads(body)
    except (json.JSONDecodeError, ValueError):
        parsed = None
    return status, parsed, body[:300].replace("\n", " ")


def data_of(payload: Any) -> Any:
    """Unwrap the API's {success, data} envelope when present."""
    if isinstance(payload, dict) and "data" in payload:
        return payload.get("data")
    return payload


def title_matches(book: dict, needle: str) -> bool:
    if not needle:
        return True
    haystack = " ".join(
        str(book.get(key) or "")
        for key in ("title", "fullName", "shortName", "name", "description")
    ).lower()
    return needle.lower() in haystack


def strip_question_content(obj: Any, depth: int = 0) -> Any:
    """Drop question bodies from a payload, keep catalogue metadata.

    The TBS book payload embeds chapters -> sections -> questions.
    Keep chapter names and question *counts*, never question text.
    """
    if depth > 8:
        return "<truncated>"
    if isinstance(obj, dict):
        out: dict[str, Any] = {}
        for key, value in obj.items():
            if key in {"question", "questions", "questionText", "text"}:
                if isinstance(value, list):
                    out[key] = f"<{len(value)} items redacted>"
                elif isinstance(value, dict):
                    out[key] = "<redacted>"
                continue
            out[key] = strip_question_content(value, depth + 1)
        return out
    if isinstance(obj, list):
        return [strip_question_content(v, depth + 1) for v in obj]
    return obj


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--search",
        default="verma",
        help="case-insensitive substring to look for in book titles "
        "(default: verma; empty string matches every book)",
    )
    parser.add_argument(
        "--base-url",
        default=DEFAULT_BASE,
        help=f"API origin (default: {DEFAULT_BASE})",
    )
    parser.add_argument(
        "--no-auth",
        action="store_true",
        help="send no Authorization header (reproduces the "
        "unauthenticated probe: expect 401 on /api/v4/*)",
    )
    parser.add_argument("--timeout", type=int, default=20)
    parser.add_argument(
        "--output",
        help="also write the full (question-redacted) JSON report here",
    )
    args = parser.parse_args()

    base = args.base_url.rstrip("/")
    if not (base.startswith("https://") or is_localhost(base)):
        parser.error("--base-url must be https (http only for localhost tests)")

    token = None if args.no_auth else os.environ.get("GETMARKS_TOKEN")
    if not args.no_auth and not token:
        print(
            "No GETMARKS_TOKEN set and --no-auth not given; "
            "proceeding unauthenticated "
            "(catalogue endpoints are expected to return 401).",
            file=sys.stderr,
        )

    report: dict[str, Any] = {
        "base_url": base,
        "search": args.search,
        "authenticated": bool(token),
        "probes": [],
        "books_bundle": {"matches": [], "all_books": []},
        "textbook_solutions": {"matches": [], "sections": []},
    }
    probe_log: list[str] = []

    def probe(label: str, path: str) -> tuple[int, Any]:
        url = base + path
        status, parsed, snippet = http_get_json(url, token, args.timeout)
        # Never persist a successful response body in the report: some
        # catalogue payloads (TBS book detail) embed question content.
        # Error bodies are small JSON errors and are safe to keep.
        stored_snippet = snippet if status not in (200, 201) else "<200 OK, body not stored>"
        report["probes"].append(
            {
                "label": label,
                "path": path,
                "status": status,
                "snippet": stored_snippet,
            }
        )
        probe_log.append(f"{status or 'ERR':>4}  GET {path}  ({label})")
        if status not in (200, 201) and snippet:
            probe_log.append(f"      -> {snippet[:200]}")
        return status, parsed

    # --- NEET Book Bundle (API v4) ------------------------------------
    status, payload = probe("NEET books list", "/api/v4/neet/books")
    books: list[dict] = []
    if status == 200:
        data = data_of(payload) or {}
        if isinstance(data, dict):
            books = data.get("books") or []
            report["books_bundle"]["module_title"] = (
                (data.get("module") or {}).get("title")
            )
    for book in books if isinstance(books, list) else []:
        if not isinstance(book, dict):
            continue
        entry = {
            "_id": book.get("_id"),
            "title": book.get("title"),
            "position": book.get("position"),
            "isComingSoon": book.get("isComingSoon"),
        }
        report["books_bundle"]["all_books"].append(entry)
        if title_matches(book, args.search):
            match: dict[str, Any] = dict(entry)
            book_id = book.get("_id")
            if book_id:
                s2, p2 = probe(
                    f"subjects of {book.get('title')}",
                    f"/api/v4/neet/books/{book_id}/subjects",
                )
                if s2 == 200:
                    d2 = data_of(p2) or {}
                    if isinstance(d2, dict):
                        match["subjects"] = [
                            {"_id": s.get("_id"), "title": s.get("title")}
                            for s in (d2.get("subjects") or [])
                            if isinstance(s, dict)
                        ]
                        match["book"] = d2.get("book")
                s3, _ = probe(
                    f"progress of {book.get('title')}",
                    f"/api/v4/neet/progress/books/{book_id}",
                )
                match["progress_status"] = s3
                # Chapter titles per subject (metadata only; the
                # questionset endpoint is never called). Endpoint from
                # webpack module 43759 in chunk 6190 of the web build:
                # GET /neet/subject/{id}?{filters}&platform=web
                #     &limit=25&offset=0&module=booksBundle&moduleId={bookId}
                # -> data.chapters.data[] {_id,title,neetModuleId,
                #    neetQuestionSetId,progress{attemptedQs,totalQs}}
                chapter_groups = []
                for subj in match.get("subjects") or []:
                    sid = subj.get("_id")
                    if not sid:
                        continue
                    s4, p4 = probe(
                        f"chapters of {subj.get('title')}",
                        f"/api/v4/neet/subject/{sid}?platform=web&limit=100"
                        f"&offset=0&module=booksBundle&moduleId={book_id}",
                    )
                    if s4 != 200:
                        continue
                    d4 = data_of(p4) or {}
                    raw = (
                        (d4.get("chapters") or {}).get("data")
                        if isinstance(d4, dict)
                        else None
                    )
                    chapters = []
                    for ch in raw or []:
                        if not isinstance(ch, dict):
                            continue
                        prog = ch.get("progress")
                        if not isinstance(prog, dict):
                            prog = {}
                        chapters.append(
                            {
                                "_id": ch.get("_id"),
                                "title": ch.get("title") or ch.get("shortName"),
                                "attemptedQs": prog.get("attemptedQs"),
                                "totalQs": prog.get("totalQs"),
                                "hasQuestionset": bool(
                                    ch.get("neetModuleId")
                                    and ch.get("neetQuestionSetId")
                                ),
                            }
                        )
                    chapter_groups.append(
                        {"subject": subj.get("title"), "chapters": chapters}
                    )
                if chapter_groups:
                    match["chapters_by_subject"] = chapter_groups
            report["books_bundle"]["matches"].append(match)

    # --- NEET dashboard / subjects (context, status only) -------------
    probe("NEET dashboard", "/api/v4/neet/dashboard?platform=web")
    probe(
        "NEET subjects (module=booksBundle)",
        "/api/v4/neet/subjects?module=booksBundle",
    )

    # --- Textbook Solutions / TBS (API v1 in web JS) ------------------
    tbs_status, tbs_payload = probe(
        "TBS sections dashboard", "/api/v1/tbs/dashboard/details"
    )
    if tbs_status == 404:
        # The web build still calls /api/v1/tbs/... but the production
        # host answered 404 unauthenticated; record the v4-shaped
        # variant once so a token holder can see if it is mounted.
        probe("TBS sections dashboard (v4 variant)", "/api/v4/tbs/dashboard/details")

    sections: list[dict] = []
    if tbs_status == 200:
        data = data_of(tbs_payload)
        if isinstance(data, list):
            sections = data
    for section in sections if isinstance(sections, list) else []:
        if not isinstance(section, dict):
            continue
        section_entry = {
            "_id": section.get("_id"),
            "title": section.get("title"),
            "book_count": len(section.get("books") or [])
            if isinstance(section.get("books"), list)
            else None,
        }
        report["textbook_solutions"]["sections"].append(section_entry)
        section_id = section.get("_id")
        if not section_id:
            continue
        s2, p2 = probe(
            f"TBS section {section.get('title')}",
            f"/api/v1/tbs/section/{section_id}",
        )
        if s2 != 200:
            continue
        d2 = data_of(p2) or {}
        book_refs = d2.get("books") if isinstance(d2, dict) else None
        for ref in book_refs or []:
            book = ref.get("bookId") if isinstance(ref, dict) else None
            if not isinstance(book, dict):
                continue
            if not title_matches(book, args.search):
                continue
            match = {
                "section": section_entry,
                "_id": book.get("_id"),
                "fullName": book.get("fullName"),
                "shortName": book.get("shortName"),
                "description": book.get("description"),
            }
            book_id = book.get("_id")
            if book_id:
                s3, p3 = probe(
                    f"TBS book {book.get('fullName')}",
                    f"/api/v1/tbs/section/{section_id}/book/{book_id}",
                )
                if s3 == 200:
                    clean = strip_question_content(data_of(p3) or {})
                    chapters = clean.get("chapters") if isinstance(clean, dict) else None
                    if isinstance(chapters, list):
                        match["chapters"] = [
                            {
                                "name": c.get("name") or c.get("title"),
                                "availableQuestions": c.get("availableQuestions"),
                            }
                            for c in chapters
                            if isinstance(c, dict)
                        ]
                    else:
                        match["book_payload_keys"] = (
                            list(clean.keys()) if isinstance(clean, dict) else None
                        )
            report["textbook_solutions"]["matches"].append(match)

    for line in probe_log:
        print(line)

    bundle_matches = report["books_bundle"]["matches"]
    tbs_matches = report["textbook_solutions"]["matches"]
    print()
    if bundle_matches or tbs_matches:
        print(f"FOUND {args.search!r} in:")
        for m in bundle_matches:
            print(f"  [NEET Book Bundle] {m.get('title')}  _id={m.get('_id')}")
            for s in m.get("subjects") or []:
                print(f"      subject: {s.get('title')} ({s.get('_id')})")
            for grp in m.get("chapters_by_subject") or []:
                print(f"      chapters in {grp.get('subject')}:")
                for c in grp.get("chapters") or []:
                    print(
                        f"          - {c.get('title')} "
                        f"({c.get('attemptedQs')}/{c.get('totalQs')} Qs)"
                    )
        for m in tbs_matches:
            print(
                f"  [Textbook Solutions] {m.get('fullName')}  "
                f"_id={m.get('_id')}  section={m['section'].get('title')}"
            )
            for c in m.get("chapters") or []:
                print(f"      chapter: {c.get('name')} ({c.get('availableQuestions')} Qs)")
    elif not token:
        print(
            f"INCONCLUSIVE: no token supplied, so catalogue endpoints did "
            f"not return book lists. Re-run with GETMARKS_TOKEN=<your own "
            f"Bearer token> to search for {args.search!r}."
        )
    elif any(p["status"] in (401, 403) for p in report["probes"]):
        print(
            "INCONCLUSIVE: catalogue endpoints returned 401/403 - the "
            "token may be expired. Log in again and refresh the token."
        )
    elif any(p["status"] == 404 for p in report["probes"] if "tbs" in p["path"]):
        print(
            "NOT FOUND in the NEET Book Bundle catalogue returned by "
            "/api/v4/neet/books; TBS /api/v1/* returned 404 on this host "
            "(see GETMARKS-PROBE-REPORT.md). Try the mobile app's TBS "
            "catalogue or re-check after a redeploy."
        )
    else:
        print(
            f"NOT FOUND: {args.search!r} is not in the catalogues "
            f"returned by this probe."
        )

    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2, ensure_ascii=False)
        print(f"\nReport written to {args.output} (token not included).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
