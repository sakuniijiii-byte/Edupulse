#!/usr/bin/env python3
"""One-shot local publisher of reviewed Modern Physics II / Nuclei. Do NOT rerun."""
import hashlib
import json
import shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PREVIEW=ROOT/'.cache/new-physics-review/nuclei-preview'
DATA=ROOT/'data'
def sha(b):return hashlib.sha256(b).hexdigest()

def main():
    audit=json.loads((PREVIEW/'source-audit.json').read_text())
    browser=json.loads((PREVIEW/'browser-audit.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    assert index['chapterCounts']['Physics|Nuclei']==0
    assert audit['section_counts']==[53,11,18] and len(audit['questions'])==82
    assert audit['independently_read_printed_key_cells']==82 and len(audit['page_glyphs'])==9
    assert len(audit['figures'])==2 and not audit['production_verified']
    assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
    assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,82,82,2),(390,844,82,82,2)]
    assert sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']
    reviews={r['id']:r for r in audit['questions']};assert len(reviews)==82
    figures={f['ref']:f['sha256'] for f in audit['figures']};assert len(figures)==2
    ids=set();assignments=0
    for ex,name in enumerate(audit['banks'],1):
        assert not (DATA/name).exists() and name not in index['files']
        bank=json.loads((PREVIEW/'data'/name).read_text())
        assert bank['subject']=='Physics' and bank['chapter']=='Nuclei' and bank['exercise']==f'ex{ex}'
        assert len(bank['questions'])==audit['section_counts'][ex-1]
        for n,q in enumerate(bank['questions'],1):
            r=reviews[q['id']];assert q['id']==q['qKey'] and q['id'] not in ids;ids.add(q['id'])
            assert q['no']==r['printed_number']==n and q['section']==r['exercise']==f'ex{ex}'
            assert q['sourcePage']==r['pdf_page'] and q['sourcePdf']==audit['source_pdf']
            assert sha(q['q'].encode())==r['stem_sha256']
            assert len(q['o'])==4 and all(q['o']) and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
            assert q['a']==r['printed_key'] and q['acceptedCorrect']==[q['a']-1]
            assert q['img']==([r['figure']['ref']] if r['figure'] else [])
            assert q['optionImages']==[[],[],[],[]] and q['lockOrder'] and not q['pdfReviewComplete']
            assignments+=len(q['img'])
    assert len(ids)==82 and assignments==2
    for ref,digest in figures.items():
        assert not (ROOT/'images'/ref).exists()
        raw=(PREVIEW/'images'/ref).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
    for ref in figures:
        (ROOT/'images'/ref).parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(PREVIEW/'images'/ref,ROOT/'images'/ref)
    for name in audit['banks']:shutil.copyfile(PREVIEW/'data'/name,DATA/name)
    audit.update(status='LOCALLY PUBLISHED — production not verified',local_browser_viewports=[1280,390],
                 browser_rendered_per_viewport=82,local_published=True)
    (DATA/'pdf-modern2-physics-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
       'chapter_counts':{'Physics|Nuclei':82},'bank_files':audit['banks'],
       'total_questions':82,'ordered_choices':328,'printed_key_cells_independently_read':82,
       'figure_files':figures,'figure_assignments':2,'local_preview_passed':True,
       'source_review_file':'data/pdf-modern2-physics-source-review.json',
       'production_verified':False,'scope':'Modern Physics II / Nuclei only; other new Physics PDFs remain unpublished.'}
    (DATA/'pdf-modern2-physics-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Locally published 82 Physics Nuclei cards in 3 banks, 2 crops; production not verified')
if __name__=='__main__':main()
