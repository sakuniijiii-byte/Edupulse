#!/usr/bin/env python3
"""Import a user-supplied NEET Pulse JSON/ZIP snapshot into data/neetpulse.

This script deliberately performs no network requests. It accepts either a
single JSON export, a directory of API responses, or a ZIP of those responses.
The resulting files are static and can be served by EduPulse without the live
NEET Pulse proxy.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import shutil
import sys
import tempfile
import zipfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any

FORMAT = "edupulse-neetpulse-local-v1"
ID_RE = re.compile(r"^[A-Za-z0-9._~-]{1,160}$")
MEDIA_RE = re.compile(r"^[a-f0-9-]{36}\.(?:webp|png|jpe?g|gif)$", re.I)
ROUTES = {
    "/api/batches": "batches.json",
    "/api/revision-subjects": "subjects.json",
    "/api/tests": "tests/{batch}.json",
    "/api/test": "test/{batch}/{test}.json",
    "/api/revision-chapters": "revision-chapters/{subject}.json",
    "/api/revision-chapter": "revision-chapter/{chapter}.json",
    "/api/syllabus": "syllabus/{batch}/{test}",
    "/api/revision-media": "media/{file}",
}


class ExportError(Exception):
    pass


def safe_relative(value: str) -> str:
    value = str(value).replace("\\", "/")
    if not value or value.startswith("/") or re.match(r"^[A-Za-z]:", value):
        raise ExportError(f"Unsafe archive path: {value!r}")
    parts = [part for part in value.split("/") if part not in ("", ".")]
    if not parts or any(part == ".." for part in parts):
        raise ExportError(f"Unsafe archive path: {value!r}")
    return "/".join(parts)


def output_path(output: Path, relative: str) -> Path:
    return output.joinpath(*safe_relative(relative).split("/"))


def clean_id(value: Any, label: str) -> str:
    if not isinstance(value, str) or not ID_RE.fullmatch(value):
        raise ExportError(f"Invalid or missing {label} ID: {value!r}")
    return value


def read_json(path: Path) -> Any:
    try:
        with path.open("r", encoding="utf-8-sig") as handle:
            return json.load(handle)
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise ExportError(f"Cannot read JSON file {path}: {error}") from error


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    temporary.replace(path)


def unpack(source: Path, work: Path) -> Path:
    if source.is_dir():
        return source
    if source.suffix.lower() == ".json":
        raise ExportError("A single JSON file is handled separately")
    if source.suffix.lower() != ".zip":
        raise ExportError("Input must be a .zip, .json, or directory")
    destination = work / "unpacked"
    destination.mkdir(parents=True)
    try:
        with zipfile.ZipFile(source) as archive:
            for info in archive.infolist():
                if info.is_dir():
                    continue
                relative = safe_relative(info.filename)
                target = output_path(destination, relative)
                target.parent.mkdir(parents=True, exist_ok=True)
                with archive.open(info) as incoming, target.open("wb") as outgoing:
                    shutil.copyfileobj(incoming, outgoing)
    except (zipfile.BadZipFile, OSError) as error:
        raise ExportError(f"Cannot unpack {source}: {error}") from error
    return destination


def path_hints(relative: str) -> dict[str, str]:
    parts = list(PurePosixPath(relative).parts)
    parts = [part[:-5] if part.lower().endswith(".json") else part for part in parts]
    hints: dict[str, str] = {}
    for index, part in enumerate(parts):
        if part in ("test", "tests") and index + 1 < len(parts):
            hints["batch"] = parts[index + 1]
            if index + 2 < len(parts):
                hints["test"] = parts[index + 2]
        elif part == "revision-chapters" and index + 1 < len(parts):
            hints["subject"] = parts[index + 1]
        elif part == "revision-chapter" and index + 1 < len(parts):
            hints["chapter"] = parts[index + 1]
    return hints


def object_id(value: Any) -> str | None:
    if isinstance(value, dict):
        value = value.get("id")
    return value if isinstance(value, str) and ID_RE.fullmatch(value) else None


def test_slug(test: dict[str, Any], batch: str | None = None) -> str | None:
    slug = test.get("slug") or test.get("id")
    if not isinstance(slug, str):
        return None
    if batch and slug.startswith(batch + "--"):
        slug = slug[len(batch) + 2 :]
    return slug if ID_RE.fullmatch(slug) else None


def test_batch(test: dict[str, Any], hints: dict[str, str]) -> str | None:
    batch = object_id(test.get("batchId")) or object_id(test.get("batch")) or hints.get("batch")
    if batch:
        return batch
    identifier = test.get("id")
    if isinstance(identifier, str) and "--" in identifier:
        candidate = identifier.split("--", 1)[0]
        if ID_RE.fullmatch(candidate):
            return candidate
    return None


def page_number(document: dict[str, Any]) -> int:
    page = document.get("page", 1)
    if isinstance(page, int) or (isinstance(page, str) and page.isdigit()):
        return int(page)
    return 0 if page == "all" else 1


def question_identity(question: Any) -> str:
    """Return a stable identity so overlapping API pages do not duplicate questions."""
    if isinstance(question, dict):
        for key in ("id", "unique_identifier"):
            value = question.get(key)
            if isinstance(value, str) and value:
                return f"id:{value}"
    return "json:" + json.dumps(question, ensure_ascii=False, sort_keys=True)


def unique_questions(documents: list[dict[str, Any]]) -> list[Any]:
    questions: list[Any] = []
    seen: set[str] = set()
    for document in documents:
        for question in document.get("questions") or []:
            identity = question_identity(question)
            if identity in seen:
                continue
            seen.add(identity)
            questions.append(question)
    return questions


def merge_test_documents(documents: list[dict[str, Any]], expected_count: int = 0) -> dict[str, Any]:
    if not documents:
        raise ExportError("Cannot merge an empty test response")

    def total_questions(document: dict[str, Any]) -> int:
        test = document.get("test") if isinstance(document.get("test"), dict) else {}
        try:
            return int(test.get("totalQuestions") or 0)
        except (TypeError, ValueError):
            return 0

    all_pages = [document for document in documents if document.get("page") == "all"]
    # A complete all-page response is preferable: it preserves the source order
    # and avoids asking the client to fetch every numbered page again.
    complete_all = []
    for document in all_pages:
        questions = document.get("questions")
        if not isinstance(questions, list) or not questions:
            continue
        total = total_questions(document)
        required = expected_count or total
        if not required or len(questions) >= required:
            complete_all.append(document)
    if complete_all:
        merged = dict(complete_all[-1])
        merged["questions"] = unique_questions([complete_all[-1]])
        expected = expected_count or total_questions(merged)
        merged["exportComplete"] = bool(merged["questions"]) and (not expected or len(merged["questions"]) >= expected)
        merged["mergedFromPages"] = ["all"]
        return merged

    # If page=all was truncated, numbered pages can still provide the complete
    # test. Prefer them, then use any missing questions from the partial all-page
    # response without duplicating overlapping IDs.
    by_page: dict[int, dict[str, Any]] = {}
    for document in documents:
        page = page_number(document)
        if page < 1:
            continue
        previous = by_page.get(page)
        if previous is None or len(document.get("questions") or []) > len(previous.get("questions") or []):
            by_page[page] = document
    ordered = [by_page[page] for page in sorted(by_page)]
    source_documents = ordered + all_pages if ordered else all_pages or documents
    merged = dict(source_documents[0])
    questions = unique_questions(source_documents)
    if questions and all(isinstance(question, dict) for question in questions):
        def sequence_key(question: dict[str, Any]) -> tuple[int, int]:
            try:
                return (0, int(question.get("sequence") or 0))
            except (TypeError, ValueError):
                return (1, 0)
        if all(sequence_key(question)[0] == 0 for question in questions):
            questions.sort(key=sequence_key)
    merged["questions"] = questions
    merged["page"] = "all"
    merged["mergedFromPages"] = sorted(by_page) if ordered else ["all"]
    test = merged.get("test") if isinstance(merged.get("test"), dict) else {}
    try:
        total_pages = int(test.get("totalPages") or 0)
    except (TypeError, ValueError):
        total_pages = 0
    expected = expected_count or total_questions(merged)
    pages_complete = not ordered or not total_pages or set(range(1, total_pages + 1)).issubset(by_page)
    merged["exportComplete"] = bool(questions) and pages_complete and (not expected or len(questions) >= expected)
    return merged


def merge_chapter_documents(documents: list[dict[str, Any]]) -> dict[str, Any]:
    merged = dict(documents[0])
    materials: list[Any] = []
    seen: set[str] = set()
    for document in documents:
        for material in document.get("materials") or []:
            identifier = material.get("id") if isinstance(material, dict) else None
            if isinstance(identifier, str) and identifier in seen:
                continue
            if isinstance(identifier, str):
                seen.add(identifier)
            materials.append(material)
    merged["materials"] = materials
    return merged


def prepare_output(output: Path) -> dict[str, Any]:
    """Run the sibling metadata preparer for both archive and raw imports."""
    script = Path(__file__).with_name("prepare_neetpulse.py")
    spec = importlib.util.spec_from_file_location("edupulse_prepare_neetpulse", script)
    if spec is None or spec.loader is None:
        raise ExportError(f"Cannot load metadata preparer: {script}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.prepare_snapshot(output)


def copy_canonical_archive(source_root: Path, output: Path) -> bool:
    manifests = []
    for path in source_root.rglob("manifest.json"):
        try:
            value = read_json(path)
        except ExportError:
            continue
        if isinstance(value, dict) and value.get("format") == FORMAT:
            manifests.append((path, value))
    if not manifests:
        return False
    if len(manifests) != 1:
        raise ExportError("The archive contains more than one NEET Pulse manifest")
    manifest_path, manifest = manifests[0]
    base = manifest_path.parent
    routes = manifest.get("routes")
    if not isinstance(routes, dict) or not all(isinstance(key, str) and isinstance(value, str) for key, value in routes.items()):
        raise ExportError("The local manifest has no valid routes map")
    for route in routes.values():
        safe_relative(route)
    for path in base.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(base)
        target = output_path(output, relative.as_posix())
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)
    return True


def import_snapshot(source: Path, output: Path, force: bool = False) -> dict[str, Any]:
    source = source.resolve()
    output = output.resolve()
    if source.is_dir():
        try:
            output.relative_to(source)
        except ValueError:
            pass
        else:
            raise ExportError("The output directory cannot be inside the input directory")
    if (output / "manifest.json").exists() and not force:
        raise ExportError(f"{output / 'manifest.json'} already exists; use --force to replace it")
    output.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="edupulse-neetpulse-") as temporary:
        work = Path(temporary)
        if source.suffix.lower() == ".json":
            documents = [(source.name, read_json(source))]
            source_root = None
        else:
            source_root = unpack(source, work)
            documents = []
            for path in sorted(source_root.rglob("*")):
                if not path.is_file() or path.suffix.lower() != ".json":
                    continue
                documents.append((path.relative_to(source_root).as_posix(), read_json(path)))
            if copy_canonical_archive(source_root, output):
                # A canonical archive already contains its own routes and assets.
                manifest = read_json(output / "manifest.json")
                manifest["import"] = {
                    "source": source.name,
                    "importedAt": datetime.now(timezone.utc).isoformat(),
                }
                write_json(output / "manifest.json", manifest)
                return prepare_output(output)

        batches: dict[str, dict[str, Any]] = {}
        subjects: dict[str, dict[str, Any]] = {}
        test_catalogs: dict[str, list[dict[str, Any]]] = defaultdict(list)
        test_metadata: dict[str, dict[str, Any]] = {}
        chapter_catalogs: dict[str, list[dict[str, Any]]] = defaultdict(list)
        chapter_metadata: dict[str, dict[str, Any]] = {}
        test_documents: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
        chapter_documents: dict[str, list[dict[str, Any]]] = defaultdict(list)
        warnings: list[str] = []
        recognized = 0

        def add_test_catalog(rows: Any, batch_hint: str | None, batch_value: Any = None) -> None:
            nonlocal recognized
            if not isinstance(rows, list):
                return
            recognized += 1
            batch = object_id(batch_value) or batch_hint
            for row in rows:
                if not isinstance(row, dict):
                    continue
                batch_id = test_batch(row, {"batch": batch} if batch else {})
                if not batch_id:
                    warnings.append("Skipped a test without a batch catalog ID")
                    continue
                slug = test_slug(row, batch_id)
                if not slug:
                    warnings.append(f"Skipped a test with an invalid slug in batch {batch_id}")
                    continue
                normalized = dict(row)
                normalized.setdefault("batchId", batch_id)
                normalized["slug"] = slug
                test_catalogs[batch_id].append(normalized)
                if isinstance(batch_value, dict):
                    test_metadata[batch_id] = batch_value

        def add_chapter_catalog(rows: Any, subject_hint: str | None, subject_value: Any = None) -> None:
            nonlocal recognized
            if not isinstance(rows, list):
                return
            recognized += 1
            subject = object_id(subject_value) or subject_hint
            for row in rows:
                if not isinstance(row, dict):
                    continue
                subject_id = object_id(row.get("subjectId")) or subject
                if not subject_id:
                    warnings.append("Skipped a chapter without a subject catalog ID")
                    continue
                chapter_id = clean_id(row.get("id"), "chapter")
                normalized = dict(row)
                normalized.setdefault("subjectId", subject_id)
                chapter_catalogs[subject_id].append(normalized)
                chapter_metadata[subject_id] = subject_value if isinstance(subject_value, dict) else {"id": subject_id}

        def process(value: Any, relative: str = "") -> None:
            nonlocal recognized
            hints = path_hints(relative)
            if isinstance(value, list):
                if not value:
                    return
                first = value[0] if isinstance(value[0], dict) else {}
                if "testCount" in first:
                    for row in value:
                        if isinstance(row, dict) and object_id(row.get("id")):
                            batches[clean_id(row["id"], "batch")] = row
                            recognized += 1
                elif "chapterCount" in first:
                    for row in value:
                        if isinstance(row, dict) and object_id(row.get("id")):
                            subjects[clean_id(row["id"], "subject")] = row
                            recognized += 1
                elif "slug" in first or "batchId" in first:
                    add_test_catalog(value, hints.get("batch"))
                elif "blocks" in first:
                    for row in value:
                        if not isinstance(row, dict):
                            continue
                        chapter_id = object_id(row.get("chapterId")) or hints.get("chapter")
                        if not chapter_id:
                            warnings.append("Skipped materials without a chapter catalog ID")
                            continue
                        chapter_documents[chapter_id].append({"chapter": {"id": chapter_id}, "materials": [row]})
                        recognized += 1
                elif "order" in first or "durationMinutes" in first:
                    add_chapter_catalog(value, hints.get("subject"))
                return
            if not isinstance(value, dict):
                return

            if isinstance(value.get("batches"), list):
                for row in value["batches"]:
                    if isinstance(row, dict) and object_id(row.get("id")):
                        batches[clean_id(row["id"], "batch")] = row
                        recognized += 1
            if isinstance(value.get("subjects"), list):
                for row in value["subjects"]:
                    if isinstance(row, dict) and object_id(row.get("id")):
                        subjects[clean_id(row["id"], "subject")] = row
                        recognized += 1
            if isinstance(value.get("tests"), list):
                add_test_catalog(value["tests"], hints.get("batch"), value.get("batch"))
            if isinstance(value.get("test"), dict) and isinstance(value.get("questions"), list):
                test = value["test"]
                batch_id = test_batch(test, hints) or object_id(value.get("batch"))
                slug = test_slug(test, batch_id) or hints.get("test")
                if not batch_id or not slug:
                    warnings.append(f"Skipped test response {relative}: missing batch or test ID")
                    return
                clean_id(batch_id, "batch")
                clean_id(slug, "test")
                test_documents[(batch_id, slug)].append(value)
                recognized += 1
            if isinstance(value.get("chapters"), list):
                add_chapter_catalog(value["chapters"], hints.get("subject"), value.get("subject"))
            if isinstance(value.get("chapter"), dict) and isinstance(value.get("materials"), list):
                chapter = value["chapter"]
                chapter_id = object_id(chapter.get("id")) or hints.get("chapter")
                if not chapter_id:
                    warnings.append(f"Skipped chapter response {relative}: missing chapter ID")
                    return
                clean_id(chapter_id, "chapter")
                chapter_documents[chapter_id].append(value)
                recognized += 1
            if isinstance(value.get("materials"), list) and not isinstance(value.get("chapter"), dict):
                for row in value["materials"]:
                    if not isinstance(row, dict):
                        continue
                    chapter_id = object_id(row.get("chapterId")) or hints.get("chapter")
                    if not chapter_id:
                        continue
                    chapter_documents[chapter_id].append({"chapter": {"id": chapter_id}, "materials": [row]})
                    recognized += 1

        for relative, document in documents:
            process(document, relative)

        if source_root is not None:
            for path in sorted(source_root.rglob("*")):
                if not path.is_file() or path.suffix.lower() == ".json":
                    continue
                relative = path.relative_to(source_root)
                if MEDIA_RE.fullmatch(path.name):
                    target = output_path(output, f"media/{path.name}")
                else:
                    target = output_path(output, f"assets/{relative.as_posix()}")
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(path, target)

        if not recognized:
            raise ExportError(
                "No NEET Pulse API responses were recognized. Expected batches, subjects, tests, "
                "test questions, revision chapters, or chapter materials in the JSON files."
            )

        if batches:
            write_json(output / "batches.json", {"batches": list(batches.values())})
        if subjects:
            write_json(output / "subjects.json", {"subjects": list(subjects.values())})
        def expected_test_count(batch_id: str, slug: str) -> int:
            for row in test_catalogs.get(batch_id, []):
                if row.get("slug") != slug:
                    continue
                try:
                    return int(row.get("questionCount") or 0)
                except (TypeError, ValueError):
                    return 0
            return 0

        for batch_id, rows in test_catalogs.items():
            write_json(output_path(output, f"tests/{batch_id}.json"), {
                "batch": test_metadata.get(batch_id, {"id": batch_id}), "tests": rows,
            })
        for (batch_id, slug), rows in test_documents.items():
            merged = merge_test_documents(rows, expected_test_count(batch_id, slug))
            write_json(output_path(output, f"test/{batch_id}/{slug}.json"), merged)
        for subject_id, rows in chapter_catalogs.items():
            write_json(output_path(output, f"revision-chapters/{subject_id}.json"), {
                "subject": chapter_metadata.get(subject_id, {"id": subject_id}), "chapters": rows,
            })
        for chapter_id, rows in chapter_documents.items():
            write_json(output_path(output, f"revision-chapter/{chapter_id}.json"), merge_chapter_documents(rows))

        incomplete = []
        question_count = 0
        for (batch_id, slug), rows in test_documents.items():
            merged = merge_test_documents(rows, expected_test_count(batch_id, slug))
            question_count += len(merged.get("questions") or [])
            if merged.get("exportComplete") is False:
                incomplete.append(f"{batch_id}/{slug}")
        material_count = sum(
            len(merge_chapter_documents(rows).get("materials") or []) for rows in chapter_documents.values()
        )
        manifest = {
            "format": FORMAT,
            "source": source.name,
            "importedAt": datetime.now(timezone.utc).isoformat(),
            "routes": ROUTES,
            "counts": {
                "batches": len(batches),
                "tests": sum(len(rows) for rows in test_catalogs.values()),
                "questions": question_count,
                "subjects": len(subjects),
                "chapters": sum(len(rows) for rows in chapter_catalogs.values()),
                "materials": material_count,
            },
            "warnings": warnings + ([f"Incomplete test question counts: {', '.join(incomplete)}"] if incomplete else []),
        }
        write_json(output / "manifest.json", manifest)
        return prepare_output(output)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="User-supplied .zip, .json, or directory")
    parser.add_argument("--output", type=Path, default=Path("data/neetpulse"), help="Destination directory")
    parser.add_argument("--force", action="store_true", help="Replace an existing imported manifest")
    args = parser.parse_args()
    source = args.input.expanduser().resolve()
    output = args.output.expanduser().resolve()
    if not source.exists():
        parser.error(f"Input does not exist: {source}")
    try:
        manifest = import_snapshot(source, output, args.force)
    except ExportError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    counts = manifest.get("counts", {})
    print(json.dumps({"output": str(output), "counts": counts, "warnings": manifest.get("warnings", [])}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
