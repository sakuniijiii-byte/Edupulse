#!/usr/bin/env python3
"""One-shot publisher for reviewed Modern Physics III / Atoms. Do NOT rerun."""
import hashlib
import json
import shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PREVIEW=ROOT/'.cache/new-physics-review/atoms-preview'
DATA=ROOT/'data'

def sha(b):return hashlib.sha256(b).hexdigest()

def main():
    audit=json.loads((PREVIEW/'source-audit.json').read_text())
    browser=json.loads((PREVIEW/'browser-audit.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    assert index['chapterCounts']['Physics|Atoms']==0
    assert audit['section_counts']==[17,20,5] and len(audit['questions'])==42
    assert audit['independently_read_printed_key_cells']==42 and len(audit['page_glyphs'])==7
    assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
    assert [(v['width'],v['height'],v['loaded'],v['rendered']) for v in browser['viewports']]==[(1280,900,42,42),(390,844,42,42)]
    assert sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']
    reviews={r['id']:r for r in audit['questions']};assert len(reviews)==42
    ids=set()
    for ex,name in enumerate(audit['banks'],1):
        assert not (DATA/name).exists() and name not in index['files']
        bank=json.loads((PREVIEW/'data'/name).read_text())
        assert bank['subject']=='Physics' and bank['chapter']=='Atoms' and bank['exercise']==f'ex{ex}'
        assert len(bank['questions'])==audit['section_counts'][ex-1]
        for n,q in enumerate(bank['questions'],1):
            r=reviews[q['id']];assert q['id']==q['qKey'] and q['id'] not in ids;ids.add(q['id'])
            assert q['no']==r['printed_number']==n and q['section']==r['exercise']
            assert q['sourcePage']==r['pdf_page'] and q['sourcePdf']==audit['source_pdf']
            assert sha(q['q'].encode())==r['stem_sha256']
            assert len(q['o'])==4 and all(q['o']) and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
            assert q['a']==r['printed_key'] and q['acceptedCorrect']==[q['a']-1]
            assert q['img']==[] and q['optionImages']==[[],[],[],[]] and q['lockOrder']
            assert not q['pdfReviewComplete']
    assert len(ids)==42
    for name in audit['banks']: shutil.copyfile(PREVIEW/'data'/name,DATA/name)
    audit.update(status='LOCALLY PUBLISHED — production not verified',local_browser_viewports=[1280,390],
                 browser_rendered_per_viewport=42,local_published=True)
    (DATA/'pdf-modern3-physics-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
       'chapter_counts':{'Physics|Atoms':42},'bank_files':audit['banks'],
       'total_questions':42,'ordered_choices':168,'printed_key_cells_independently_read':42,
       'figure_files':{},'local_preview_passed':True,
       'source_review_file':'data/pdf-modern3-physics-source-review.json',
       'production_verified':False,'scope':'Modern Physics III / Atoms only; the other new Physics PDFs remain unpublished.'}
    (DATA/'pdf-modern3-physics-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Locally published 42 Physics Atoms cards in 3 banks; production not verified')

if __name__=='__main__':main()
