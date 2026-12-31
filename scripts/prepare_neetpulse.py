#!/usr/bin/env python3
"""Prepare the static NEET Pulse snapshot metadata without network access.

The source API responses are deliberately left unchanged.  This module only
adds a UI catalog view, count audit fields, and an explicit local placeholder
for images which could not be recovered.  It is safe to run more than once.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

FORMAT = "edupulse-neetpulse-local-v1"
PLACEHOLDER = Path("assets/content/unavailable.svg")
PLACEHOLDER_SVG = """<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"640\" height=\"360\" viewBox=\"0 0 640 360\" role=\"img\" aria-labelledby=\"title desc\">
<title id=\"title\">Diagram unavailable</title>
<desc id=\"desc\">This image was not available in the offline NEET Pulse snapshot.</desc>
<rect width=\"640\" height=\"360\" rx=\"24\" fill=\"#f1f5f9\"/>
<rect x=\"1\" y=\"1\" width=\"638\" height=\"358\" rx=\"23\" fill=\"none\" stroke=\"#cbd5e1\" stroke-width=\"2\" stroke-dasharray=\"10 8\"/>
<text x=\"320\" y=\"165\" text-anchor=\"middle\" font-family=\"Arial, sans-serif\" font-size=\"25\" font-weight=\"700\" fill=\"#475569\">Diagram unavailable</text>
<text x=\"320\" y=\"202\" text-anchor=\"middle\" font-family=\"Arial, sans-serif\" font-size=\"16\" fill=\"#64748b\">Not present in this offline snapshot</text>
</svg>
"""


def read_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8-sig") as handle:
        return json.load(handle)


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    temporary.replace(path)


def write_compact_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False)
        handle.write("\n")
    temporary.replace(path)


def integer(value: Any) -> int:
    try:
        return int(value or 0)
    except (TypeError, ValueError):
        return 0


def test_slug(row: dict[str, Any], batch: str) -> str | None:
    slug = row.get("slug") or row.get("id")
    if not isinstance(slug, str):
        return None
    if slug.startswith(batch + "--"):
        slug = slug[len(batch) + 2 :]
    return slug or None


def question_count(path: Path) -> int:
    try:
        document = read_json(path)
        questions = document.get("questions") if isinstance(document, dict) else None
        return len(questions) if isinstance(questions, list) else 0
    except (OSError, json.JSONDecodeError):
        return 0


def prepare_snapshot(root: Path) -> dict[str, Any]:
    root = root.resolve()
    manifest_path = root / "manifest.json"
    manifest = read_json(manifest_path)
    if not isinstance(manifest, dict) or manifest.get("format") != FORMAT:
        raise ValueError(f"Unsupported snapshot manifest: {manifest_path}")

    placeholder = root / PLACEHOLDER
    placeholder.parent.mkdir(parents=True, exist_ok=True)
    if not placeholder.exists():
        placeholder.write_text(PLACEHOLDER_SVG, encoding="utf-8")

    duplicate_groups: list[dict[str, Any]] = []
    total_rows = 0
    total_unique = 0
    total_questions = 0
    legacy_saved_entries = 0
    source_catalog_count = 0
    answer_formats: Counter[str] = Counter()

    # Keep the original rows in sourceRows, but expose one UI row per slug.
    # The first source row is the one used by the original crawler and matches
    # the saved document in this snapshot; all other counts remain auditable.
    for catalog_path in sorted((root / "tests").glob("*.json")):
        catalog = read_json(catalog_path)
        rows = catalog.get("tests") if isinstance(catalog, dict) else None
        if not isinstance(rows, list):
            continue
        batch = catalog_path.stem
        original_rows = catalog.get("sourceRows") if isinstance(catalog.get("sourceRows"), list) else rows
        grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for row in original_rows:
            if isinstance(row, dict):
                slug = test_slug(row, batch)
                if slug:
                    grouped[slug].append(row)
        unique_rows: list[dict[str, Any]] = []
        for row in original_rows:
            if not isinstance(row, dict):
                continue
            slug = test_slug(row, batch)
            if not slug or grouped[slug][0] is not row:
                continue
            group = grouped[slug]
            saved = question_count(root / "test" / batch / f"{slug}.json")
            normalized = dict(row)
            normalized["slug"] = slug
            normalized["questionCount"] = saved
            normalized["sourceQuestionCounts"] = [integer(item.get("questionCount")) for item in group]
            normalized["duplicateSourceRows"] = max(0, len(group) - 1)
            unique_rows.append(normalized)
            total_unique += 1
            total_questions += saved
            legacy_saved_entries += saved * len(group)
            source_catalog_count += sum(integer(item.get("questionCount")) for item in group)
            if len(group) > 1:
                duplicate_groups.append({
                    "batch": batch, "slug": slug, "sourceRows": len(group),
                    "sourceQuestionCounts": [integer(item.get("questionCount")) for item in group],
                    "savedQuestions": saved,
                })
        catalog["sourceRows"] = original_rows
        catalog["sourceTestCount"] = len(original_rows)
        catalog["tests"] = unique_rows
        total_rows += len(original_rows)
        write_json(catalog_path, catalog)

    # Count answer shapes without changing the source questions.  The loader
    # accepts indexed answers and single-correct boolean arrays; the others are
    # reported and skipped explicitly rather than being guessed.
    for path in sorted((root / "test").rglob("*.json")):
        try:
            document = read_json(path)
        except (OSError, json.JSONDecodeError):
            continue
        questions = document.get("questions") if isinstance(document, dict) else None
        if not isinstance(questions, list):
            continue
        for question in questions:
            if not isinstance(question, dict):
                answer_formats["invalid"] += 1
                continue
            content = question.get("content") if isinstance(question.get("content"), dict) else question
            answer = content.get("answer", question.get("answer"))
            if isinstance(answer, str):
                text = answer.strip()
                if text == "[]":
                    answer_formats["empty"] += 1
                elif text.startswith("[["):
                    try:
                        value = json.loads(text)
                        if isinstance(value, list) and len(value) == 1 and isinstance(value[0], list):
                            flags = value[0]
                            true_count = sum(str(item).lower() == "true" for item in flags)
                            answer_formats["boolean_single" if true_count == 1 else "boolean_multi"] += 1
                        else:
                            answer_formats["other_array"] += 1
                    except (ValueError, TypeError):
                        answer_formats["invalid_array"] += 1
                elif text.startswith("["):
                    answer_formats["indexed"] += 1
                else:
                    answer_formats["other"] += 1
            elif answer is None:
                answer_formats["missing"] += 1
            else:
                answer_formats[type(answer).__name__] += 1

    subjects = read_json(root / "subjects.json").get("subjects", []) if (root / "subjects.json").exists() else []
    chapter_rows = 0
    material_count = 0
    for catalog_path in sorted((root / "revision-chapters").glob("*.json")):
        catalog = read_json(catalog_path)
        rows = catalog.get("chapters") if isinstance(catalog, dict) else None
        if isinstance(rows, list):
            chapter_rows += len(rows)
    for path in sorted((root / "revision-chapter").glob("*.json")):
        try:
            detail = read_json(path)
            materials = detail.get("materials") if isinstance(detail, dict) else None
            if isinstance(materials, list):
                material_count += len(materials)
        except (OSError, json.JSONDecodeError):
            pass

    batches = read_json(root / "batches.json").get("batches", []) if (root / "batches.json").exists() else []
    counts = {
        "batches": len(batches) if isinstance(batches, list) else 0,
        "tests": total_unique,
        "testCatalogRows": total_rows,
        "questions": total_questions,
        "catalogSavedQuestionEntries": legacy_saved_entries,
        "sourceCatalogQuestionCount": source_catalog_count,
        "subjects": len(subjects) if isinstance(subjects, list) else 0,
        "chapters": chapter_rows,
        "materials": material_count,
    }
    manifest["counts"] = counts
    manifest["catalogAudit"] = {
        "duplicateGroups": duplicate_groups,
        "note": "sourceRows retains duplicate API catalog rows; tests contains one row per addressable slug. catalogSavedQuestionEntries counts the saved document once per source row, while questions counts each saved document once.",
    }
    manifest["answerFormats"] = dict(sorted(answer_formats.items()))
    manifest["offlineAssets"] = {
        "placeholder": "/data/neetpulse/" + PLACEHOLDER.as_posix(),
        "contentReport": "content-assets.json",
    }
    # Preserve archive metadata if the recovery step has already run.
    report_path = root / "content-assets.json"
    if report_path.exists():
        try:
            report = read_json(report_path)
            if isinstance(report, dict) and isinstance(report.get("archives"), list):
                archive_paths = [item.get("path") for item in report["archives"] if isinstance(item, dict) and item.get("path")]
                test_parts: dict[str, list[str]] = {}
                for item in report["archives"]:
                    if not isinstance(item, dict) or not item.get("path") or not item.get("batch"):
                        continue
                    test_parts.setdefault(str(item["batch"]), []).append(str(item["path"]))
                manifest["contentArchives"] = {
                    "tests": "assets/content-tests/{batch}.zip",
                    "notes": "assets/content-notes.zip",
                    "files": archive_paths,
                    "testParts": test_parts,
                }
                manifest.setdefault("routes", {})["/api/content-tests"] = "assets/content-tests/{batch}.zip"
                manifest["routes"]["/api/content-notes"] = "assets/content-notes.zip"
        except (OSError, json.JSONDecodeError):
            pass
    manifest.setdefault("warnings", [])
    write_json(manifest_path, manifest)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("data/neetpulse"))
    args = parser.parse_args()
    try:
        manifest = prepare_snapshot(args.root)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))
    print(json.dumps({"counts": manifest.get("counts", {}), "answerFormats": manifest.get("answerFormats", {})}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
