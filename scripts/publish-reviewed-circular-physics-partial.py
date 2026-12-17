#!/usr/bin/env python3
"""One-shot publisher of reviewed Circular Motion Exercises II/III; hold I.

Do not rerun after banks exist. The ignored source PDF and unpublished browser
preview must be present and pass the gates below.
"""
import hashlib,json,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PREVIEW=ROOT/'.cache/new-physics-review/circular-partial-preview'
DATA=ROOT/'data'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
    audit=json.loads((PREVIEW/'source-audit.json').read_text())
    browser=json.loads((PREVIEW/'browser-audit.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    assert audit['status']=='UNPUBLISHED PARTIAL SOURCE-PAGE PREVIEW'
    assert audit['section_counts']=={'ex1_held':64,'ex2_preview':17,'ex3_preview':8}
    assert audit['held_exercise']=='ex1' and audit['held_count']==64
    assert len(audit['questions'])==25 and len(audit['page_glyphs'])==13
    assert audit['independently_read_printed_key_cells']==89 and len(audit['figures'])==4
    assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
    assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,25,25,4),(390,844,25,25,4)]
    assert index['chapterCounts']['Physics|Motion in a Plane']==0
    assert sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']
    refs={f['ref']:f['sha256'] for f in audit['figures']};assert len(refs)==4
    rows={r['id']:r for r in audit['questions']};assert len(rows)==25
    seen=set();used=0
    for ex,filename in zip((2,3),audit['banks']):
        assert filename==f'physics-motion-in-a-plane-allen-pdf-circular-ex{ex}.json'
        assert filename not in index['files'] and not (DATA/filename).exists()
        bank=json.loads((PREVIEW/'data'/filename).read_text())
        assert (bank['subject'],bank['chapter'],bank['exercise'])==('Physics','Motion in a Plane',f'ex{ex}')
        assert len(bank['questions'])==audit['section_counts'][f'ex{ex}_preview']
        for n,q in enumerate(bank['questions'],1):
            r=rows[q['id']];assert q['id']==q['qKey'] and q['id'] not in seen;seen.add(q['id'])
            assert q['no']==r['printed_number']==n and q['section']==r['exercise']==f'ex{ex}'
            assert q['sourcePage']==r['pdf_page'] and q['sourcePdf']==audit['source_pdf']
            assert q['a']==r['printed_key']==audit['printed_keys'][str(ex)][n-1]
            assert q['acceptedCorrect']==[q['a']-1] and len(q['o'])==4 and all(q['o'])
            assert sha(q['q'].encode())==r['stem_sha256']
            assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
            assert q['img']==([r['figure']['ref']] if r['figure'] else [])
            assert q['optionImages']==[[],[],[],[]] and q['lockOrder'] and not q['pdfReviewComplete']
            used+=len(q['img'])
    assert len(seen)==25 and used==4
    for ref,digest in refs.items():
        raw=(PREVIEW/'images'/ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
        assert not (ROOT/'images'/ref).exists()
    for ref in refs:
        dst=ROOT/'images'/ref;dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(PREVIEW/'images'/ref,dst)
    for filename in audit['banks']:shutil.copyfile(PREVIEW/'data'/filename,DATA/filename)
    audit.update(status='LOCALLY PUBLISHED PARTIAL EXERCISES II/III — Exercise I held; production not verified',
                 local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=25)
    (DATA/'pdf-circular-physics-partial-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
       'chapter_counts':{'Physics|Motion in a Plane':25},'bank_files':audit['banks'],
       'total_questions':25,'ordered_choices':100,'printed_key_cells_for_published_questions':25,
       'printed_key_cells_independently_read_in_pdf':89,
       'held_source_questions':{'exercise':'ex1','count':64,'reason':'formula, vector, figure and ordered-choice review remains incomplete'},
       'figure_files':refs,'figure_assignments':4,'local_preview_passed':True,
       'source_review_file':'data/pdf-circular-physics-partial-source-review.json',
       'production_verified':False,'scope':'Circular Motion Exercises II and III only. Exercise I is not a published bank.'}
    (DATA/'pdf-circular-physics-partial-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Locally published 25 Circular Motion / Motion in a Plane cards and 4 crops; 64 Exercise I questions held')
if __name__=='__main__':main()
