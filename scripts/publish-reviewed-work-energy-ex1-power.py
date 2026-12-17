#!/usr/bin/env python3
"""One-shot publication of Q50–51/Q53–76 after unpublished Practice review. Do not rerun."""
from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data';IMAGES=ROOT/'images'
PREVIEW=ROOT/'.cache/new-physics-review/work-energy-ex1-power'
NAME='physics-work-energy-and-power-allen-pdf-work-energy-ex1z05.json'
KEYS={50:1,51:4,53:2,54:3,55:2,56:4,57:4,58:3,59:2,60:4,61:1,62:1,63:1,64:1,65:1,66:2,67:3,68:4,69:2,70:3,71:3,72:1,73:3,74:1,75:1,76:2}
HELD=[8,18,52]
def sha(raw):return hashlib.sha256(raw).hexdigest()
def page(n):return 7 if n<=59 else 8 if n<=73 else 9
def code(n):return 'WE0082' if n==76 else f'WE{n-2:04}'
def main():
    audit=json.loads((PREVIEW/'source-audit.json').read_text());browser=json.loads((PREVIEW/'browser-audit.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    prior=json.loads((DATA/'pdf-work-energy-ex1-conservative-chapter-manifest.json').read_text())
    assert audit['status']=='UNPUBLISHED WORK/POWER PREVIEW' and audit['source_sha256']==prior['source_sha256']
    assert sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']
    assert audit['printed_key_transcription']==list(KEYS.values()) and audit['held_numbers']==HELD
    assert audit['published_prior_ex1']==47 and audit['published_prior_II_III']==29 and audit['ex1_total']==76
    assert len(audit['questions'])==26 and len(audit['figures'])==4
    assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
    assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,102,26,4),(390,844,102,26,4)]
    assert index['chapterCounts']['Physics|Work, Energy and Power']==76 and NAME not in index['files']
    assert not (DATA/NAME).exists()
    bank=json.loads((PREVIEW/'data'/NAME).read_text())
    assert (bank['subject'],bank['chapter'],bank['exercise'],bank['exerciseLabel'])==('Physics','Work, Energy and Power','ex1','Exercise 1 (partial)')
    assert [q['no'] for q in bank['questions']]==list(KEYS)
    for (n,key),q,r in zip(KEYS.items(),bank['questions'],audit['questions']):
        assert q['id']==q['qKey']==r['id']==f'physics-work-energy-pdf-ex1-q{n:03}'
        assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==page(n)
        assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==code(n) and code(n) in q['note']
        assert q['a']==r['printed_key']==key and q['acceptedCorrect']==[key-1]
        assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and all(q['o'])
        assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
        assert q['img']==r['stem_figures'] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
        assert len(q['img'])==(1 if n in (53,60,67,75) else 0)
        assert r['nonsequential_printed_code_retained']==(n==76)
        assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
    refs={f['ref']:f['sha256'] for f in audit['figures']};assert len(refs)==4
    assert set(refs)==set(ref for q in bank['questions'] for ref in q['img']+sum(q['optionImages'],[]))
    for f in audit['figures']:
        assert f['pdf_page']==page(f['printed_number']) and f['slot']=='stem'
        assert f['visually_compared_with_print'] and f['excludes_neighbouring_options']
        raw=(PREVIEW/'images'/f['ref']).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
        target=IMAGES/f['ref'];assert not target.exists();target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(PREVIEW/'images'/f['ref'],target)
    shutil.copyfile(PREVIEW/'data'/NAME,DATA/NAME)
    audit.update(status='LOCALLY PUBLISHED EXERCISE I Q50–51/Q53–76; Q8, Q18, Q52 held; production not verified',
        local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=26)
    (DATA/'pdf-work-energy-ex1-power-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
      'chapter_counts':{'Physics|Work, Energy and Power':102},'bank_files':[NAME],
      'previously_published_exercises':prior['previously_published_exercises']+prior['bank_files'],
      'new_questions':26,'new_ordered_choices':104,'printed_key_cells':26,
      'held_source_questions':{'exercise':'ex1','numbers':HELD,'count':3},
      'figure_files':refs,'figure_assignments':4,'local_preview_passed':True,
      'source_review_file':'data/pdf-work-energy-ex1-power-source-review.json',
      'production_verified':False,'scope':'Exercise I Q50–51 and Q53–76 only. Q8, Q18, Q52 held.'}
    (DATA/'pdf-work-energy-ex1-power-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Locally published Work/Energy Exercise I Q50–51/Q53–76 with four complete crops; Q8, Q18, Q52 held')
if __name__=='__main__':main()
