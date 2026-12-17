#!/usr/bin/env python3
"""One-shot publication of locally reviewed Microbes banks after preview gates.

Never rerun after banks exist. The other four PDFs and held Ecology questions
remain outside this release. Publishing here is not production verification.
"""
import hashlib
import json
import shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/five-biology-review/microbes-preview'
DATA=ROOT/'data'

def sha(b):return hashlib.sha256(b).hexdigest()

def main():
    source=json.loads((DEST/'source-audit.json').read_text())
    browser=json.loads((DEST/'browser-audit.json').read_text())
    original=json.loads((DATA/'practice-bank-index.json').read_text())
    assert original['chapterCounts']['Biology|Microbes in Human Welfare']==0
    assert source['question_count']==102 and source['section_counts']==[46,34,22]
    assert source['independently_read_printed_key_cells']==102 and len(source['page_glyphs'])==13
    assert len(source['questions'])==102 and len(source['diagrams'])==10
    assert source['production_verified'] is False and source['all_math_proofread'] is False
    assert browser['errors']==[] and [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures'])
      for v in browser['viewports']]==[(1280,900,102,102,10),(390,844,102,102,10)]
    assert browser['status'].startswith('UNPUBLISHED')
    assert sha((ROOT/'source-pdfs'/source['source_pdf']).read_bytes())==source['source_sha256']
    banks=source['banks'];assert len(banks)==3
    refs={x['ref']:x for x in source['diagrams']};assert len(refs)==10
    review={x['id']:x for x in source['questions']};assert len(review)==102
    ids=set();assignments=0
    for ex,name in enumerate(banks,1):
        path=DEST/'data'/name
        assert not (DATA/name).exists(),name
        assert name not in original['files']
        bank=json.loads(path.read_text())
        assert bank['chapter']=='Microbes in Human Welfare' and bank['exercise']==f'ex{ex}'
        assert len(bank['questions'])==[46,34,22][ex-1]
        for q in bank['questions']:
            r=review[q['id']];assert q['qKey']==q['id'] and q['id'] not in ids
            ids.add(q['id']);assert q['no']==r['printed_number'] and q['sourcePage']==r['pdf_page']
            assert q['sourcePdf']==source['source_pdf'] and q['section']==r['exercise']
            assert sha(q['q'].encode())==r['stem_sha256']
            assert [sha(c.encode()) for c in q['o']]==r['ordered_choices_sha256'] and len(q['o'])==4 and all(q['o'])
            assert q['a']==r['key_from_rendered_grid'] and q['acceptedCorrect']==[q['a']-1]
            assert q['img']==([r['table_crop']['ref']] if r['table_crop'] else [])
            assert q['lockOrder'] is True and q['optionImages']==[[],[],[],[]]
            assignments+=len(q['img'])
    assert len(ids)==102 and assignments==10
    for ref,details in refs.items():
        target=ROOT/'images'/ref
        assert not target.exists(),ref
        data=(DEST/'images'/ref).read_bytes()
        assert data.startswith(b'\x89PNG\r\n\x1a\n') and sha(data)==details['sha256']
    for ref in refs:
        target=ROOT/'images'/ref;target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(DEST/'images'/ref,target)
    for name in banks:shutil.copyfile(DEST/'data'/name,DATA/name)
    source['status']='LOCALLY PUBLISHED — production not verified'
    source['local_browser_viewports']=[1280,390]
    source['browser_preview_rendered_per_viewport']=102
    source['local_published']=True
    (DATA/'pdf-microbes-biology-source-review.json').write_text(json.dumps(source,ensure_ascii=False,indent=2)+'\n')
    manifest={'source_pdf':source['source_pdf'],'source_sha256':source['source_sha256'],
              'chapter_counts':{'Biology|Microbes in Human Welfare':102},
              'bank_files':banks,'total_questions':102,'ordered_choices':408,
              'printed_key_cells_independently_read':102,
              'figure_files':{r:x['sha256'] for r,x in refs.items()},
              'figure_assignments':10,'chapter_local_preview_passed':True,
              'source_review_file':'data/pdf-microbes-biology-source-review.json',
              'production_verified':False,
              'scope':'Only Microbes in Human Welfare; four other newly attached Biology PDFs and held Environmental Issues questions are not published by this release.'}
    (DATA/'pdf-microbes-biology-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Published locally: 102 Microbes Biology cards, 3 banks, 10 source table PNGs; regenerate catalog and test deployed domain separately')
if __name__=='__main__': main()
