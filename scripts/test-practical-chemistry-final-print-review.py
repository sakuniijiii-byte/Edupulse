#!/usr/bin/env python3
"""Pin the second, page-by-page visual comparison of all 192 published MCQs.

The JSON fixture is a human-reviewed record of final bank bytes, *not* an OCR
or computer-vision proof of the printed page. Never update its hashes merely
because a bank changed: re-open the named PDF page, compare its stem, four
ordered choices, key and every assigned panel, then record the repair/review.
The original source PDF is ignored by Git, so CI checks its declared digest
and local runs also hash the source whenever it is present.
"""
import hashlib
import json
import runpy
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'
REVIEW=DATA/'pdf-practical-chemistry-final-print-review.json'
SOURCE=ROOT/'source-pdfs/206_Inorganic_Chemistry_Principles_Related_To_Practical_Chemistr.pdf'
SECTIONS=(('physical','CRP',47,range(10,14)),('inorganic','CPI',90,range(31,38)),
          ('organic','CRO',55,range(48,53)))

def canonical_row(q):
    """Only printed content, ordered slots, source identity and placements."""
    return {field:q[field] for field in ('id','sourcePdf','sourcePage','q','o','a','img','optionImages')}

def digest(value):
    raw=json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode('utf-8')
    return hashlib.sha256(raw).hexdigest()

def main():
    review=json.loads(REVIEW.read_text())
    source_hash='408dd9866425fdd8f7c9950471b27e1aadce96edc1f9e315f4c1bde1e77d03ae'
    chapter=json.loads((DATA/'pdf-practical-chemistry-chapter-manifest.json').read_text())
    assert review['source_pdf']==SOURCE.name and review['source_sha256']==chapter['source_sha256']==source_hash
    if SOURCE.exists():assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==source_hash
    assert review['scope']=={'rows':192,'ordered_choice_slots':768,'printed_keys':192,'distinct_figures':35}
    assert chapter['final_published_rows_independently_compared_to_print'] is True
    # A later, separately recorded production check does not replace print QA.
    if chapter['production_verified']:
        assert chapter['production_verification_fixture']=='data/pdf-practical-chemistry-production-verification.json'
        assert (ROOT/chapter['production_verification_fixture']).is_file()
    keys=runpy.run_path(str(ROOT/'scripts/test-practical-chemistry-source-keys.py'))['PRINTED']
    rows={};figures={};choices=0
    for section,prefix,count,pages in SECTIONS:
        name=f'chemistry-principles-related-to-practical-chemistry-allen-pdf-practical-{section}-ex1.json'
        bank=json.loads((DATA/name).read_text())
        assert name in chapter['bank_files'] and len(bank['questions'])==count
        assert set(q['sourcePage'] for q in bank['questions'])==set(pages)
        assert review['pdf_pages'][section]==list(pages)
        printed=''.join(keys[prefix]);assert len(printed)==count
        for n,q in enumerate(bank['questions'],1):
            code=f'{prefix}{n:03}';assert q['id']==f'chemistry-practical-chemistry-{prefix.lower()}-q{n}'
            assert q['a']==int(printed[n-1]) and len(q['o'])==len(q['optionImages'])==4
            assert all(q['o'][i].strip() or q['optionImages'][i] for i in range(4))
            assert code not in rows
            rows[code]=digest(canonical_row(q));choices+=4
            for ref in q['img']+[f for slot in q['optionImages'] for f in slot]:
                filename=ref.split('/')[-1]
                assert ref=='pdf-figures/'+filename and filename.startswith('chemistry-practical-'+section+'-')
                raw=(ROOT/'images'/ref).read_bytes()
                hash=hashlib.sha256(raw).hexdigest()
                if filename in figures:assert figures[filename]==hash
                figures[filename]=hash
    assert len(rows)==192 and choices==768 and len(figures)==35
    assert review['published_row_sha256']==rows, 'Final bank changed: re-compare changed rows to printed pages before updating fixture.'
    assert review['published_figure_sha256']==figures, 'Panel changed: re-compare its exact printed slot before updating fixture.'
    print('PASS second print-review fixture: 192 rows, 768 ordered choices, 192 printed keys, 35 panel bytes locked; production evidence separate')

if __name__=='__main__':main()
