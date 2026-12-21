#!/usr/bin/env python3
"""Exhaustively compare app banks/direct PNGs to the PDF-extraction JSONs/ZIPs.

Pass --base-url http://... to additionally GET every published bank and image
from a running site and compare its exact bytes. The structural checks cannot
replace human comparison of PDF print pages to mathematical transcriptions.
"""
import argparse
import hashlib
import json
import re
import urllib.error
import urllib.request
from urllib.parse import urlparse
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA, IMAGES = ROOT / 'data', ROOT / 'images'


def verify_served_asset(base_url, path):
    """Fail with an actionable GitHub annotation even if Actions logs are unavailable."""
    web_path = '/' + path.relative_to(ROOT).as_posix()
    try:
        with urllib.request.urlopen(base_url.rstrip('/') + web_path, timeout=20) as response:
            status, actual = response.status, response.read()
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as exc:
        print(f'::error title=PDF asset request failed::{web_path}: {type(exc).__name__}: {exc}', flush=True)
        raise
    expected = path.read_bytes()
    if status != 200 or actual != expected:
        digest = lambda data: hashlib.sha256(data).hexdigest()[:16]
        message = (f'{web_path}: HTTP {status}; expected {len(expected)} bytes '
                   f'SHA256 {digest(expected)}, got {len(actual)} bytes SHA256 {digest(actual)}')
        print(f'::error title=PDF served asset mismatch::{message}', flush=True)
        raise AssertionError(message)


def audit(base_url=None):
    manifest_path = DATA / 'pdf-site-manifest.json'
    manifest = json.loads(manifest_path.read_text())
    totals = Counter()
    if base_url:
        url = base_url.rstrip('/') + '/data/pdf-site-manifest.json'
        try:
            with urllib.request.urlopen(url, timeout=20) as response:
                assert response.status == 200 and response.read() == manifest_path.read_bytes(), (
                    'Published PDF manifest is unavailable or differs from this commit', url)
        except urllib.error.HTTPError as exc:
            print(f'::error title=PDF manifest HTTP {exc.code}::The live site does not serve /data/pdf-site-manifest.json', flush=True)
            raise
        except (AssertionError, urllib.error.URLError) as exc:
            print(f'::error title=PDF manifest verification failed::{type(exc).__name__}: {exc}', flush=True)
            raise
        totals['served_assets_checked'] += 1
    per_chapter = {}
    seen_banks = set()
    seen_images = set()
    duplicate_choices = []
    for chapter_slug, entries in sorted(manifest['chapters'].items()):
        assert re.fullmatch(r'(physics|chemistry)-[a-z0-9-]+', chapter_slug)
        chapter = Counter()
        for entry in entries:
            filename = entry['file']
            assert filename not in seen_banks and filename.startswith(chapter_slug + '-')
            seen_banks.add(filename)
            bank_path = DATA / filename
            bank = json.loads(bank_path.read_text())
            source_slug, exercise = re.fullmatch(r'((?:physics|chemistry)-[a-z0-9-]+)-ex([123])', bank['questions'][0]['id'].split('-q')[0]).groups()
            source_path = DATA / f'{source_slug}-ex{exercise}.json'
            original = json.loads(source_path.read_text())
            assert entry['pdf'] == original['document_metadata']['source_file'] == bank['sourcePdf']
            assert bank['chapter'] == bank['questions'][0]['c']
            assert bank['sourceId'] == entry['source']
            assert bank['exercise'] == entry['ex'] == f'ex{exercise}'
            assert len(bank['questions']) == len(original['questions']) == entry['count']
            archive_name = original['document_metadata']['figure_archive']
            archive = zipfile.ZipFile(IMAGES / archive_name) if archive_name else None
            refs = set()
            try:
                for source, question in zip(original['questions'], bank['questions']):
                    n = source['question_number']
                    assert question['id'] == question['qKey'] == f'{source_slug}-ex{exercise}-q{n}'
                    assert question['no'] == n and question['section'] == f'ex{exercise}'
                    assert question['q'] == source['question_text']
                    assert question['o'] == [source['options'][letter] for letter in 'ABCD']
                    key = ['ABCD'.index(letter) for letter in source['correct_answer'].replace(' ', '').split(',')]
                    assert question['a'] == key[0] + 1 and question['acceptedCorrect'] == key
                    assert question['sourcePage'] == source['page']
                    assert question['sourcePdf'] == bank['sourcePdf']
                    assert question['lockOrder'] is True
                    assert question['pdfReviewComplete'] is False
                    mapping = source.get('option_figures') or {}
                    attached = {name for names in mapping.values() for name in names}
                    image_name = lambda name: f'pdf-figures/{source_slug}-ex{exercise}-{name}'
                    assert question['img'] == [image_name(name) for name in source['figures'] or [] if name not in attached]
                    assert question['optionImages'] == [[image_name(name) for name in mapping.get(letter, [])] for letter in 'ABCD']
                    assert question.get('figureLabels', []) == (source.get('figure_labels') or [])
                    assert len(question.get('figureLabels', [])) <= len(question['img'])
                    for idx, option in enumerate(question['o']):
                        assert option.strip() or question['optionImages'][idx]
                    signatures = [(option.strip().casefold(), tuple(question['optionImages'][idx]))
                                  for idx, option in enumerate(question['o'])]
                    if len(set(signatures)) != 4:
                        duplicate_choices.append({'bank': filename, 'question': n,
                                                  'pdf_page': question['sourcePage']})
                    for image in question['img'] + [image for group in question['optionImages'] for image in group]:
                        assert image.startswith('pdf-figures/') and image not in seen_images
                        seen_images.add(image)
                        original_name = image.rsplit('-Q', 1)[-1]
                        original_name = 'Q' + original_name
                        assert original_name in (source['figures'] or [])
                        raw = archive.read(original_name)
                        assert (IMAGES / image).read_bytes() == raw
                        refs.add(original_name)
                        chapter['figures'] += 1
                    chapter['questions'] += 1
                    if len(key)>1:chapter['multiple_correct_keys'] += 1
                assert refs == set(archive.namelist() if archive else [])
                assert len(refs) == entry['figures']
            finally:
                if archive: archive.close()
            chapter['exercise_files'] += 1
            if base_url:
                for path in [bank_path] + [IMAGES / image for image in seen_images if image.startswith(f'pdf-figures/{source_slug}-ex{exercise}-')]:
                    verify_served_asset(base_url, path)
                    totals['served_assets_checked'] += 1
        per_chapter[chapter_slug] = dict(chapter)
        totals.update(chapter)
    actual_banks = ({p.name for p in DATA.glob('*-allen-pdf-*-ex[123].json')}
                    | {p.name for ex in (1, 2, 3) for p in DATA.glob(f'*-allen-pdf-*-ex{ex}z[0-9][0-9].json')}
                    | {p.name for p in DATA.glob('*-allen-pdf-*-ex2[ab][0-9][0-9].json')}
                    | {p.name for p in DATA.glob('*-allen-pdf-*-ex3[ab][0-9][0-9].json')}
                    | {p.name for p in DATA.glob('physics-electromagnetic-waves-allen-digital-emw-ex[123].json')})
    actual_images = {'pdf-figures/' + p.name for p in (IMAGES / 'pdf-figures').glob('*.png')}
    # Reviewed chapters have separate source ledgers and served-byte tests;
    # this legacy 19-source audit must account for, but not recertify, them.
    reviewed_banks, reviewed_images = set(), set()
    for chapter, bank_count, expected in (('emw', 3, 3), ('hydrocarbons', 3, 236), ('biomolecules', 3, 10),
                                          ('practical-chemistry', 3, 35), ('cell-biology', 6, 13),
                                          ('microbes-biology', 3, 10), ('reproductive-biology', 3, 12),
                                          ('evolution-biology', 3, 4), ('biology-biomolecules', 3, 20),
                                          ('ecology-biology', 9, 18), ('modern3-physics', 3, 0),
                                          ('modern2-physics', 3, 2),
                                          ('circular-physics-partial', 2, 4),
                                          ('circular-ex1', 1, 5), ('work-energy-partial', 2, 5),
                                          ('work-energy-ex1-first-page', 1, 1),
                                          ('work-energy-ex1-next-page', 1, 2),
                                          ('work-energy-ex1-kinetic', 1, 0),
                                          ('work-energy-ex1-graphs', 1, 9),
                                          ('work-energy-ex1-conservative', 1, 7),
                                          ('work-energy-ex1-power', 1, 4),
                                          ('work-energy-ex1-dashed-interval', 1, 1),
                                          ('work-energy-ex1-graph-match', 1, 4),
                                          ('gravitation-ex3', 1, 1),
                                          ('gravitation-ex2-late', 1, 0),
                                          ('gravitation-ex2-early', 1, 9),
                                          ('gravitation-ex1-first', 1, 0),
                                          ('gravitation-ex1-next', 1, 0),
                                          ('gravitation-ex1-acceleration', 1, 0),
                                          ('gravitation-ex1-potential', 1, 5),
                                          ('gravitation-ex1-orbits', 1, 0),
                                          ('gravitation-ex1-planetary', 1, 2),
                                          ('gravitation-ex1-page10', 1, 0),
                                          ('gravitation-ex1-page11', 1, 0),
                                          ('gravitation-ex1-last-page', 1, 2),
                                          ('gravitation-ex1-final-disputed-codes', 1, 0),
                                          ('gravitation-ex1-q11-field-graphs', 1, 4),
                                          ('kinematics-ex1-page2', 2, 2),
                                          ('kinematics-ex1-page3', 2, 0),
                                          ('kinematics-ex1-page4', 1, 0),
                                          ('kinematics-ex1-page5', 2, 0),
                                          ('kinematics-ex1-page6', 1, 0),
                                          ('kinematics-ex1-page7', 1, 0),
                                          ('kinematics-ex1-page8', 2, 0),
                                          ('kinematics-ex1-page9', 1, 6),
                                          ('kinematics-ex1-page10', 1, 8),
                                          ('kinematics-ex1-page11', 1, 9),
                                          ('kinematics-ex1-page12', 1, 11),
                                          ('kinematics-ex1-page13', 2, 9),
                                          ('kinematics-ex1-page14', 1, 1),
                                          ('kinematics-ex1-page15', 1, 0),
                                          ('kinematics-ex1-page16', 1, 0),
                                          ('kinematics-ex1-page17', 1, 0),
                                          ('kinematics-ex1-page18', 2, 2),
                                          ('kinematics-ex1-page19', 2, 2),
                                          ('kinematics-ex1-page20', 2, 0),
                                          ('kinematics-ex1-page21', 1, 1),
                                          ('kinematics-ex1-page22', 1, 0),
                                          ('kinematics-ex3-page28', 2, 2),
                                          ('kinematics-ex3-page29', 2, 0),
                                          ('kinematics-ex3-page30', 2, 0),
                                          ('kinematics-ex2-page23', 2, 0),
                                          ('kinematics-ex2-page24', 2, 0),
                                          ('kinematics-ex2-page25', 2, 1),
                                          ('kinematics-ex2-pages26-27', 2, 6),
                                          ('shm-ex3-page15', 1, 1),
                                          ('shm-ex3-pages16-17', 1, 1),
                                          ('shm-ex2-page11', 1, 4),
                                          ('shm-ex2-page12', 1, 1),
                                          ('shm-ex2-pages13-14', 1, 2),
                                          ('shm-ex1-page2', 1, 0),
                                          ('shm-ex1-page3', 1, 0),
                                          ('shm-ex1-page4', 1, 5),
                                          ('shm-ex1-page5', 1, 1),
                                          ('shm-ex1-page6', 1, 1),
                                          ('shm-ex1-page7', 1, 4),
                                          ('shm-ex1-page8', 1, 1),
                                          ('shm-ex1-pages9-10', 1, 0),
                                          ('wave-motion-ex3-page15', 1, 1),
                                          ('wave-motion-ex3-pages16-17', 1, 0),
                                          ('wave-motion-ex2-page12', 1, 0),
                                          ('wave-motion-ex2-pages13-14', 1, 0),
                                          ('current-electricity-ex1-page2', 1, 1),
                                          ('current-electricity-ex1-page3', 1, 1),
                                          ('current-electricity-ex1-page4', 1, 2),
                                          ('current-electricity-ex1-page5', 1, 7),
                                          ('current-electricity-ex1-page6', 1, 9),
                                          ('current-electricity-ex1-page7', 1, 7),
                                          ('current-electricity-ex1-page8', 1, 6),
                                          ('current-electricity-ex1-page9', 1, 4),
                                          ('current-electricity-ex1-page10', 1, 2),
                                          ('current-electricity-ex1-page11', 1, 3),
                                          ('current-electricity-ex1-page12', 1, 2),
                                          ('current-electricity-ex1-page13', 1, 2),
                                          ('current-electricity-ex1-page14', 1, 0),
                                          ('magnetic-effects-ex1-page2', 1, 4),
                                          ('magnetic-effects-ex1-page3', 1, 1),
                                          ('magnetic-effects-ex1-page4', 1, 2),
                                          ('magnetic-effects-ex1-page5', 1, 1),
                                          ('magnetic-effects-ex1-page6', 1, 0),
                                          ('magnetic-effects-ex1-page7', 1, 1),
                                          ('magnetic-effects-ex1-page8', 1, 4),
                                          ('magnetic-effects-ex1-page9', 1, 0),
                                          ('magnetic-effects-ex1-page10', 1, 0),
                                          ('magnetic-effects-ex1-page11', 1, 1),
                                          ('magnetic-effects-ex1-page12', 1, 0),
                                          ('magnetic-effects-ex1-page13', 1, 0),
                                          ('magnetic-effects-ex2-page14', 2, 2),
                                          ('magnetic-effects-ex2-page15', 2, 5),
                                          ('magnetic-effects-ex2-page16', 2, 5),
                                          ('magnetic-effects-ex2-page17', 1, 2),
                                          ('magnetic-effects-ex2-page18', 2, 0),
                                          ('magnetic-effects-ex2-page19', 2, 5),
                                          ('magnetic-effects-ex2-page20', 1, 0),
                                          ('magnetic-effects-ex3-page21', 1, 4),
                                          ('magnetic-effects-ex3-page22', 1, 8),
                                          ('magnetic-effects-ex3-page23', 1, 8),
                                          ('magnetic-effects-ex3-page24', 2, 5),
                                          ('magnetic-effects-ex3-page25', 1, 0),
                                          ('magnetic-effects-ex3-page26', 2, 1),
                                          ('magnetic-effects-ex3-page27', 2, 1),
                                          ('magnetic-effects-ex3-page28', 2, 2),
                                          ('ray-optics-ex1-page2', 1, 0),
                                          ('ray-optics-ex1-page3', 1, 0),
                                          ('ray-optics-ex1-page4', 1, 1),
                                          ('ray-optics-ex1-page5', 1, 5),
                                          ('ray-optics-ex1-page6', 1, 0),
                                          ('ray-optics-ex1-page7', 1, 2),
                                          ('ray-optics-ex1-page8', 1, 0),
                                          ('ray-optics-ex1-page9', 1, 0),
                                          ('ray-optics-ex2-page10', 1, 1),
                                          ('ray-optics-ex2-page11', 1, 0),
                                          ('ray-optics-ex2-page12', 1, 1),
                                          ('ray-optics-ex2-page13', 1, 1),
                                          ('ray-optics-ex2-page14', 1, 1),
                                          ('ray-optics-ex3-page15', 1, 1),
                                          ('ray-optics-ex3-page16', 1, 1),
                                          ('ray-optics-ex3-page17', 1, 0),
                                          ('semiconductor-ex1-page2', 1, 5),
                                          ('semiconductor-ex1-page3', 1, 0),
                                          ('semiconductor-ex1-page4', 1, 0),
                                          ('semiconductor-ex1-page5', 1, 5),
                                          ('semiconductor-ex1-page6', 1, 3),
                                          ('semiconductor-ex1-page7', 1, 11),
                                          ('semiconductor-ex1-page8', 1, 4),
                                          ('semiconductor-ex1-page9', 1, 7),
                                          ('semiconductor-ex2-page10', 1, 10),
                                          ('semiconductor-ex2-page11', 1, 8),
                                          ('semiconductor-ex2-page12', 1, 1),
                                          ('semiconductor-ex2-page13', 1, 6),
                                          ('semiconductor-ex2-page14', 1, 11),
                                          ('semiconductor-ex2-page15', 1, 5),
                                          ('semiconductor-ex3-page16', 1, 1),
                                          ('semiconductor-ex3-page17', 1, 2),
                                          ('semiconductor-ex3-page18', 1, 9),
                                          ('semiconductor-ex3-page19', 1, 3),
                                          ('rotational-ex1-page2', 1, 1),
                                          ('rotational-ex1-page3', 1, 6),
                                          ('rotational-ex1-page4', 1, 2),
                                          ('rotational-ex1-page5', 1, 1),
                                          ('rotational-ex1-page6', 1, 4),
                                          ('rotational-ex1-page7', 1, 0),
                                          ('rotational-ex1-page8', 1, 0),
                                          ('rotational-ex1-page9', 1, 0),
                                          ('rotational-ex1-page10', 1, 0),
                                          ('rotational-ex1-page11', 1, 0),
                                          ('rotational-ex2-page12', 1, 3),
                                          ('rotational-ex2-page13', 1, 0),
                                          ('rotational-ex2-page14', 1, 0),
                                          ('rotational-ex2-page15', 1, 2),
                                          ('rotational-ex2-page16', 1, 0),
                                          ('rotational-ex3-page17', 1, 4),
                                          ('rotational-ex3-page18', 1, 0),
                                          ('modern1-ex1-page2', 1, 0),
                                          ('modern1-ex1-page3', 1, 0),
                                          ('modern1-ex1-page4', 1, 1),
                                          ('modern1-ex1-page5', 1, 4),
                                          ('modern1-ex1-page6', 1, 0),
                                          ('modern1-ex1-page7', 1, 0),
                                          ('modern1-ex1-page8', 1, 0),
                                          ('modern1-ex1-page9', 1, 0),
                                          ('modern1-ex2-page10', 1, 4),
                                          ('modern1-ex2-page11', 1, 0),
                                          ('modern1-ex2-page12', 1, 0),
                                          ('modern1-ex2-page13', 1, 0),
                                          ('modern1-ex3-page14', 1, 0),
                                          ('modern1-ex3-page15', 1, 1),
                                          ('modern1-ex3-page16', 1, 1),
                                          ('modern1-ex3-page17', 1, 0),
                                          ('properties-ex1-page2', 1, 1),
                                          ('properties-ex1-page3', 1, 1),
                                          ('properties-ex1-page4', 2, 4),
                                          ('properties-ex1-page5', 1, 0),
                                          ('properties-ex1-page6', 1, 5),
                                          ('properties-ex1-page7', 1, 1),
                                          ('properties-ex1-page8', 1, 0),
                                          ('properties-ex1-page9', 1, 1),
                                          ('properties-ex1-page10', 1, 0),
                                          ('properties-ex1-page11', 1, 0),
                                          ('properties-ex2-page12', 2, 0),
                                          ('properties-ex2-page13', 2, 1),
                                          ('properties-ex2-page14', 2, 1),
                                          ('properties-ex2-page15', 2, 2),
                                          ('properties-ex2-page16', 2, 0),
                                          ('properties-ex3-page17', 2, 4),
                                          ('properties-ex3-page18', 2, 2),
                                          ('properties-ex3-page19', 1, 0),
                                          ('current-electricity-ex2-page15', 1, 3),
                                          ('current-electricity-ex2-page16', 1, 3),
                                          ('current-electricity-ex2-page17', 1, 4),
                                          ('current-electricity-ex2-page18', 1, 4),
                                          ('current-electricity-ex2-page19', 1, 3),
                                          ('current-electricity-ex2-page20', 1, 5),
                                          ('current-electricity-ex2-page21', 1, 0),
                                          ('current-electricity-ex3-page22', 1, 6),
                                          ('current-electricity-ex3-page23', 1, 3),
                                          ('current-electricity-ex3-page24', 1, 3),
                                          ('current-electricity-ex3-page25', 1, 4),
                                          ('current-electricity-ex3-page26', 1, 1),
                                          ('electrostatics-ex1-page2', 1, 1),
                                          ('electrostatics-ex1-page3', 1, 2),
                                          ('electrostatics-ex1-page4', 1, 3),
                                          ('electrostatics-ex1-page5', 1, 2),
                                          ('electrostatics-ex1-page6', 2, 3),
                                          ('electrostatics-ex1-page7', 2, 1),
                                          ('electrostatics-ex1-page8', 1, 3),
                                          ('electrostatics-ex1-page9', 2, 1),
                                          ('electrostatics-ex1-page10', 2, 1),
                                          ('electrostatics-ex2-page11', 2, 1),
                                          ('electrostatics-ex2-page12', 2, 0),
                                          ('electrostatics-ex2-page13', 2, 1),
                                          ('electrostatics-ex2-page14', 2, 2),
                                          ('electrostatics-ex2-page15', 2, 1),
                                          ('electrostatics-ex3-page16', 2, 3),
                                          ('electrostatics-ex3-page17', 1, 2),
                                          ('electrostatics-ex3-page18', 2, 1),
                                          ('electrostatics-ex3-page19', 2, 2),
                                          ('wave-motion-ex1-page2', 1, 0),
                                          ('wave-motion-ex1-page3', 1, 0),
                                          ('wave-motion-ex1-page4', 1, 1),
                                          ('wave-motion-ex1-page5', 1, 0),
                                          ('wave-motion-ex1-page6', 1, 1),
                                          ('wave-motion-ex1-page7', 1, 0),
                                          ('wave-motion-ex1-page8', 1, 0),
                                          ('wave-motion-ex1-page9', 1, 0),
                                          ('wave-motion-ex1-pages10-11', 1, 0),
                                          ('wave-optics-ex1-pages2-3', 1, 0),
                                          ('wave-optics-ex1-page4', 1, 0),
                                          ('wave-optics-ex1-pages5-6', 1, 2),
                                          ('wave-optics-ex1-page7', 1, 0),
                                          ('wave-optics-ex1-pages8-9', 1, 0),
                                          ('wave-optics-ex1-pages10-11', 1, 0),
                                          ('wave-optics-ex3', 1, 0),
                                          ('wave-optics-ex2-page12', 1, 0),
                                          ('wave-optics-ex2-page13', 1, 0),
                                          ('wave-optics-ex2-pages14-15', 1, 0),
                                          ('thermal-physics-ex1-page2', 1, 3),
                                          ('thermal-physics-ex1-page3', 1, 2),
                                          ('thermal-physics-ex1-page4', 1, 2),
                                          ('thermal-physics-ex1-page5', 1, 5),
                                          ('thermal-physics-ex1-pages6-7', 1, 3),
                                          ('thermal-physics-ex1-page8', 1, 0),
                                          ('thermal-physics-ex1-page9', 1, 0),
                                          ('thermal-physics-ex1-page10', 1, 4),
                                          ('thermal-physics-ex1-page11', 1, 5),
                                          ('thermal-physics-ex1-page12', 2, 9),
                                          ('thermal-physics-ex1-page13', 1, 4),
                                          ('thermal-physics-ex1-page14', 1, 1),
                                          ('thermal-physics-ex1-page15', 1, 0),
                                          ('thermal-physics-ex1-page16', 1, 0),
                                          ('thermal-physics-ex1-page17', 1, 0),
                                          ('thermal-physics-ex1-page18', 2, 0),
                                          ('thermal-physics-ex1-page19', 1, 5),
                                          ('thermal-physics-ex1-page20', 1, 6),
                                          ('thermal-physics-ex1-page21', 1, 4),
                                          ('thermal-physics-ex1-page22', 1, 1),
                                          ('thermal-physics-ex1-pages23-24', 1, 8),
                                          ('thermal-physics-ex2-page26', 3, 2),
                                          ('thermal-physics-ex2-page27', 3, 1),
                                          ('thermal-physics-ex2-page28', 3, 1),
                                          ('thermal-physics-ex2-page29', 3, 2),
                                          ('thermal-physics-ex2-page30', 3, 0),
                                          ('thermal-physics-ex2-page31', 3, 2),
                                          ('thermal-physics-ex2-page32', 4, 1),
                                          ('thermal-physics-ex2-page33', 2, 1),
                                          ('thermal-physics-ex3-page34', 2, 0),
                                          ('thermal-physics-ex3-page35', 3, 6),
                                          ('thermal-physics-ex3-page36', 2, 1)):
        path = DATA / f'pdf-{chapter}-chapter-manifest.json'
        if path.exists():
            banks = set(json.loads(path.read_text())['bank_files'])
            images = set()
            for filename in banks:
                for q in json.loads((DATA / filename).read_text())['questions']:
                    images.update(q['img'])
                    images.update(ref for group in q['optionImages'] for ref in group)
            assert len(banks) == bank_count and len(images) == expected
            # A source-reviewed held question can retain a provenance crop without
            # attaching the disputed question to a published Practice card.
            manifest = json.loads(path.read_text())
            if chapter.startswith(('current-electricity-ex1-page', 'current-electricity-ex2-page', 'kinematics-ex1-page14')):
                ledger = json.loads((DATA / manifest['source_review_file'].removeprefix('data/')).read_text())
                for name, ref in manifest.get('figure_files', {}).items():
                    assert hashlib.sha256((IMAGES / ref).read_bytes()).hexdigest() == ledger['figure_sha256'][name]
                    reviewed_images.add(ref)
            if base_url:
                for filename in sorted(banks):
                    verify_served_asset(base_url, DATA / filename)
                    totals['served_assets_checked'] += 1
                for ref in sorted(images | (set(manifest['figure_files'].values()) if chapter.startswith(('current-electricity-ex1-page', 'current-electricity-ex2-page', 'kinematics-ex1-page14')) else set())):
                    verify_served_asset(base_url, IMAGES / ref)
                    totals['served_assets_checked'] += 1
            reviewed_banks.update(banks)
            reviewed_images.update(images)
    # Dr. Ali has separate source-render/key/hold guards. Here account for its
    # direct figure assets (including served bytes), without certifying OCR.
    ali_banks = ('biology-morphology-and-anatomy-of-flowering-plants-dr-ali-ex1.json',
                 'biology-morphology-and-anatomy-of-flowering-plants-dr-ali-ex1b.json',
                 'biology-structural-organisation-in-animals-dr-ali-ex1b.json',
                 'biology-cell-the-unit-of-life-dr-ali-ex1b.json',
                 'biology-biomolecules-dr-ali-ex1b.json',
                 'biology-cell-cycle-and-cell-division-dr-ali-ex1b.json',
                 'biology-transport-in-plants-dr-ali-ex1b.json',
                 'biology-mineral-nutrition-dr-ali-ex1b.json',
                 'biology-photosynthesis-in-plants-dr-ali-ex1b.json',
                 'biology-respiration-in-plants-dr-ali-ex1b.json',
                 'biology-plant-growth-and-development-dr-ali-ex1b.json',
                 'biology-digestion-and-absorption-dr-ali-ex1b.json',
                 'biology-breathing-and-exchange-of-gases-dr-ali-ex1b.json',
                 'biology-body-fluids-and-circulation-dr-ali-ex1b.json',
                 'biology-neural-control-and-coordination-dr-ali-ex1b.json',
                 'biology-microbes-in-human-welfare-dr-ali-ex1.json',
                 'biology-microbes-in-human-welfare-dr-ali-ex1b.json',
                 'biology-reproduction-in-organisms-dr-ali-ex1.json',
                 'biology-animal-kingdom-dr-ali-ex1.json',
                 'biology-sexual-reproduction-in-flowering-plants-dr-ali-ex1.json',
                 'biology-human-reproduction-dr-ali-ex1.json',
                 'biology-reproductive-health-dr-ali-ex1.json',
                 'biology-principles-of-inheritance-and-variation-dr-ali-ex1.json',
                 'biology-molecular-basis-of-inheritance-dr-ali-ex1.json',
                 'biology-evolution-dr-ali-ex1.json',
                 'biology-human-health-and-disease-dr-ali-ex1.json',
                 'biology-organisms-and-populations-dr-ali-ex1.json',
                 'biology-ecosystem-dr-ali-ex1.json',
                 'biology-biodiversity-and-conservation-dr-ali-ex1.json',
                 'biology-environmental-issues-dr-ali-ex1.json')
    ali_refs = set()
    for filename in ali_banks:
        path = DATA / filename
        assert path.is_file()
        for q in json.loads(path.read_text())['questions']:
            ali_refs.update(q['img'])
            ali_refs.update(ref for group in q['optionImages'] for ref in group)
        if base_url:
            verify_served_asset(base_url, path)
            totals['served_assets_checked'] += 1
    assert all((IMAGES / ref).is_file() for ref in ali_refs)
    ali_direct_refs = {ref for ref in ali_refs if ref.startswith('pdf-figures/')}
    assert ali_direct_refs == {'pdf-figures/' + p.name for p in (IMAGES / 'pdf-figures').glob('*dr-ali*.png')}
    if base_url:
        for ref in sorted(ali_refs):
            verify_served_asset(base_url, IMAGES / ref)
            totals['served_assets_checked'] += 1
    reviewed_images.update(ali_direct_refs)
    assert actual_banks == seen_banks | reviewed_banks and actual_images == seen_images | reviewed_images
    assert (totals['exercise_files'], totals['questions'], totals['figures']) == (57, 2642, 686)
    assert len(per_chapter) == 17
    result = {'scope': '19 PDF source documents / 17 site chapters',
              'exercise_files': totals['exercise_files'], 'questions': totals['questions'],
              'figures': totals['figures'], 'questions_with_multiple_correct_keys': totals['multiple_correct_keys'],
              'broken_asset_links': 0, 'orphaned_direct_images': 0,
              'questions_with_identical_choice_text_and_images': duplicate_choices,
              'served_assets_checked': totals['served_assets_checked'],
              'served_origin_verified': bool(base_url), 'site_origin_checked': base_url,
              'public_domain_verified': bool(base_url and urlparse(base_url).hostname == 'edupulse.cc.cd'),
              'manual_pdf_math_and_figure_review_complete': False,
              'chapters': per_chapter}
    (DATA / 'pdf-site-audit.json').write_text(json.dumps(result, indent=2) + '\n')
    print(f"OK: {totals['questions']} questions and {totals['figures']} figures across {len(per_chapter)} site chapters; "
          f"{totals['served_assets_checked']} served assets byte-checked")


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--base-url', help='Site origin, to GET and byte-compare every published JSON/PNG')
    audit(parser.parse_args().base_url)
