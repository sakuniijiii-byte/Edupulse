#!/usr/bin/env python3
"""One-shot publisher for source-checked Exercise I Q1–7. Never rerun after release."""
import hashlib,json,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PREVIEW=ROOT/'.cache/new-physics-review/work-energy-ex1-first-page'
DATA=ROOT/'data'
NAME='physics-work-energy-and-power-allen-pdf-work-energy-ex1.json'
REF='pdf-figures/physics-work-energy-ex1-q007.png'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
    audit=json.loads((PREVIEW/'source-audit.json').read_text())
    browser=json.loads((PREVIEW/'browser-audit.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    prior=json.loads((DATA/'pdf-work-energy-partial-chapter-manifest.json').read_text())
    assert audit['status']=='UNPUBLISHED FIRST-PAGE PREVIEW'
    assert audit['source_sha256']==prior['source_sha256'] and sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']
    assert (audit['ex1_total'],audit['ex1_preview'],audit['published_prior_II_III'])==(76,7,29)
    assert audit['held_numbers']==list(range(8,77))
    assert (audit['pdf_page_question'],audit['pdf_page_printed_key'])==(2,9)
    assert audit['printed_key_transcription']==[1,2,3,4,1,3,2]
    assert len(audit['questions'])==7 and len(audit['figures'])==1
    assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
    assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,36,7,1),(390,844,36,7,1)]
    assert index['chapterCounts']['Physics|Work, Energy and Power']==29 and NAME not in index['files']
    assert not (DATA/NAME).exists() and not (ROOT/'images'/REF).exists()
    bank=json.loads((PREVIEW/'data'/NAME).read_text())
    assert (bank['subject'],bank['chapter'],bank['exercise'])==('Physics','Work, Energy and Power','ex1')
    assert len(bank['questions'])==7
    for n,(q,r) in enumerate(zip(bank['questions'],audit['questions']),1):
        assert q['id']==q['qKey']==r['id']==f'physics-work-energy-pdf-ex1-q{n:03}'
        assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==2
        assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==f'WE{n:04}'
        assert q['a']==r['printed_key']==audit['printed_key_transcription'][n-1] and q['acceptedCorrect']==[q['a']-1]
        assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4
        assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
        assert q['img']==([REF] if n==7 else []) and q['optionImages']==[[],[],[],[]]
        assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
    figure=audit['figures'][0]
    assert figure==audit['questions'][6]['figure'] and figure['ref']==REF
    assert figure['visually_compared_with_print'] and figure['excludes_neighbouring_options']
    raw=(PREVIEW/'images'/REF).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==figure['sha256']
    shutil.copyfile(PREVIEW/'images'/REF,ROOT/'images'/REF)
    shutil.copyfile(PREVIEW/'data'/NAME,DATA/NAME)
    audit.update(status='LOCALLY PUBLISHED EXERCISE I Q1–7; Q8–76 held; production not verified',
                 local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=7)
    (DATA/'pdf-work-energy-ex1-first-page-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
      'chapter_counts':{'Physics|Work, Energy and Power':36},'bank_files':[NAME],
      'previously_published_exercises':prior['bank_files'],'new_questions':7,
      'new_ordered_choices':28,'printed_key_cells':7,'held_source_questions':{'exercise':'ex1','numbers':audit['held_numbers'],'count':69},
      'figure_files':{REF:figure['sha256']},'figure_assignments':1,'local_preview_passed':True,
      'source_review_file':'data/pdf-work-energy-ex1-first-page-source-review.json',
      'production_verified':False,'scope':'Exercise I Q1–7 only. Q8–76 are held.'}
    (DATA/'pdf-work-energy-ex1-first-page-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Locally published Work/Energy Exercise I Q1–7 with one crop; Q8–76 held')
if __name__=='__main__':main()
