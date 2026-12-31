#!/usr/bin/env python3
"""Download a NEET Pulse API snapshot for the approved GitHub Actions import.

The workflow uploads the resulting directory as a temporary artifact. This
script never commits or pushes content and does not accept a destination URL
from the browser. It is intentionally standard-library only.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

BASE = "https://www.neetpulse.online"
CONTENT_IMAGE_BASE = "https://d2lbh14zkcqlst.cloudfront.net/content_data/content_images/"
ID_RE = re.compile(r"^[A-Za-z0-9._~-]{1,160}$")
MEDIA_RE = re.compile(r"^[a-f0-9-]{36}\.(?:webp|png|jpe?g|gif)$", re.I)
IMAGE_EXTENSIONS = {".webp", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".avif"}
IMAGE_KEYS = {"imageurl", "image", "src", "thumbnail", "poster"}
URL_RE = re.compile(r"(?:https?:)?//[^\s\"'<>]+", re.I)
SRC_RE = re.compile(r"\bsrc\s*=\s*[\"']([^\"']+)[\"']", re.I)


class CrawlError(Exception):
    pass


def clean_id(value: Any, label: str) -> str:
    if not isinstance(value, str) or not ID_RE.fullmatch(value):
        raise CrawlError(f"Invalid {label} ID: {value!r}")
    return value


def api_url(path: str, **params: Any) -> str:
    query = urllib.parse.urlencode({key: value for key, value in params.items() if value is not None})
    return BASE + path + (("?" + query) if query else "")


def request_bytes(url: str, timeout: int = 90) -> tuple[bytes, str]:
    last_error: Exception | None = None
    for attempt in range(4):
        try:
            request = urllib.request.Request(url, headers={
                "User-Agent": "EduPulse-neetpulse-snapshot/1.0",
                "Accept": "application/json, image/*, application/pdf, */*",
            })
            with urllib.request.urlopen(request, timeout=timeout) as response:
                body = response.read()
                content_type = response.headers.get("Content-Type", "")
                if len(body) > 100 * 1024 * 1024:
                    raise CrawlError(f"Response too large: {urllib.parse.urlsplit(url).path}")
                if re.match(r"^text/html", content_type, re.I):
                    raise CrawlError(f"HTML error response from {urllib.parse.urlsplit(url).path}")
                return body, content_type
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError, CrawlError) as error:
            last_error = error
            if attempt < 3:
                time.sleep(1.5 * (2 ** attempt))
    raise CrawlError(f"Request failed after retries: {urllib.parse.urlsplit(url).path}: {last_error}")


def request_json(url: str) -> Any:
    body, _ = request_bytes(url)
    try:
        return json.loads(body.decode("utf-8-sig"))
    except (UnicodeError, json.JSONDecodeError) as error:
        raise CrawlError(f"Invalid JSON from {urllib.parse.urlsplit(url).path}: {error}") from error


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False)
        handle.write("\n")
    temporary.replace(path)


def read_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def test_slug(test: dict[str, Any], batch: str) -> str:
    slug = test.get("slug") or test.get("id")
    if not isinstance(slug, str):
        raise CrawlError(f"Test in {batch} has no slug")
    if slug.startswith(batch + "--"):
        slug = slug[len(batch) + 2 :]
    return clean_id(slug, "test slug")


def complete_test(document: dict[str, Any]) -> bool:
    questions = document.get("questions")
    if not isinstance(questions, list):
        return False
    test = document.get("test") if isinstance(document.get("test"), dict) else {}
    try:
        total = int(test.get("totalQuestions") or 0)
    except (TypeError, ValueError):
        total = 0
    return not total or len(questions) >= total


def crawl_test(batch: str, test: dict[str, Any], raw: Path) -> str:
    slug = test_slug(test, batch)
    # The API addresses tests by batch and slug, not by display name.
    all_url = api_url("/api/test", batch=batch, test=slug, page="all")
    document: dict[str, Any] = {}
    try:
        document = request_json(all_url)
        if isinstance(document, dict) and complete_test(document):
            write_json(raw / "test" / batch / f"{slug}.json", document)
            return f"{batch}/{slug}: {len(document.get('questions') or [])} questions (all)"
    except CrawlError as error:
        print(f"  all-page fallback for {batch}/{slug}: {error}", flush=True)

    metadata = document.get("test") if isinstance(document, dict) and isinstance(document.get("test"), dict) else {}
    total_pages = int(metadata.get("totalPages") or test.get("pageCount") or 0)
    if total_pages < 1:
        raise CrawlError(f"Cannot paginate {batch}/{slug}: no totalPages")
    pages: list[dict[str, Any]] = []
    for page in range(1, total_pages + 1):
        page_document = request_json(api_url("/api/test", batch=batch, test=slug, page=page))
        if not isinstance(page_document, dict) or not isinstance(page_document.get("questions"), list):
            raise CrawlError(f"Invalid page {page} for {batch}/{slug}")
        pages.append(page_document)
        write_json(raw / "test" / batch / slug / f"page-{page}.json", page_document)
    questions = sum(len(page["questions"]) for page in pages)
    if questions < int(metadata.get("totalQuestions") or test.get("questionCount") or questions):
        raise CrawlError(f"Incomplete paginated response for {batch}/{slug}: {questions} questions")
    return f"{batch}/{slug}: {questions} questions ({total_pages} pages)"


def crawl_batch(batch: dict[str, Any], raw: Path) -> list[str]:
    batch_id = clean_id(batch.get("id"), "batch")
    catalog = request_json(api_url("/api/tests", batch=batch_id))
    if not isinstance(catalog, dict) or not isinstance(catalog.get("tests"), list):
        raise CrawlError(f"Invalid test catalog for {batch_id}")
    write_json(raw / "tests" / f"{batch_id}.json", catalog)
    messages: list[str] = []
    seen: set[str] = set()
    for test in catalog["tests"]:
        if not isinstance(test, dict):
            continue
        slug = test_slug(test, batch_id)
        if slug in seen:
            messages.append(f"{batch_id}/{slug}: duplicate catalog slug retained; API content fetched once")
            continue
        seen.add(slug)
        messages.append(crawl_test(batch_id, test, raw))
    return messages


def crawl_subject(subject: dict[str, Any], raw: Path) -> list[str]:
    subject_id = clean_id(subject.get("id"), "subject")
    catalog = request_json(api_url("/api/revision-chapters", subject=subject_id))
    if not isinstance(catalog, dict) or not isinstance(catalog.get("chapters"), list):
        raise CrawlError(f"Invalid chapter catalog for {subject_id}")
    write_json(raw / "revision-chapters" / f"{subject_id}.json", catalog)
    messages: list[str] = []
    for chapter in catalog["chapters"]:
        if not isinstance(chapter, dict):
            continue
        chapter_id = clean_id(chapter.get("id"), "chapter")
        detail = request_json(api_url("/api/revision-chapter", chapter=chapter_id))
        if not isinstance(detail, dict) or not isinstance(detail.get("materials"), list):
            raise CrawlError(f"Invalid revision chapter response for {chapter_id}")
        write_json(raw / "revision-chapter" / f"{chapter_id}.json", detail)
        manifest = detail.get("manifest") if isinstance(detail.get("manifest"), dict) else {}
        root_count = len(detail["materials"])
        resolved_count = manifest.get("resolved_material_count")
        if isinstance(resolved_count, int) and resolved_count > root_count:
            messages.append(f"{chapter_id}: API returned {root_count} root materials; manifest reports {resolved_count} resolved materials")
        else:
            messages.append(f"{chapter_id}: {root_count} materials")
    return messages


def normalized_text(value: str) -> str:
    return value.replace("\\/", "/")


def image_extension(url: str, content_type: str = "") -> str:
    path = urllib.parse.urlsplit(url).path.lower()
    suffix = Path(path).suffix
    if suffix in IMAGE_EXTENSIONS:
        return suffix
    return {
        "image/webp": ".webp", "image/png": ".png", "image/jpeg": ".jpg",
        "image/gif": ".gif", "image/svg+xml": ".svg", "image/avif": ".avif",
    }.get(content_type.split(";", 1)[0].lower(), ".img")


def safe_url_label(url: str) -> str:
    parsed = urllib.parse.urlsplit(url if url.startswith(("http:", "https:")) else "https:" + url)
    return urllib.parse.urlunsplit((parsed.scheme, parsed.netloc, parsed.path, "", ""))


def collect_assets(value: Any, key: str = "") -> tuple[set[str], set[str]]:
    """Return external image URLs and revision-media filenames in a JSON value."""
    external: set[str] = set()
    media: set[str] = set()
    if isinstance(value, dict):
        for child_key, child in value.items():
            child_external, child_media = collect_assets(child, child_key.lower())
            external.update(child_external)
            media.update(child_media)
        return external, media
    if isinstance(value, list):
        for child in value:
            child_external, child_media = collect_assets(child, key)
            external.update(child_external)
            media.update(child_media)
        return external, media
    if not isinstance(value, str):
        return external, media
    text = normalized_text(value)
    if key == "mediafile" and MEDIA_RE.fullmatch(text):
        media.add(text)
        return external, media
    candidates: list[str] = []
    if key in IMAGE_KEYS and text and not text.startswith("data:"):
        candidates.append(text.strip())
    candidates.extend(match.group(0) for match in SRC_RE.finditer(text))
    candidates.extend(match.group(0) for match in URL_RE.finditer(text))
    for candidate in candidates:
        candidate = candidate.strip().rstrip("),;")
        if not candidate or candidate.startswith("data:"):
            continue
        if candidate.startswith("//"):
            candidate = "https:" + candidate
        parsed = urllib.parse.urlsplit(candidate)
        is_image = Path(parsed.path).suffix.lower() in IMAGE_EXTENSIONS
        if is_image or key in IMAGE_KEYS or "<img" in text.lower():
            if candidate.startswith(("http://", "https://")):
                external.add(candidate)
            elif re.fullmatch(r"[A-Za-z0-9._-]+\.(?:webp|png|jpe?g|gif|svg|avif)", candidate, re.I):
                external.add(CONTENT_IMAGE_BASE + urllib.parse.quote(candidate))
    return external, media


def rewrite_assets(value: Any, replacements: dict[str, str]) -> Any:
    if isinstance(value, dict):
        return {key: rewrite_assets(child, replacements) for key, child in value.items()}
    if isinstance(value, list):
        return [rewrite_assets(child, replacements) for child in value]
    if not isinstance(value, str):
        return value
    text = normalized_text(value)
    for original, replacement in replacements.items():
        text = text.replace(original, replacement)
    return text


def download_external(url: str, raw: Path) -> tuple[str, str]:
    body, content_type = request_bytes(url, timeout=120)
    if not body:
        raise CrawlError("empty image response")
    if content_type.lower().startswith(("application/json", "text/plain", "text/html")):
        raise CrawlError(f"Unexpected image response content type: {content_type}")
    extension = image_extension(url, content_type)
    if extension == ".img" and not content_type.lower().startswith("image/"):
        raise CrawlError(f"Unrecognized image response content type: {content_type}")
    digest = hashlib.sha256(url.encode("utf-8")).hexdigest()
    filename = digest + extension
    target = raw / "external" / filename
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(body)
    return url, f"/data/neetpulse/assets/external/{filename}"


def download_media(filename: str, raw: Path) -> None:
    body, content_type = request_bytes(api_url("/api/revision-media", file=filename), timeout=120)
    if not body or content_type.lower().startswith("application/json"):
        raise CrawlError(f"Revision media {filename} was not an image")
    target = raw / "media" / filename
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(body)


def process_assets(raw: Path, workers: int) -> tuple[dict[str, str], list[str]]:
    json_paths = sorted(path for path in raw.rglob("*") if path.is_file() and path.suffix.lower() == ".json")
    external: set[str] = set()
    media: set[str] = set()
    for path in json_paths:
        found_external, found_media = collect_assets(read_json(path))
        external.update(found_external)
        media.update(found_media)
    replacements: dict[str, str] = {}
    warnings: list[str] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
        media_futures = {executor.submit(download_media, filename, raw): filename for filename in sorted(media)}
        for future in concurrent.futures.as_completed(media_futures):
            filename = media_futures[future]
            try:
                future.result()
            except Exception as error:
                warnings.append(f"Media download failed for {filename}: {error}")
        external_futures = {executor.submit(download_external, url, raw): url for url in sorted(external)}
        for future in concurrent.futures.as_completed(external_futures):
            url = external_futures[future]
            try:
                original, local = future.result()
                replacements[original] = local
            except Exception as error:
                warnings.append(f"Image download failed for {safe_url_label(url)}: {error}")
    if replacements:
        for path in json_paths:
            write_json(path, rewrite_assets(read_json(path), replacements))
    return replacements, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="Raw snapshot directory")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--skip-media", action="store_true", help="JSON-only diagnostic crawl")
    args = parser.parse_args()
    raw = args.output.resolve()
    raw.mkdir(parents=True, exist_ok=True)
    warnings: list[str] = []
    messages: list[str] = []
    try:
        batches = request_json(api_url("/api/batches"))
        subjects = request_json(api_url("/api/revision-subjects"))
        if not isinstance(batches, dict) or not isinstance(batches.get("batches"), list):
            raise CrawlError("Invalid batches response")
        if not isinstance(subjects, dict) or not isinstance(subjects.get("subjects"), list):
            raise CrawlError("Invalid revision subjects response")
        write_json(raw / "batches.json", batches)
        write_json(raw / "subjects.json", subjects)
        print(f"Catalogs: {len(batches['batches'])} batches, {len(subjects['subjects'])} subjects", flush=True)
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as executor:
            batch_futures = [executor.submit(crawl_batch, batch, raw) for batch in batches["batches"]]
            for future in concurrent.futures.as_completed(batch_futures):
                messages.extend(future.result())
                print(f"Completed batch: {messages[-1] if messages else 'unknown'}", flush=True)
            subject_futures = [executor.submit(crawl_subject, subject, raw) for subject in subjects["subjects"]]
            for future in concurrent.futures.as_completed(subject_futures):
                messages.extend(future.result())
                print(f"Completed subject: {messages[-1] if messages else 'unknown'}", flush=True)
        if not args.skip_media:
            replacements, asset_warnings = process_assets(raw, args.workers)
            warnings.extend(asset_warnings)
            print(f"Assets: {len(replacements)} external images localized", flush=True)
        report = {
            "source": BASE,
            "batches": len(batches["batches"]),
            "subjects": len(subjects["subjects"]),
            "messages": messages,
            "warnings": warnings,
        }
        write_json(raw / "crawl-report.json", report)
        print(json.dumps({"output": str(raw), "messages": len(messages), "warnings": len(warnings)}, indent=2), flush=True)
        if warnings:
            print("Warnings were recorded; inspect crawl-report.json before using the snapshot.", file=sys.stderr)
        return 0
    except Exception as error:
        write_json(raw / "crawl-report.json", {"source": BASE, "messages": messages, "warnings": warnings, "fatal": str(error)})
        print(f"fatal: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
