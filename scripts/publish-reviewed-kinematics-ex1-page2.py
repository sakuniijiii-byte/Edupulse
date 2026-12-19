#!/usr/bin/env python3
"""One-shot publisher of source-reviewed, split-chapter Kinematics I Q1–11.

Run only after an unpublished two-viewport Practice browser audit. The source
and target gates fail if this publisher has already run; never rerun it.
"""
import importlib.util
import json
import shutil
from pathlib import Path

R = Path(__file__).resolve().parents[1]
D = R / 'data'
OUT = R / '.cache/new-physics-review/kinematics-ex1-page2-preview'
spec = importlib.util.spec_from_file_location('kinematics_gate', R / 'scripts/test-kinematics-ex1-page2-published.py')
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


def main():
    # All checks and target collision checks MUST finish before the first copy.
    gate.verify(staged=True)
    a = json.loads((OUT / 'source-audit.json').read_text())
    bank_files = list(gate.FILES.values())
    figure_files = [gate.FIGURES[n][0] for n in sorted(gate.FIGURES)]
    targets = ([D / name for name in bank_files] +
               [R / 'images' / ref for ref in figure_files] +
               [D / 'pdf-kinematics-ex1-page2-source-review.json',
                D / 'pdf-kinematics-ex1-page2-chapter-manifest.json'])
    assert all(not p.exists() for p in targets), 'Already published; do not run the one-shot publisher again'
    assert (OUT / 'data/practice-bank-index.json').exists()
    for name in bank_files:
        shutil.copyfile(OUT / 'data' / name, D / name)
    for ref in figure_files:
        target = R / 'images' / ref
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(OUT / 'images' / ref, target)
    a.update(status='LOCALLY PUBLISHED KINEMATICS I Q1–11; REST HELD; PRODUCTION NOT VERIFIED',
             local_published=True, local_browser_viewports=[1280, 390], browser_rendered_per_viewport=11)
    review = 'pdf-kinematics-ex1-page2-source-review.json'
    (D / review).write_text(json.dumps(a, ensure_ascii=False, indent=2) + '\n')
    manifest = {
        'source_pdf': gate.PDF,
        'source_sha256': gate.PDF_SHA,
        'chapter_counts': {'Physics|Motion in a Plane': 96, 'Physics|Motion in a Straight Line': 4},
        'bank_files': bank_files,
        'new_questions': 11, 'new_ordered_choices': 44, 'printed_key_cells': 11,
        'held_source_questions': a['held_source_questions'],
        'figure_files': {gate.FIGURES[n][0]: gate.FIGURES[n][2] for n in sorted(gate.FIGURES)},
        'figure_assignments': 2,
        'local_preview_passed': True,
        'source_review_file': 'data/' + review,
        'production_verified': False,
        'scope': 'Kinematics Exercise I printed p.2 Q1–11 only, split by actual motion topic; Q12–207, Exercises II/III held.'
    }
    (D / 'pdf-kinematics-ex1-page2-chapter-manifest.json').write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    print('Locally published Kinematics I Q1–11: seven planar, four straight-line, two source figures; remaining rows held')


if __name__ == '__main__':
    main()
