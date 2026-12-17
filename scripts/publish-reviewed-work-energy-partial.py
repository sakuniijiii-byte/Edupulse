#!/usr/bin/env python3
"""One-shot publisher of Work/Energy/Power Exercises II/III, not Exercise I.

Do not rerun once the two banks exist. The ignored source and local preview
are required, and this script fails closed on any ledger/browser mismatch.
"""
import hashlib,json,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PREVIEW=ROOT/'.cache/new-physics-review/work-energy-partial-preview'
DATA=ROOT/'data'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
    audit=json.loads((PREVIEW/'source-audit.json').read_text())
    browser=json.loads((PREVIEW/'browser-audit.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    assert audit['status']=='UNPUBLISHED SOURCE-PAGE PREVIEW'
    assert audit['section_counts']=={'ex1_held':76,'ex2_preview':16,'ex3_preview':13}
    assert audit['printed_key_cells_for_preview']==29 and len(audit['questions'])==29 and len(audit['page_text'])==14
    assert audit['held_exercise']=='ex1' and audit['held_count']==76
    assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
    assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,29,29,5),(390,844,29,29,5)]
    assert index['chapterCounts']['Physics|Work, Energy and Power']==0
    assert sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']
    refs={f['ref']:f['sha256'] for f in audit['figures']};assert len(refs)==5
    rows={r['id']:r for r in audit['questions']};assert len(rows)==29
    seen=set();used=0
    for ex,filename in zip((2,3),audit['banks']):
        assert filename==f'physics-work-energy-and-power-allen-pdf-work-energy-ex{ex}.json'
        assert filename not in index['files'] and not (DATA/filename).exists()
        bank=json.loads((PREVIEW/'data'/filename).read_text())
        assert (bank['subject'],bank['chapter'],bank['exercise'])==('Physics','Work, Energy and Power',f'ex{ex}')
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
    assert len(seen)==29 and used==5 and all(r['transcribed_from_print'] for r in rows.values())
    assert all(f['visually_compared_with_print'] and f['ocr_text'] for f in audit['figures'])
    for ref,digest in refs.items():
        raw=(PREVIEW/'images'/ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
        assert not (ROOT/'images'/ref).exists()
    for ref in refs:
        dst=ROOT/'images'/ref;dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(PREVIEW/'images'/ref,dst)
    for filename in audit['banks']:shutil.copyfile(PREVIEW/'data'/filename,DATA/filename)
    audit.update(status='LOCALLY PUBLISHED PARTIAL EXERCISES II/III — Exercise I held; production not verified',
                 local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=29)
    (DATA/'pdf-work-energy-partial-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
       'chapter_counts':{'Physics|Work, Energy and Power':29},'bank_files':audit['banks'],
       'total_questions':29,'ordered_choices':116,'printed_key_cells_for_published_questions':29,
       'held_source_questions':{'exercise':'ex1','count':76,'reason':'formula, vector, figure and ordered-choice source review pending'},
       'figure_files':refs,'figure_assignments':5,'local_preview_passed':True,
       'source_review_file':'data/pdf-work-energy-partial-source-review.json',
       'production_verified':False,'scope':'Work, Energy and Power Exercises II and III only. Exercise I is not a published bank.'}
    (DATA/'pdf-work-energy-partial-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Locally published 29 Work/Energy cards and 5 crops; 76 Exercise I questions held')
if __name__=='__main__':main()
