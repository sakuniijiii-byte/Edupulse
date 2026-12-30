#!/usr/bin/env python3
"""Validate a saved NEET Pulse snapshot without making network requests."""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.parse
from pathlib import Path
from typing import Any

FORMAT = "edupulse-neetpulse-local-v1"
MEDIA_RE = re.compile(r"^[a-f0-9-]{36}\.(?:webp|png|jpe?g|gif)$", re.I)
IMAGE_KEYS = {"imageurl", "image", "src", "thumbnail", "poster"}
IMG_SRC_RE = re.compile(r"<img\b[^>]*\bsrc\s*=\s*[\"']([^\"']+)", re.I)


def read_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8-sig") as handle:
        return json.load(handle)


def integer(value: Any) -> int:
    try:
        return int(value or 0)
    except (TypeError, ValueError):
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("data/neetpulse"))
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    errors: list[str] = []
    warnings: list[str] = []
    missing_local: list[str] = []
    missing_media: list[str] = []
    external_images: list[str] = []
    incomplete: list[str] = []
    mismatches: list[str] = []
    duplicate_slugs: list[str] = []
    duplicate_questions: list[str] = []
    block_mismatches: list[str] = []

    def fail(message: str) -> None:
        errors.append(message)

    try:
        manifest = read_json(root / "manifest.json")
    except (OSError, json.JSONDecodeError) as error:
        print(f"error: cannot read {root / 'manifest.json'}: {error}", file=sys.stderr)
        return 1
    if not isinstance(manifest, dict) or manifest.get("format") != FORMAT:
        fail("manifest has an unsupported format")
    routes = manifest.get("routes") if isinstance(manifest, dict) else None
    if not isinstance(routes, dict):
        fail("manifest has no routes map")

    batches_value = read_json(root / "batches.json")
    subjects_value = read_json(root / "subjects.json")
    batches = batches_value.get("batches") if isinstance(batches_value, dict) else None
    subjects = subjects_value.get("subjects") if isinstance(subjects_value, dict) else None
    if not isinstance(batches, list):
        fail("batches.json is invalid")
        batches = []
    if not isinstance(subjects, list):
        fail("subjects.json is invalid")
        subjects = []

    test_entries = 0
    unique_tests: set[tuple[str, str]] = set()
    question_count = 0
    for batch in batches:
        if not isinstance(batch, dict) or not isinstance(batch.get("id"), str):
            fail("invalid batch catalog row")
            continue
        batch_id = batch["id"]
        catalog_path = root / "tests" / f"{batch_id}.json"
        try:
            catalog = read_json(catalog_path)
        except (OSError, json.JSONDecodeError) as error:
            fail(f"missing/invalid test catalog {batch_id}: {error}")
            continue
        rows = catalog.get("tests") if isinstance(catalog, dict) else None
        if not isinstance(rows, list):
            fail(f"invalid test catalog {batch_id}")
            continue
        source_rows = catalog.get("sourceRows") if isinstance(catalog.get("sourceRows"), list) else rows
        source_test_count = integer(catalog.get("sourceTestCount") or len(source_rows))
        if integer(batch.get("testCount")) != source_test_count:
            mismatches.append(f"{batch_id}: batch testCount={integer(batch.get('testCount'))}, source catalog rows={source_test_count}")
        seen_slugs: set[str] = set()
        for row in rows:
            if not isinstance(row, dict):
                continue
            slug = row.get("slug")
            row_batch = row.get("batchId") or batch_id
            if not isinstance(slug, str) or not isinstance(row_batch, str):
                fail(f"invalid test row in {batch_id}")
                continue
            test_entries += 1
            key = (row_batch, slug)
            if key in unique_tests:
                duplicate_slugs.append(f"{row_batch}/{slug}")
            unique_tests.add(key)
            if slug in seen_slugs:
                # The source has a known duplicate Major Test 2 catalog entry;
                # retain it, but make the duplication visible in the report.
                duplicate_slugs.append(f"{row_batch}/{slug}")
            seen_slugs.add(slug)
            document_path = root / "test" / row_batch / f"{slug}.json"
            try:
                document = read_json(document_path)
            except (OSError, json.JSONDecodeError) as error:
                fail(f"missing/invalid test document {row_batch}/{slug}: {error}")
                continue
            questions = document.get("questions") if isinstance(document, dict) else None
            if not isinstance(questions, list):
                fail(f"invalid questions in {row_batch}/{slug}")
                continue
            question_count += len(questions)
            if document.get("exportComplete") is not True:
                incomplete.append(f"{row_batch}/{slug}")
            expected = integer(row.get("questionCount"))
            test_meta = document.get("test") if isinstance(document.get("test"), dict) else {}
            expected = expected or integer(test_meta.get("totalQuestions"))
            if expected and len(questions) != expected:
                mismatches.append(f"{row_batch}/{slug}: expected {expected} questions, saved {len(questions)}")
            identities = [q.get("id") or q.get("unique_identifier") for q in questions if isinstance(q, dict)]
            if len(identities) != len(set(identities)):
                duplicate_questions.append(f"{row_batch}/{slug}")

    chapter_entries = 0
    material_count = 0
    learning_blocks = 0
    for subject in subjects:
        if not isinstance(subject, dict) or not isinstance(subject.get("id"), str):
            fail("invalid revision subject catalog row")
            continue
        subject_id = subject["id"]
        catalog_path = root / "revision-chapters" / f"{subject_id}.json"
        try:
            catalog = read_json(catalog_path)
        except (OSError, json.JSONDecodeError) as error:
            fail(f"missing/invalid chapter catalog {subject_id}: {error}")
            continue
        rows = catalog.get("chapters") if isinstance(catalog, dict) else None
        if not isinstance(rows, list):
            fail(f"invalid chapter catalog {subject_id}")
            continue
        if integer(subject.get("chapterCount")) != len(rows):
            mismatches.append(f"{subject_id}: subject chapterCount={integer(subject.get('chapterCount'))}, catalog rows={len(rows)}")
        for chapter in rows:
            if not isinstance(chapter, dict) or not isinstance(chapter.get("id"), str):
                fail(f"invalid chapter row in {subject_id}")
                continue
            chapter_id = chapter["id"]
            chapter_entries += 1
            detail_path = root / "revision-chapter" / f"{chapter_id}.json"
            try:
                detail = read_json(detail_path)
            except (OSError, json.JSONDecodeError) as error:
                fail(f"missing/invalid chapter document {chapter_id}: {error}")
                continue
            materials = detail.get("materials") if isinstance(detail, dict) else None
            if not isinstance(materials, list):
                fail(f"invalid materials in {chapter_id}")
                continue
            material_count += len(materials)
            expected_materials = integer(chapter.get("materialCount"))
            if expected_materials and len(materials) != expected_materials:
                mismatches.append(f"{chapter_id}: expected {expected_materials} root materials, saved {len(materials)}")
            chapter_blocks = 0
            for material in materials:
                if not isinstance(material, dict):
                    continue
                blocks = material.get("blocks")
                if not isinstance(blocks, list):
                    fail(f"invalid blocks in material {material.get('id', '?')}")
                    continue
                chapter_blocks += len(blocks)
                learning_blocks += len(blocks)
            detail_meta = detail.get("manifest") if isinstance(detail.get("manifest"), dict) else {}
            resolved = integer(detail_meta.get("resolved_material_count"))
            if resolved and resolved != chapter_blocks:
                block_mismatches.append(f"{chapter_id}: manifest resolved={resolved}, saved blocks={chapter_blocks}")

    # Check every repository-local reference, including rewritten HTML image
    # sources. External image references are reported separately for review.
    def visit(value: Any, path: Path, key: str = "") -> None:
        if isinstance(value, dict):
            for child_key, child in value.items():
                visit(child, path, child_key.lower())
            return
        if isinstance(value, list):
            for child in value:
                visit(child, path, key)
            return
        if not isinstance(value, str):
            return
        if key == "mediafile" and MEDIA_RE.fullmatch(value):
            if not (root / "media" / value).is_file():
                missing_media.append(f"{path.relative_to(root)}: {value}")
        if value.startswith("/data/neetpulse/"):
            relative = urllib.parse.unquote(value[len("/data/neetpulse/"):])
            if ".." in Path(relative).parts or not (root / relative).is_file():
                missing_local.append(f"{path.relative_to(root)}: {value}")
        if key in IMAGE_KEYS and value.startswith(("https://", "http://")):
            external_images.append(f"{path.relative_to(root)}: {value}")
        for source in IMG_SRC_RE.findall(value):
            if source.startswith("/data/neetpulse/"):
                relative = urllib.parse.unquote(source[len("/data/neetpulse/"):])
                if ".." not in Path(relative).parts and not (root / relative).is_file():
                    missing_local.append(f"{path.relative_to(root)}: {source}")
            elif source.startswith(("https://", "http://")):
                external_images.append(f"{path.relative_to(root)}: {source}")

    for path in sorted(root.rglob("*.json")):
        if path.name in {"manifest.json", "crawl-report.json", "validation.json"}:
            continue
        try:
            value = read_json(path)
        except (OSError, json.JSONDecodeError) as error:
            fail(f"invalid JSON {path.relative_to(root)}: {error}")
            continue
        visit(value, path)

    if incomplete:
        fail(f"incomplete tests: {', '.join(incomplete)}")
    if mismatches:
        fail(f"catalog/result count mismatches: {len(mismatches)}")
    if missing_local:
        fail(f"missing local assets: {len(missing_local)}")
    if missing_media:
        fail(f"missing revision media: {len(missing_media)}")
    warnings.extend(f"duplicate catalog slug: {item}" for item in sorted(set(duplicate_slugs)))
    warnings.extend(f"duplicate question IDs: {item}" for item in sorted(set(duplicate_questions)))
    warnings.extend(f"block count differs from source manifest: {item}" for item in block_mismatches)
    warnings.extend(f"external image remains: {item}" for item in external_images)

    actual_counts = {
        "batches": len(batches), "tests": test_entries, "uniqueTests": len(unique_tests),
        "questions": question_count, "subjects": len(subjects), "chapters": chapter_entries,
        "materials": material_count, "learningBlocks": learning_blocks,
    }
    manifest_counts = manifest.get("counts") if isinstance(manifest, dict) else {}
    if isinstance(manifest_counts, dict):
        for key in ("batches", "tests", "questions", "subjects", "chapters", "materials"):
            if key in manifest_counts and integer(manifest_counts[key]) != actual_counts[key]:
                mismatches.append(f"manifest {key}={integer(manifest_counts[key])}, actual={actual_counts[key]}")
    if mismatches:
        # Include manifest mismatches found after the initial error summary.
        errors = [error for error in errors if not error.startswith("catalog/result count mismatches:")]
        fail(f"catalog/result count mismatches: {len(mismatches)}")

    report = {
        "root": str(root), "counts": actual_counts,
        "errors": errors, "warnings": warnings,
        "incompleteTests": incomplete, "countMismatches": mismatches,
        "missingLocalAssets": missing_local, "missingMedia": missing_media,
        "externalImages": external_images, "blockCountMismatches": block_mismatches,
    }
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"counts": actual_counts, "errors": len(errors), "warnings": len(warnings),
                      "incompleteTests": len(incomplete), "missingMedia": len(missing_media),
                      "externalImages": len(external_images)}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
