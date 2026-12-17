#!/usr/bin/env python3
"""One-shot copy of source-reviewed Exercise I Q19–25; do not rerun."""
import hashlib,json,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data'
PREVIEW=ROOT/'.cache/new-physics-review/work-energy-ex1-kinetic'
NAME='physics-work-energy-and-power-allen-pdf-work-energy-ex1z02.json'
KEYS=[2,1,3,4,1,2,1];HELD=[8,18]+list(range(26,77))
CODES={19:'WE0086',20:'WE0018',21:'WE0019',22:'WE0020',23:'WE0021',24:'WE0022',25:'WE0023'}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
    audit=json.loads((PREVIEW/'source-audit.json').read_text());browser=json.loads((PREVIEW/'browser-audit.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    prior=json.loads((DATA/'pdf-work-energy-ex1-next-page-chapter-manifest.json').read_text())
    assert audit['status']=='UNPUBLISHED KINETIC-PAGE PREVIEW' and audit['source_sha256']==prior['source_sha256']
    assert sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']
    assert audit['printed_key_transcription']==KEYS and audit['held_numbers']==HELD
    assert audit['published_prior_ex1']==16 and audit['published_prior_II_III']==29 and audit['ex1_total']==76
    assert len(audit['questions'])==7 and audit['figures']==[]
    assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
    assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,52,7,0),(390,844,52,7,0)]
    assert index['chapterCounts']['Physics|Work, Energy and Power']==45 and NAME not in index['files']
    assert not (DATA/NAME).exists()
    bank=json.loads((PREVIEW/'data'/NAME).read_text())
    assert (bank['subject'],bank['chapter'],bank['exercise'],bank['exerciseLabel'])==('Physics','Work, Energy and Power','ex1','Exercise 1 (partial)')
    assert len(bank['questions'])==7
    for n,(q,r) in enumerate(zip(bank['questions'],audit['questions']),19):
        assert q['id']==q['qKey']==r['id']==f'physics-work-energy-pdf-ex1-q{n:03}'
        assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==(3 if n==19 else 4)
        assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==CODES[n]
        assert q['a']==r['printed_key']==KEYS[n-19] and q['acceptedCorrect']==[q['a']-1]
        assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and all(q['o'])
        assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
        assert q['img']==[] and q['optionImages']==[[],[],[],[]] and r['figure'] is None
        assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
    shutil.copyfile(PREVIEW/'data'/NAME,DATA/NAME)
    audit.update(status='LOCALLY PUBLISHED EXERCISE I Q19–25; Q8, Q18, Q26–76 held; production not verified',
                 local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=7)
    (DATA/'pdf-work-energy-ex1-kinetic-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
      'chapter_counts':{'Physics|Work, Energy and Power':52},'bank_files':[NAME],
      'previously_published_exercises':prior['previously_published_exercises']+prior['bank_files'],
      'new_questions':7,'new_ordered_choices':28,'printed_key_cells':7,
      'held_source_questions':{'exercise':'ex1','numbers':HELD,'count':53},
      'figure_files':{},'figure_assignments':0,'local_preview_passed':True,
      'source_review_file':'data/pdf-work-energy-ex1-kinetic-source-review.json',
      'production_verified':False,'scope':'Exercise I Q19–25 only. Q8, Q18 and Q26–76 held.'}
    (DATA/'pdf-work-energy-ex1-kinetic-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Locally published Work/Energy Exercise I Q19–25; Q8, Q18 and Q26–76 held')
if __name__=='__main__':main()
