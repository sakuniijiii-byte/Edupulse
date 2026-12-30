#!/usr/bin/env python3
"""Fail-closed identity/ordering/crop guard for reviewed, unpublished CPI rows.

The guard checks the recorded print comparison; it cannot replace visual
comparison of the source PDF or the separate real-Practice browser audit.
"""
import hashlib
import json
import runpy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SHA='408dd9866425fdd8f7c9950471b27e1aadce96edc1f9e315f4c1bde1e77d03ae'
FIGURES={29:'inorganic-q29-stem.png',34:'inorganic-q34-stem.png',
 35:'inorganic-q35-stem.png',**{n:'inorganic-q38-40-passage.png' for n in (38,39,40)},
 **{n:'inorganic-q41-42-passage.png' for n in (41,42)}}
PAGES={31:17,32:13,33:11,34:13,35:16,36:18,37:2}

def main():
    ledger=json.loads((ROOT/'data/pdf-practical-inorganic-source-review.json').read_text())
    intake=json.loads((ROOT/'data/pdf-practical-chemistry-intake.json').read_text())
    catalog=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    fixture=runpy.run_path(str(ROOT/'scripts/test-practical-chemistry-source-keys.py'))['PRINTED']
    keys=''.join(fixture['CPI']);assert len(keys)==90
    assert ledger['source_sha256']==intake['class_12_sha256']==SHA
    assert ledger['question_count']==ledger['source_reviewed_stems_and_options']==90
    assert ledger['unreviewed_question_count']==0 and ledger['printed_key_cells_independently_checked']==90
    assert len(ledger['questions'])==90 and ledger['unique_reviewed_stem_panels']==5
    inorganic=next(s for s in intake['sections'] if s['code_prefix']=='CPI')
    assert inorganic['source_reviewed_question_count']==90 and inorganic['unreviewed']==0
    published=catalog['chapterCounts']['Chemistry|Principles Related to Practical Chemistry']
    assert published>=intake['published']  # chapter total also includes later non-PDF sets (e.g. PYQ)
    assert len(list((ROOT/'data').glob('chemistry-principles-related-to-practical-chemistry-allen-pdf-*.json')))==(3 if intake['published'] else 0)
    pages={p:0 for p in PAGES};figures=set();ids=set()
    for n,(q,digit) in enumerate(zip(ledger['questions'],keys),1):
        assert q['id']==f'chemistry-practical-chemistry-cpi-q{n}' and q['code']==f'CPI{n:03}'
        assert q['id'] not in ids;ids.add(q['id'])
        assert q['source_sha256']==SHA and q['source_pdf']==intake['class_12_source']
        assert q['printed_page']==q['pdf_page']+38 and q['pdf_page'] in pages
        pages[q['pdf_page']]+=1
        assert q['printed_key']=='ABCD'[int(digit)-1]
        assert q['review_status']=='compared_with_rendered_print'
        assert q['reviewed_fields']==['printed_key','stem','four_ordered_choices','figures']
        assert q['unresolved_fields']==[] and q['question_text'].strip()
        assert list(q['options'])==list('ABCD') and all(q['options'][k].strip() for k in 'ABCD')
        assert q['unreviewed_question_text_candidate'] is None and q['unreviewed_options_candidate'] is None
        assert q['option_panels']=={} and len(q['stem_panels'])==(1 if n in FIGURES else 0)
        for panel in q['stem_panels']:
            assert panel['file']==FIGURES[n] and panel['slot']=='stem'
            assert panel['source_pdf_page'] in (32,33)
            assert panel['visual_review_status']=='compared_with_rendered_pdf_page'
            raw=(ROOT/'review-assets/practical-inorganic'/panel['file']).read_bytes()
            assert raw.startswith(b'\x89PNG\r\n\x1a\n') and hashlib.sha256(raw).hexdigest()==panel['sha256']
            figures.add(panel['file'])
    assert pages==PAGES and figures==set(FIGURES.values()) and len(ids)==90
    assert ledger['questions'][1]['options']['B']=='C₂O₄²⁻'
    assert ledger['questions'][35]['question_text'].startswith('Statement-1 : On passing CO₂')
    assert ledger['questions'][39]['options']['A']=='Br₂'
    assert ledger['questions'][39]['options']['B']=='Br₂ + NO₂'
    assert ledger['questions'][47]['options']['B']=='HgI₄²⁻'
    assert ledger['questions'][88]['options']['A']==ledger['questions'][88]['options']['C']=='NO₂⁻'
    print(f'PASS Inorganic source ledger: 90 IDs, 360 choices, 90 keys, 5 unique panels (8 assignments); {published} chapter MCQs indexed locally')
if __name__=='__main__':main()
