#!/usr/bin/env python3
"""Fail-closed identity/ordering and hashed-panel guard for reviewed CRO rows.

Records the prior visual source comparison; it cannot independently perform
final-row visual QA or establish production availability.
"""
import hashlib
import json
import runpy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SHA='408dd9866425fdd8f7c9950471b27e1aadce96edc1f9e315f4c1bde1e77d03ae'
STEMS={28,29,30,31}
OPTIONS={29:'ABCD',34:'ABCD',35:'ABCD',48:'C',49:'CD',50:'BCD',51:'BC',55:'C'}
PAGES={48:14,49:13,50:6,51:13,52:9}

def main():
    review=json.loads((ROOT/'data/pdf-practical-organic-source-review.json').read_text())
    intake=json.loads((ROOT/'data/pdf-practical-chemistry-intake.json').read_text())
    catalog=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    keys=''.join(runpy.run_path(str(ROOT/'scripts/test-practical-chemistry-source-keys.py'))['PRINTED']['CRO'])
    assert review['source_sha256']==intake['class_12_sha256']==SHA
    assert review['question_count']==review['source_reviewed_stems_and_options']==55
    assert review['printed_key_cells_independently_checked']==55 and len(keys)==55
    assert review['unique_reviewed_panels']==25
    assert intake['independently_source_reviewed']==192 and intake['unreviewed']==0
    published=catalog['chapterCounts']['Chemistry|Principles Related to Practical Chemistry']
    assert published>=intake['published']  # chapter total also includes later non-PDF sets (e.g. PYQ)
    assert len(list((ROOT/'data').glob('chemistry-principles-related-to-practical-chemistry-allen-pdf-*.json')))==(3 if intake['published'] else 0)
    pages={p:0 for p in PAGES};ids=set();figures=set()
    for n,(q,digit) in enumerate(zip(review['questions'],keys),1):
        assert q['id']==f'chemistry-practical-chemistry-cro-q{n}' and q['code']==f'CRO{n:03}'
        assert q['id'] not in ids;ids.add(q['id'])
        assert q['source_sha256']==SHA and q['source_pdf']==intake['class_12_source']
        assert q['printed_page']==q['pdf_page']+38 and q['pdf_page'] in pages
        pages[q['pdf_page']]+=1
        assert q['printed_key']=='ABCD'[int(digit)-1]
        assert q['review_status']=='compared_with_rendered_print'
        assert q['reviewed_fields']==['printed_key','stem','four_ordered_choices','figures']
        assert q['unresolved_fields']==[] and q['question_text'].strip()
        assert list(q['options'])==list('ABCD')
        assert all(bool(q['options'][c].strip()) != bool(q['option_panels'].get(c)) for c in 'ABCD')
        assert len(q['stem_panels'])==(1 if n in STEMS else 0)
        assert ''.join(q['option_panels'])==OPTIONS.get(n,'')
        for p in q['stem_panels']+[p for ps in q['option_panels'].values() for p in ps]:
            assert p['visual_review_status']=='compared_with_rendered_pdf_page'
            assert p['slot'] in ('stem','A','B','C','D')
            assert p['source_pdf_page'] in (50,51,52)
            assert p['file'] not in figures;figures.add(p['file'])
            raw=(ROOT/'review-assets/practical-organic'/p['file']).read_bytes()
            assert raw.startswith(b'\x89PNG\r\n\x1a\n') and hashlib.sha256(raw).hexdigest()==p['sha256']
    assert pages==PAGES and len(figures)==25 and len(ids)==55
    assert review['questions'][17]['options']['C']=='Tollen’s test'
    assert review['questions'][20]['question_text']=='Pentane–2–one and pentane–3–one are differentiated by'
    assert 'shown below' in review['questions'][29]['question_text']
    assert review['questions'][28]['option_panels']['C'][0]['pdf_rect']==[76,388,296,455]
    assert [review['questions'][34]['option_panels'][k][0]['pdf_rect'][1] for k in 'BCD']==[318,350,383]
    assert review['questions'][33]['question_text'].startswith("An aromatic compound 'X'")
    assert review['questions'][49]['question_text']=='Which compound burn non sooty flame ?'
    print(f'PASS Organic source ledger: 55 IDs, 220 choices, 55 keys, 25 panels; {published} chapter MCQs indexed locally')
if __name__=='__main__':main()
