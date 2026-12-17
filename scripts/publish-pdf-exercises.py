#!/usr/bin/env python3
"""Publish the 19 reviewed-extraction datasets in EduPulse's practice-bank schema.

Keep the original verbatim-ish extraction and flat figure ZIPs as the source of
truth; this creates deterministic, browser-friendly bank files and direct PNGs.
Run after extract-exercise-pdfs.py and audit-exercise-figures.py.
"""
import json
import re
import zipfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
IMAGES = ROOT / 'images'
OUTPUT = IMAGES / 'pdf-figures'

# Map each attached PDF to a real chapter in the site's practice navigation.
# Multiple source PDFs in one chapter keep distinct source identifiers.
CHAPTERS = {
    'physics-basic-mathematics-and-vectors': ('Physics', 'Basic Mathematics and Vectors'),
    'chemistry-chemical-kinetics': ('Chemistry', 'Chemical Kinetics'),
    'chemistry-chemical-equilibrium': ('Chemistry', 'Chemical and Ionic Equilibrium'),
    'chemistry-atomic-structure': ('Chemistry', 'Structure of Atom'),
    'chemistry-coordination-compounds': ('Chemistry', 'Coordination Compounds'),
    'chemistry-d-and-f-block': ('Chemistry', 'd- and f-Block Elements'),
    'chemistry-p-block': ('Chemistry', 'p-Block Elements'),
    'chemistry-alcohols-phenols-and-ethers': ('Chemistry', 'Oxygen-Containing Compounds'),
    'chemistry-amines': ('Chemistry', 'Nitrogen-Containing Compounds'),
    'chemistry-chemical-bonding': ('Chemistry', 'Chemical Bonding'),
    'chemistry-classification-and-nomenclature': ('Chemistry', 'General Organic Chemistry'),
    'chemistry-haloalkanes-and-haloarenes': ('Chemistry', 'Haloalkanes and Haloarenes'),
    'chemistry-mole-concept': ('Chemistry', 'Some Basic Concepts of Chemistry'),
    'chemistry-reaction-mechanism': ('Chemistry', 'General Organic Chemistry'),
    'chemistry-solutions': ('Chemistry', 'Solutions'),
    'chemistry-ionic-equilibrium': ('Chemistry', 'Chemical and Ionic Equilibrium'),
    'chemistry-periodic-table': ('Chemistry', 'Classification of Elements and Periodicity'),
    'chemistry-purification-and-analysis': ('Chemistry', 'Purification and Characterisation'),
    'chemistry-redox-reactions': ('Chemistry', 'Electrochemistry and Redox Reactions'),
}


def slugify(text):
    return re.sub(r'(^-|-$)', '', re.sub(r'[^a-z0-9]+', '-', text.lower()))


def publish():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    manifest = defaultdict(list)
    totals = {'pdfs': set(), 'exercise_files': 0, 'questions': 0,
              'figures': 0, 'images_with_option_labels': 0, 'multiple_answer_keys': 0}
    generated = set()
    filenames = []
    for source_slug, (subject, chapter) in sorted(CHAPTERS.items()):
        site_slug = slugify(subject + ' ' + chapter)
        source_id = 'allen-pdf-' + source_slug.split('-', 1)[1]
        for exercise in (1, 2, 3):
            original_name = f'{source_slug}-ex{exercise}.json'
            doc = json.loads((DATA / original_name).read_text())
            meta = doc['document_metadata']
            assert meta['subject'] == subject
            totals['pdfs'].add(meta['source_file'])
            zip_name = meta['figure_archive']
            archive = zipfile.ZipFile(IMAGES / zip_name) if zip_name else None
            try:
                refs = set()
                published = []
                for q in doc['questions']:
                    n = q['question_number']
                    figures = q['figures'] or []
                    mapped = q.get('option_figures') or {}
                    mapped_names = {name for names in mapped.values() for name in names}
                    assert mapped_names <= set(figures)
                    assert set(q['options']) == set('ABCD')
                    keys = q['correct_answer'].replace(' ', '').split(',')
                    assert keys and all(key in 'ABCD' for key in keys)
                    file_ref = lambda name: f'pdf-figures/{source_slug}-ex{exercise}-{name}'
                    stem = [file_ref(name) for name in figures if name not in mapped_names]
                    opt_images = [[file_ref(name) for name in mapped.get(label, [])]
                                  for label in 'ABCD']
                    for name in figures:
                        refs.add(name)
                        target = OUTPUT / file_ref(name).split('/', 1)[1]
                        raw = archive.read(name)
                        if not target.exists() or target.read_bytes() != raw:
                            target.write_bytes(raw)
                        generated.add(target.name)
                    totals['images_with_option_labels'] += len(mapped_names)
                    totals['multiple_answer_keys'] += len(keys) > 1
                    published.append({
                        'id': f'{source_slug}-ex{exercise}-q{n}',
                        'qKey': f'{source_slug}-ex{exercise}-q{n}',
                        'no': n, 'q': q['question_text'],
                        'o': [q['options'][label] for label in 'ABCD'],
                        'a': 'ABCD'.index(keys[0]) + 1,
                        'acceptedCorrect': ['ABCD'.index(key) for key in keys],
                        'c': chapter, 'source': source_id, 'section': f'ex{exercise}',
                        'sourcePdf': meta['source_file'], 'sourcePage': q['page'],
                        'lockOrder': True,
                        'img': stem, 'optionImages': opt_images,
                        **({'figureLabels': q['figure_labels']} if q.get('figure_labels') else {}),
                        'note': f'{meta["exercise"]} · Q{n} · p.{q["page"]}',
                        'pdfReviewComplete': False,
                    })
                assert len(published) == meta['total_questions_extracted']
                assert refs == set(archive.namelist() if archive else [])
            finally:
                if archive: archive.close()
            name = f'{site_slug}-{source_id}-ex{exercise}.json'
            assert name not in filenames
            filenames.append(name)
            entry = {
                'sourceId': source_id,
                'sourceLabel': 'ALLEN PDF · ' + meta['chapter'],
                'exercise': f'ex{exercise}',
                'exerciseLabel': meta['exercise'],
                'chapter': chapter, 'subject': subject,
                'sourcePdf': meta['source_file'],
                'questions': published,
            }
            (DATA / name).write_text(json.dumps(entry, ensure_ascii=False, separators=(',', ':')) + '\n')
            manifest[site_slug].append({'file': name, 'source': source_id,
                                        'ex': f'ex{exercise}', 'count': len(published),
                                        'pdf': meta['source_file'], 'figures': len(refs)})
            totals['exercise_files'] += 1
            totals['questions'] += len(published)
            totals['figures'] += len(refs)
    assert totals['questions'] == 2642 and totals['figures'] == 686
    # The source-reviewed chapters have independent ledgers and publishers.
    # Preserve only their *referenced* diagrams in a legacy rebuild, without
    # silently removing a reviewed chapter's bank or image asset.
    reviewed_refs = set()
    for chapter, expected in (('hydrocarbons', 236), ('biomolecules', 10)):
        banks = [DATA/f'chemistry-{chapter}-allen-pdf-{chapter}-ex{ex}.json'
                 for ex in (1, 2, 3)]
        if any(path.exists() for path in banks):
            assert all(path.exists() for path in banks), f'incomplete {chapter} publication'
            refs = {
                ref.rsplit('/', 1)[-1]
                for bank in banks
                for question in json.loads(bank.read_text())['questions']
                for ref in question['img'] + [image for group in question['optionImages'] for image in group]
            }
            assert len(refs) == expected and all(name.startswith(f'chemistry-{chapter}-ex') for name in refs)
            assert all((OUTPUT/name).is_file() for name in refs)
            reviewed_refs.update(refs)
    # Do not allow a stale image or bank to masquerade as part of the publication.
    for path in OUTPUT.glob('*.png'):
        if path.name not in generated and path.name not in reviewed_refs: path.unlink()
    report = {'sources': len(totals['pdfs']), 'exercise_files': totals['exercise_files'],
              'questions': totals['questions'], 'figures': totals['figures'],
              'direct_pngs': len(generated),
              'figures_assigned_to_answer_choices': totals['images_with_option_labels'],
              'questions_with_multiple_correct_answers': totals['multiple_answer_keys'],
              'chapters': {key: values for key, values in sorted(manifest.items())},
              'math_and_all_crops_manually_proofread': False,
              'note': 'The browser counts and links can be audited exhaustively. PDF-to-text mathematical and crop-by-crop visual sign-off remains incomplete.'}
    (DATA / 'pdf-site-manifest.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(f"Published {totals['questions']} questions, {totals['figures']} images, "
          f"{totals['exercise_files']} banks across {len(manifest)} site chapters")


if __name__ == '__main__':
    publish()
