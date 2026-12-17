#!/usr/bin/env python3
"""One-shot local publisher for source-checked Reproductive Health. Do NOT rerun."""
import hashlib
import json
import shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/five-biology-review/reproductive-preview'
DATA=ROOT/'data'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
    review=json.loads((DEST/'source-audit.json').read_text())
    browser=json.loads((DEST/'browser-audit.json').read_text())
    catalog=json.loads((DATA/'practice-bank-index.json').read_text())
    assert catalog['chapterCounts']['Biology|Reproductive Health']==0
    assert review['question_count']==91 and review['section_counts']==[31,33,27]
    assert review['independently_read_printed_key_cells']==91 and len(review['page_glyphs'])==12
    assert len(review['questions'])==91 and len(review['diagrams'])==12 and not review['production_verified']
    assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
    assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,91,91,12),(390,844,91,91,12)]
    assert sha((ROOT/'source-pdfs'/review['source_pdf']).read_bytes())==review['source_sha256']
    records={r['id']:r for r in review['questions']};assert len(records)==91
    figures={f['ref']:f['sha256'] for f in review['diagrams']};assert len(figures)==12
    ids=set();assignments=0
    for ex,name in enumerate(review['banks'],1):
        assert not (DATA/name).exists() and name not in catalog['files']
        bank=json.loads((DEST/'data'/name).read_text())
        assert bank['subject']=='Biology' and bank['chapter']=='Reproductive Health' and bank['exercise']==f'ex{ex}'
        assert len(bank['questions'])==[31,33,27][ex-1]
        for n,q in enumerate(bank['questions'],1):
            r=records[q['id']];assert q['id'] not in ids and q['id']==q['qKey'];ids.add(q['id'])
            assert q['no']==r['printed_number']==n and q['section']==r['exercise']==f'ex{ex}'
            assert q['sourcePage']==r['pdf_page'] and q['sourcePdf']==review['source_pdf']
            assert sha(q['q'].encode())==r['stem_sha256']
            assert len(q['o'])==4 and all(q['o']) and [sha(v.encode()) for v in q['o']]==r['ordered_choices_sha256']
            assert q['a']==r['key_from_rendered_grid'] and q['acceptedCorrect']==[q['a']-1]
            assert q['img']==[x['ref'] for x in r['figures']] and q['optionImages']==[[],[],[],[]]
            assert q['lockOrder'] and not q['pdfReviewComplete']
            assignments+=len(q['img'])
    assert len(ids)==91 and assignments==12
    for ref,digest in figures.items():
        assert not (ROOT/'images'/ref).exists()
        raw=(DEST/'images'/ref).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
    for ref in figures:
        (ROOT/'images'/ref).parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(DEST/'images'/ref,ROOT/'images'/ref)
    for name in review['banks']:shutil.copyfile(DEST/'data'/name,DATA/name)
    review.update(status='LOCALLY PUBLISHED — production not verified',local_browser_viewports=[1280,390],
                  browser_preview_rendered_per_viewport=91,local_published=True)
    (DATA/'pdf-reproductive-biology-source-review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
    manifest={'source_pdf':review['source_pdf'],'source_sha256':review['source_sha256'],
              'chapter_counts':{'Biology|Reproductive Health':91},'bank_files':review['banks'],
              'total_questions':91,'ordered_choices':364,'printed_key_cells_independently_read':91,
              'figure_files':figures,'figure_assignments':12,'chapter_local_preview_passed':True,
              'source_review_file':'data/pdf-reproductive-biology-source-review.json',
              'production_verified':False,
              'scope':'Only Biology Reproductive Health. Ecology, Evolution, Biology Biomolecules and held Environmental Issues not published here.'}
    (DATA/'pdf-reproductive-biology-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Locally published 91 Reproductive Health cards, 3 banks, 12 crops; production not verified')
if __name__=='__main__':main()
