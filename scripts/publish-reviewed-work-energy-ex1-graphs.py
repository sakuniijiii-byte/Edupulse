#!/usr/bin/env python3
"""One-shot publication of source/Practice-reviewed Exercise I Q26–35. Do not rerun."""
from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data';IMAGES=ROOT/'images'
PREVIEW=ROOT/'.cache/new-physics-review/work-energy-ex1-graphs'
NAME='physics-work-energy-and-power-allen-pdf-work-energy-ex1z03.json'
KEYS=[3,1,2,3,4,2,2,2,1,1];HELD=[8,18]+list(range(36,77))
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
    audit=json.loads((PREVIEW/'source-audit.json').read_text());browser=json.loads((PREVIEW/'browser-audit.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    prior=json.loads((DATA/'pdf-work-energy-ex1-kinetic-chapter-manifest.json').read_text())
    assert audit['status']=='UNPUBLISHED GRAPH-PAGE PREVIEW' and audit['source_sha256']==prior['source_sha256']
    assert sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']
    assert audit['printed_key_transcription']==KEYS and audit['held_numbers']==HELD
    assert audit['published_prior_ex1']==23 and audit['published_prior_II_III']==29 and audit['ex1_total']==76
    assert len(audit['questions'])==10 and len(audit['figures'])==9
    assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
    assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,62,10,9),(390,844,62,10,9)]
    assert index['chapterCounts']['Physics|Work, Energy and Power']==52 and NAME not in index['files']
    assert not (DATA/NAME).exists()
    bank=json.loads((PREVIEW/'data'/NAME).read_text())
    assert (bank['subject'],bank['chapter'],bank['exercise'],bank['exerciseLabel'])==('Physics','Work, Energy and Power','ex1','Exercise 1 (partial)')
    assert len(bank['questions'])==10
    for n,(q,r) in enumerate(zip(bank['questions'],audit['questions']),26):
        assert q['id']==q['qKey']==r['id']==f'physics-work-energy-pdf-ex1-q{n:03}'
        assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==(4 if n<=28 else 5)
        assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==f'WE{n-2:04}'
        assert q['a']==r['printed_key']==KEYS[n-26] and q['acceptedCorrect']==[q['a']-1]
        assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and all(q['o'])
        assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
        assert q['img']==r['stem_figures'] and q['optionImages']==r['ordered_option_figures']
        assert len(q['img'])==(1 if n==28 else 0) and [len(v) for v in q['optionImages']]==([1]*4 if n in (26,27) else [0]*4)
        assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
    refs={f['ref']:f['sha256'] for f in audit['figures']};assert len(refs)==9
    assert set(refs)==set(ref for q in bank['questions'] for ref in q['img']+sum(q['optionImages'],[]))
    for f in audit['figures']:
        assert f['pdf_page']==4 and f['visually_compared_with_print'] and f['excludes_neighbouring_options']
        assert f['slot']==('stem' if f['printed_number']==28 else f'option_{int(f["ref"][-5])}')
        raw=(PREVIEW/'images'/f['ref']).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
        target=IMAGES/f['ref'];assert not target.exists();target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(PREVIEW/'images'/f['ref'],target)
    shutil.copyfile(PREVIEW/'data'/NAME,DATA/NAME)
    audit.update(status='LOCALLY PUBLISHED EXERCISE I Q26–35; Q8, Q18, Q36–76 held; production not verified',
        local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=10)
    (DATA/'pdf-work-energy-ex1-graphs-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
      'chapter_counts':{'Physics|Work, Energy and Power':62},'bank_files':[NAME],
      'previously_published_exercises':prior['previously_published_exercises']+prior['bank_files'],
      'new_questions':10,'new_ordered_choices':40,'printed_key_cells':10,
      'held_source_questions':{'exercise':'ex1','numbers':HELD,'count':43},
      'figure_files':refs,'figure_assignments':9,'local_preview_passed':True,
      'source_review_file':'data/pdf-work-energy-ex1-graphs-source-review.json',
      'production_verified':False,'scope':'Exercise I Q26–35 only. Q8, Q18, Q36–76 held.'}
    (DATA/'pdf-work-energy-ex1-graphs-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Locally published Work/Energy Exercise I Q26–35 with nine graph crops; Q8, Q18, Q36–76 held')
if __name__=='__main__':main()
