#!/usr/bin/env python3
"""One-shot local publisher for source-checked Evolution. Do NOT rerun."""
import hashlib
import json
import shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/five-biology-review/evolution-preview'
DATA=ROOT/'data'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
    review=json.loads((DEST/'source-audit.json').read_text())
    browser=json.loads((DEST/'browser-audit.json').read_text())
    catalog=json.loads((DATA/'practice-bank-index.json').read_text())
    assert catalog['chapterCounts']['Biology|Evolution']==0
    assert review['question_count']==255 and review['section_counts']==[100,42,113]
    assert review['independently_read_printed_key_cells']==255 and len(review['page_glyphs'])==28
    assert len(review['questions'])==255 and len(review['diagrams'])==4 and not review['production_verified']
    assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
    assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,255,255,4),(390,844,255,255,4)]
    assert sha((ROOT/'source-pdfs'/review['source_pdf']).read_bytes())==review['source_sha256']
    records={r['id']:r for r in review['questions']};assert len(records)==255
    figures={f['ref']:f['sha256'] for f in review['diagrams']};assert len(figures)==4
    ids=set();assignments=0
    for ex,name in enumerate(review['banks'],1):
        assert not (DATA/name).exists() and name not in catalog['files']
        bank=json.loads((DEST/'data'/name).read_text())
        assert bank['subject']=='Biology' and bank['chapter']=='Evolution' and bank['exercise']==f'ex{ex}'
        assert len(bank['questions'])==[100,42,113][ex-1]
        for n,q in enumerate(bank['questions'],1):
            r=records[q['id']];assert q['id'] not in ids and q['id']==q['qKey'];ids.add(q['id'])
            assert q['no']==r['printed_number']==n and q['section']==r['exercise']==f'ex{ex}'
            assert q['sourcePage']==r['pdf_page'] and q['sourcePdf']==review['source_pdf']
            assert sha(q['q'].encode())==r['stem_sha256']
            assert len(q['o'])==4 and all(q['o']) and [sha(v.encode()) for v in q['o']]==r['ordered_choices_sha256']
            assert q['a']==r['key_from_rendered_grid'] and q['acceptedCorrect']==[q['a']-1]
            assert q['img']==[x['ref'] for x in ([r['figure']] if r['figure'] else [])] and q['optionImages']==[[],[],[],[]]
            assert q['lockOrder'] and not q['pdfReviewComplete']
            assignments+=len(q['img'])
    assert len(ids)==255 and assignments==4
    for ref,digest in figures.items():
        assert not (ROOT/'images'/ref).exists()
        raw=(DEST/'images'/ref).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
    for ref in figures:
        (ROOT/'images'/ref).parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(DEST/'images'/ref,ROOT/'images'/ref)
    for name in review['banks']:shutil.copyfile(DEST/'data'/name,DATA/name)
    review.update(status='LOCALLY PUBLISHED — production not verified',local_browser_viewports=[1280,390],
                  browser_preview_rendered_per_viewport=255,local_published=True)
    (DATA/'pdf-evolution-biology-source-review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
    manifest={'source_pdf':review['source_pdf'],'source_sha256':review['source_sha256'],
              'chapter_counts':{'Biology|Evolution':255},'bank_files':review['banks'],
              'total_questions':255,'ordered_choices':1020,'printed_key_cells_independently_read':255,
              'figure_files':figures,'figure_assignments':4,'chapter_local_preview_passed':True,
              'source_review_file':'data/pdf-evolution-biology-source-review.json',
              'production_verified':False,
              'scope':'Only Biology Evolution. Ecology and Biology Biomolecules and held Environmental Issues not published here.'}
    (DATA/'pdf-evolution-biology-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Locally published 255 Evolution cards, 3 banks, 4 crops; production not verified')
if __name__=='__main__':main()
