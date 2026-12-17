#!/usr/bin/env python3
"""One-shot publisher for Work/Energy Exercise I Q9–17; Q8 remains held."""
import hashlib,json,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data'
PREVIEW=ROOT/'.cache/new-physics-review/work-energy-ex1-next-page'
NAME='physics-work-energy-and-power-allen-pdf-work-energy-ex1z01.json'
KEYS=[3,2,3,4,3,2,1,4,4]
HELD=[8]+list(range(18,77))
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
    audit=json.loads((PREVIEW/'source-audit.json').read_text());browser=json.loads((PREVIEW/'browser-audit.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    first=json.loads((DATA/'pdf-work-energy-ex1-first-page-chapter-manifest.json').read_text())
    older=json.loads((DATA/'pdf-work-energy-partial-chapter-manifest.json').read_text())
    assert audit['status']=='UNPUBLISHED NEXT-PAGE PREVIEW' and audit['source_sha256']==first['source_sha256']==older['source_sha256']
    assert sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']
    assert audit['printed_key_transcription']==KEYS and audit['held_numbers']==HELD
    assert audit['published_prior_ex1']==7 and audit['published_prior_II_III']==29 and audit['ex1_total']==76
    assert len(audit['questions'])==9 and len(audit['figures'])==2
    assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
    assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,45,9,2),(390,844,45,9,2)]
    assert index['chapterCounts']['Physics|Work, Energy and Power']==36 and NAME not in index['files']
    assert not (DATA/NAME).exists()
    bank=json.loads((PREVIEW/'data'/NAME).read_text())
    assert (bank['subject'],bank['chapter'],bank['exercise'])==('Physics','Work, Energy and Power','ex1')
    assert len(bank['questions'])==9 and bank['exerciseLabel']=='Exercise 1 (partial)'
    assert json.loads((DATA/first['bank_files'][0]).read_text())['exerciseLabel']==bank['exerciseLabel']
    figures={f['ref']:f['sha256'] for f in audit['figures']};assert len(figures)==2
    used=[]
    for n,(q,r) in enumerate(zip(bank['questions'],audit['questions']),9):
        assert q['id']==q['qKey']==r['id']==f'physics-work-energy-pdf-ex1-q{n:03}'
        assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==(2 if n==9 else 3)
        assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==f'WE{n:04}'
        assert q['a']==r['printed_key']==KEYS[n-9] and q['acceptedCorrect']==[q['a']-1]
        assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and all(q['o'])
        assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
        assert q['img']==([r['figure']['ref']] if r['figure'] else []) and q['optionImages']==[[],[],[],[]]
        assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
        used+=q['img']
    assert len(used)==2 and set(used)==set(figures)
    for figure in audit['figures']:
        ref=figure['ref'];assert figure['pdf_page']==3 and figure['slot']=='stem'
        assert figure['visually_compared_with_print'] and figure['excludes_neighbouring_options']
        raw=(PREVIEW/'images'/ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==figures[ref]
        assert not (ROOT/'images'/ref).exists()
    for ref in figures:shutil.copyfile(PREVIEW/'images'/ref,ROOT/'images'/ref)
    shutil.copyfile(PREVIEW/'data'/NAME,DATA/NAME)
    audit.update(status='LOCALLY PUBLISHED EXERCISE I Q9–17; Q8, Q18–76 held; production not verified',
                 local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=9)
    (DATA/'pdf-work-energy-ex1-next-page-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
      'chapter_counts':{'Physics|Work, Energy and Power':45},'bank_files':[NAME],
      'previously_published_exercises':older['bank_files']+first['bank_files'],
      'new_questions':9,'new_ordered_choices':36,'printed_key_cells':9,
      'held_source_questions':{'exercise':'ex1','numbers':HELD,'count':60},
      'figure_files':figures,'figure_assignments':2,'local_preview_passed':True,
      'source_review_file':'data/pdf-work-energy-ex1-next-page-source-review.json',
      'production_verified':False,'scope':'Exercise I Q9–17 only. Q8 and Q18–76 held.'}
    (DATA/'pdf-work-energy-ex1-next-page-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Locally published Work/Energy Exercise I Q9–17 with two crops; Q8 and Q18–76 held')
if __name__=='__main__':main()
