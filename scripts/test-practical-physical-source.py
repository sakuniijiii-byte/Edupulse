#!/usr/bin/env python3
"""Guard all 47 reviewed physical-exercise source rows and 5 stem panels.

This checks recorded print comparison identity and deterministic crop bytes; it
cannot replace human visual comparison with the original PDF or browser QA.
"""
import hashlib
import json
import runpy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SHA='408dd9866425fdd8f7c9950471b27e1aadce96edc1f9e315f4c1bde1e77d03ae'
PREFIX='chemistry-practical-chemistry-crp-q'

def main():
    report=json.loads((ROOT/'data/pdf-practical-physical-source-review.json').read_text())
    intake=json.loads((ROOT/'data/pdf-practical-chemistry-intake.json').read_text())
    catalog=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    keys=''.join(runpy.run_path(str(ROOT/'scripts/test-practical-chemistry-source-keys.py'))['PRINTED']['CRP'])
    assert report['source_sha256']==intake['class_12_sha256']==SHA
    physical=next(s for s in intake['sections'] if s['code_prefix']=='CRP')
    assert report['question_count']==report['fully_text_reviewed']==physical['source_reviewed_question_count']==47
    assert report['stem_panels_visually_reviewed']==5 and len(report['questions'])==len(keys)==47
    published=catalog['chapterCounts']['Chemistry|Principles Related to Practical Chemistry']
    assert published>=intake['published']  # chapter total also includes later non-PDF sets (e.g. PYQ)
    assert len(list((ROOT/'data').glob('chemistry-principles-related-to-practical-chemistry-allen-pdf-*.json')))==(3 if intake['published'] else 0)
    seen=set();panels=set();pages={10:0,11:0,12:0,13:0}
    for n,(q,digit) in enumerate(zip(report['questions'],keys),1):
        assert q['id']==PREFIX+str(n) and q['code']==f'CRP{n:03}'
        assert q['id'] not in seen;seen.add(q['id'])
        assert q['printed_key']=='ABCD'[int(digit)-1]
        assert q['source_sha256']==SHA and q['source_pdf']==intake['class_12_source']
        assert q['printed_page']==q['pdf_page']+38 and q['pdf_page'] in pages
        pages[q['pdf_page']]+=1
        assert q['text_review_status']=='stem_and_four_ordered_choices_compared_with_rendered_print'
        assert q['question_text'].strip() and list(q['options'])==list('ABCD')
        assert all(q['options'][x].strip() for x in 'ABCD')
        assert q['option_panels']=={}
        assert len(q['stem_panels'])==(1 if n in (35,36,37,38,47) else 0)
        for p in q['stem_panels']:
            assert p['visual_review_status']=='compared_with_rendered_pdf_page' and p['slot']=='stem'
            assert p['file'] not in panels;panels.add(p['file'])
            raw=(ROOT/'review-assets/practical-physical'/p['file']).read_bytes()
            assert raw.startswith(b'\x89PNG\r\n\x1a\n') and hashlib.sha256(raw).hexdigest()==p['sha256']
    assert pages=={10:14,11:14,12:11,13:8} and len(panels)==5
    print(f'PASS Physical source ledger: 47 IDs, 188 options, 47 keys, 5 stem diagrams; {published} chapter MCQs indexed locally')
if __name__=='__main__':main()
