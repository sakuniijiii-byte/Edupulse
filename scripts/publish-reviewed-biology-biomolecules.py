#!/usr/bin/env python3
"""One-shot local publisher for source-checked Biomolecules. Do NOT rerun."""
import hashlib
import json
import shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/five-biology-review/biology-biomolecules-preview'
DATA=ROOT/'data'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
    review=json.loads((DEST/'source-audit.json').read_text())
    browser=json.loads((DEST/'browser-audit.json').read_text())
    catalog=json.loads((DATA/'practice-bank-index.json').read_text())
    assert catalog['chapterCounts']['Biology|Biomolecules']==0
    assert catalog['chapterCounts']['Chemistry|Biomolecules']==98
    assert review['question_count']==179 and review['section_counts']==[62,50,67]
    assert review['independently_read_printed_key_cells']==179 and len(review['page_glyphs'])==18
    assert len(review['questions'])==179 and len(review['diagrams'])==20 and not review['production_verified']
    assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
    assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,179,179,20),(390,844,179,179,20)]
    assert sha((ROOT/'source-pdfs'/review['source_pdf']).read_bytes())==review['source_sha256']
    records={r['id']:r for r in review['questions']};assert len(records)==179
    figures={f['ref']:f['sha256'] for f in review['diagrams']};assert len(figures)==20
    ids=set();assignments=0
    for ex,name in enumerate(review['banks'],1):
        assert not (DATA/name).exists() and name not in catalog['files']
        bank=json.loads((DEST/'data'/name).read_text())
        assert bank['subject']=='Biology' and bank['chapter']=='Biomolecules' and bank['exercise']==f'ex{ex}'
        assert len(bank['questions'])==[62,50,67][ex-1]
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
    assert len(ids)==179 and assignments==20
    for ref,digest in figures.items():
        assert not (ROOT/'images'/ref).exists()
        raw=(DEST/'images'/ref).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
    for ref in figures:
        (ROOT/'images'/ref).parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(DEST/'images'/ref,ROOT/'images'/ref)
    for name in review['banks']:shutil.copyfile(DEST/'data'/name,DATA/name)
    review.update(status='LOCALLY PUBLISHED — production not verified',local_browser_viewports=[1280,390],
                  browser_preview_rendered_per_viewport=179,local_published=True)
    (DATA/'pdf-biology-biomolecules-source-review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
    manifest={'source_pdf':review['source_pdf'],'source_sha256':review['source_sha256'],
              'chapter_counts':{'Biology|Biomolecules':179},'bank_files':review['banks'],
              'total_questions':179,'ordered_choices':716,'printed_key_cells_independently_read':179,
              'figure_files':figures,'figure_assignments':20,'chapter_local_preview_passed':True,
              'source_review_file':'data/pdf-biology-biomolecules-source-review.json',
              'production_verified':False,
              'scope':'Only Biology Biomolecules; Ecology and held Environmental Issues not published here.'}
    (DATA/'pdf-biology-biomolecules-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Locally published 179 Biomolecules cards, 3 banks, 20 crops; production not verified')
if __name__=='__main__':main()
