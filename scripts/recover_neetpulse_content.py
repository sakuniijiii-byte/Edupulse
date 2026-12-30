#!/usr/bin/env python3
"""Recover public NEET Pulse content images into a few local ZIP archives.

This is the only script in the import path which makes network requests.  It
reads the already saved snapshot, downloads relative content-image filenames,
and writes one ZIP per test batch plus one notes ZIP.  Failed downloads are
reported and are rendered by the UI as an explicit unavailable placeholder.
No source question or answer is invented or changed.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import html
import json
import re
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable

from prepare_neetpulse import prepare_snapshot, read_json, write_json

CONTENT_IMAGE_BASE = "https://d2lbh14zkcqlst.cloudfront.net/content_data/content_images/"
FILENAME_RE = re.compile(r"^[A-Za-z0-9._-]+\.(?:png|jpe?g|gif|webp|svg|avif)$", re.I)
ANY_IMAGE_RE = re.compile(r"^[A-Za-z0-9._-]+\.[A-Za-z0-9]+$")
MEDIA_RE = re.compile(r"^[a-f0-9-]{36}\.(?:webp|png|jpe?g|gif)$", re.I)
IMG_RE = re.compile(r"<img\b[^>]*?\bsrc\s*=\s*([\"'])(.*?)\1", re.I | re.S)
ESCAPED_QUOTE_RE = re.compile(r"\\+(?=[\"'])")
MAX_IMAGE_BYTES = 20 * 1024 * 1024
MAX_ARCHIVE_BYTES = 80 * 1024 * 1024


def decode_text(value: str) -> str:
    text = value
    for _ in range(2):
        candidate = text.strip()
        if not (candidate.startswith('"') and candidate.endswith('"')):
            break
        try:
            decoded = json.loads(candidate)
        except (ValueError, TypeError):
            break
        if not isinstance(decoded, str) or decoded == text:
            break
        text = decoded
    return text


def walk_strings(value: Any) -> Iterable[str]:
    if isinstance(value, dict):
        for child in value.values():
            yield from walk_strings(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk_strings(child)
    elif isinstance(value, str):
        yield value


def image_sources(value: Any) -> set[str]:
    """Extract image sources from normal and double-encoded HTML strings."""
    found: set[str] = set()
    for raw in walk_strings(value):
        decoded = decode_text(raw)
        for text in {raw, decoded}:
            # Some Hindi records contain src=\\\"file.png\\\" rather than
            # src=\"file.png\". Remove only backslashes immediately before
            # quotes for this extraction pass; the JSON itself is untouched.
            normalized = ESCAPED_QUOTE_RE.sub("", text)
            for match in IMG_RE.finditer(normalized):
                found.add(html.unescape(match.group(2).strip()))
            candidate = html.unescape(text.strip())
            if FILENAME_RE.fullmatch(candidate) and not MEDIA_RE.fullmatch(candidate):
                found.add(candidate)
    return found


def test_image_sources(document: dict[str, Any]) -> set[str]:
    """Collect only fields which the Tests reader can render.

    Explanations and metadata can contain additional historical image URLs;
    they are not part of the CBT question renderer and should not trigger a
    large, unnecessary download.
    """
    found: set[str] = set()
    questions = document.get("questions") if isinstance(document, dict) else None
    if not isinstance(questions, list):
        return found
    for question in questions:
        if not isinstance(question, dict):
            continue
        content = question.get("content") if isinstance(question.get("content"), dict) else question
        qns = content.get("qns_content") if isinstance(content.get("qns_content"), dict) else {}
        values = [qns.get("text"), content.get("text"), question.get("question"), question.get("prompt"),
                  content.get("imageUrl"), content.get("image"), content.get("url")]
        options = content.get("options", question.get("options", []))
        if isinstance(options, list):
            for option in options:
                if isinstance(option, dict):
                    values.extend([option.get("text"), option.get("content"), option.get("value"),
                                   option.get("imageUrl"), option.get("image"), option.get("url")])
                else:
                    values.append(option)
        for value in values:
            if isinstance(value, str):
                found.update(image_sources(value))
    return found


def relative_name(source: str) -> str | None:
    source = html.unescape(source.strip())
    if not source or source.startswith(("data:", "http:", "https:", "//", "/data/neetpulse/")):
        return None
    # Windows paths and arbitrary URLs are not safe archive entry names.
    if ":" in source or "\\" in source:
        return None
    name = source.replace("/", "/").rsplit("/", 1)[-1]
    if not FILENAME_RE.fullmatch(name) or name in {".", ".."} or MEDIA_RE.fullmatch(name):
        return None
    return name


def unsupported_name(source: str) -> bool:
    source = html.unescape(source.strip())
    if not source or source.startswith(("data:", "http:", "https:", "//", "/data/neetpulse/")):
        return False
    name = source.replace("\\", "/").rsplit("/", 1)[-1]
    return bool(ANY_IMAGE_RE.fullmatch(name) and not FILENAME_RE.fullmatch(name))


def archive_for(path: Path, root: Path) -> str | None:
    relative = path.relative_to(root).as_posix()
    parts = relative.split("/")
    if len(parts) >= 3 and parts[0] == "test":
        return f"assets/content-tests/{parts[1]}.zip"
    if len(parts) >= 2 and parts[0] == "revision-chapter":
        return "assets/content-notes.zip"
    return None


def collect_references(root: Path) -> tuple[dict[str, set[str]], dict[str, set[str]], int, list[dict[str, str]]]:
    references: dict[str, set[str]] = defaultdict(set)
    archives: dict[str, set[str]] = defaultdict(set)
    occurrences = 0
    unsupported: list[dict[str, str]] = []
    paths = sorted((root / "test").rglob("*.json")) + sorted((root / "revision-chapter").rglob("*.json"))
    for path in paths:
        archive = archive_for(path, root)
        if not archive:
            continue
        try:
            document = read_json(path)
        except (OSError, json.JSONDecodeError):
            continue
        sources = test_image_sources(document) if path.relative_to(root).parts[0] == "test" else image_sources(document)
        for source in sorted(sources):
            name = relative_name(source)
            if name:
                references[name].add(archive)
                archives[archive].add(name)
                occurrences += 1
            elif unsupported_name(source):
                unsupported.append({"file": str(path.relative_to(root)), "source": source})
    # Keep one unsupported entry per source/location, not one per repeated HTML
    # occurrence; the report remains useful without becoming a second corpus.
    unique_unsupported = list({(item["file"], item["source"]): item for item in unsupported}.values())
    return references, archives, occurrences, unique_unsupported


def valid_image(name: str, body: bytes) -> bool:
    if not body or len(body) > MAX_IMAGE_BYTES:
        return False
    suffix = Path(name).suffix.lower()
    if suffix == ".png":
        return body.startswith(b"\x89PNG\r\n\x1a\n")
    if suffix in {".jpg", ".jpeg"}:
        return body.startswith(b"\xff\xd8\xff")
    if suffix == ".gif":
        return body.startswith((b"GIF87a", b"GIF89a"))
    if suffix == ".webp":
        return len(body) >= 12 and body[:4] == b"RIFF" and body[8:12] == b"WEBP"
    if suffix == ".svg":
        return body.lstrip().startswith((b"<svg", b"<?xml"))
    if suffix == ".avif":
        return len(body) >= 12 and b"ftyp" in body[4:16]
    return False


def download_one(name: str, work: Path) -> dict[str, Any]:
    url = CONTENT_IMAGE_BASE + urllib.parse.quote(name, safe="")
    destination = work / "content" / (hashlib.sha256(url.encode("utf-8")).hexdigest() + Path(name).suffix.lower())
    destination.parent.mkdir(parents=True, exist_ok=True)
    last_error = "unknown error"
    for attempt in range(2):
        try:
            request = urllib.request.Request(url, headers={
                "User-Agent": "EduPulse-neetpulse-content-recovery/1.0",
                "Accept": "image/*, */*",
            })
            with urllib.request.urlopen(request, timeout=25) as response:
                body = response.read(MAX_IMAGE_BYTES + 1)
                content_type = response.headers.get("Content-Type", "")
            if len(body) > MAX_IMAGE_BYTES:
                raise ValueError("image response is too large")
            if content_type.lower().startswith(("text/html", "application/json")):
                raise ValueError(f"unexpected content type {content_type}")
            if not valid_image(name, body):
                raise ValueError("response is not a recognized image")
            destination.write_bytes(body)
            return {"name": name, "url": url, "path": str(destination), "bytes": len(body)}
        except urllib.error.HTTPError as error:
            last_error = f"HTTP {error.code}"
            # Authorization and missing-object responses will not change on a
            # immediate retry. Server errors get one retry below.
            if error.code < 500:
                break
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as error:
            last_error = str(error)
        if attempt == 0:
            continue
    return {"name": name, "url": url, "error": last_error}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_archive_parts(archive: str, names: set[str], downloaded: dict[str, dict[str, Any]], root: Path, work: Path, batch: str) -> list[dict[str, Any]]:
    target = root / archive
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = work / (target.name + ".full.zip")
    with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive_file:
        for name in sorted(names):
            result = downloaded.get(name)
            if result:
                archive_file.write(result["path"], arcname=name)
    written = sum(1 for name in names if downloaded.get(name))
    if temporary.stat().st_size <= MAX_ARCHIVE_BYTES:
        temporary.replace(target)
        return [{"path": archive, "batch": batch, "entries": written, "bytes": target.stat().st_size, "sha256": sha256_file(target)}]

    # GitHub rejects individual files around 100 MB. Split by compressed entry
    # size, leaving headroom for ZIP headers and keeping every part below 80 MiB.
    with zipfile.ZipFile(temporary) as source:
        infos = source.infolist()
        chunks: list[list[zipfile.ZipInfo]] = []
        current: list[zipfile.ZipInfo] = []
        current_size = 0
        for info in infos:
            estimated = current_size + info.compress_size + 256
            if current and estimated > MAX_ARCHIVE_BYTES:
                chunks.append(current)
                current, current_size = [], 0
            current.append(info)
            current_size += info.compress_size + 256
        if current:
            chunks.append(current)
        rows: list[dict[str, Any]] = []
        for index, chunk in enumerate(chunks, 1):
            part = target.with_name(f"{target.stem}-{index}.zip")
            with zipfile.ZipFile(part, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as output:
                for info in chunk:
                    output.writestr(info, source.read(info.filename))
            rows.append({"path": part.relative_to(root).as_posix(), "batch": batch, "entries": len(chunk), "bytes": part.stat().st_size, "sha256": sha256_file(part)})
    temporary.unlink()
    return rows


def recover(root: Path, work: Path, workers: int) -> dict[str, Any]:
    root = root.resolve()
    work.mkdir(parents=True, exist_ok=True)
    references, archives, occurrences, unsupported = collect_references(root)
    names = sorted(references)
    downloaded: dict[str, dict[str, Any]] = {}
    failures: list[dict[str, Any]] = []
    if names:
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
            futures = {executor.submit(download_one, name, work): name for name in names}
            for completed, future in enumerate(concurrent.futures.as_completed(futures), 1):
                result = future.result()
                name = futures[future]
                if "path" in result:
                    downloaded[name] = result
                else:
                    failures.append({
                        "filename": name, "url": result["url"], "error": result["error"],
                        "archives": sorted(references[name]),
                    })
                if completed % 500 == 0 or completed == len(names):
                    print(f"Content images: {completed}/{len(names)} processed ({len(downloaded)} recovered)", flush=True)

    archive_rows: list[dict[str, Any]] = []
    for archive in sorted(archives):
        batch = Path(archive).stem
        rows = write_archive_parts(archive, archives[archive], downloaded, root, work, batch)
        archive_rows.extend(rows)
        for row in rows:
            print(f"Archive {row['path']}: {row['entries']} images, {row['bytes']} bytes", flush=True)

    for item in unsupported:
        failures.append({"filename": item["source"], "error": "unsupported image format", "file": item["file"]})
    report = {
        "format": "edupulse-neetpulse-content-v1",
        "source": "public CloudFront content_images; source JSON remains unchanged",
        "counts": {
            "relativeReferences": occurrences,
            "uniqueRelativeImages": len(names),
            "downloaded": len(downloaded),
            "failed": len(failures),
            "archives": len(archive_rows),
            "archiveEntries": sum(row["entries"] for row in archive_rows),
        },
        "archives": archive_rows,
        "failures": sorted(failures, key=lambda item: (item.get("filename", ""), item.get("file", ""))),
    }
    write_json(root / "content-assets.json", report)
    manifest = prepare_snapshot(root)
    report["manifestCounts"] = manifest.get("counts", {})
    write_json(root / "content-assets.json", report)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("data/neetpulse"))
    parser.add_argument("--work", type=Path, default=Path(tempfile.gettempdir()) / "neetpulse-content-recovery")
    parser.add_argument("--workers", type=int, default=12)
    args = parser.parse_args()
    try:
        report = recover(args.root, args.work, max(1, args.workers))
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(json.dumps(report["counts"], indent=2))
    # A partially recovered snapshot is still useful: failures are explicitly
    # reported and the UI uses its local unavailable placeholder for them.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
