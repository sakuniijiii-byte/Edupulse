#!/usr/bin/env python3
"""One-shot publisher for reviewed Exercise II Q1–10/Q12–13; never rerun."""
from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data';OUT=ROOT/'.cache/new-physics-review/gravitation-ex2-early-preview'
BANK='physics-gravitation-allen-pdf-gravitation-ex2z00.json'
NUMBERS=list(range(1,11))+[12,13];KEYS=[3,1,1,1,2,1,2,4,4,3,4,2]
CODES=['GR0109','GR0110','GR0111','GR0112','GR0113','GR0115','GR0116','GR0117','GR0118','GR0120','GR0123','GR0124']
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 audit=json.loads((OUT/'source-audit.json').read_text());browser=json.loads((OUT/'browser-audit.json').read_text())
 prior=json.loads((DATA/'pdf-gravitation-ex2-late-chapter-manifest.json').read_text());idx=json.loads((DATA/'practice-bank-index.json').read_text())
 assert audit['status']=='UNPUBLISHED GRAVITATION EXERCISE II Q1–10/Q12–13 PREVIEW'
 assert sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']==prior['source_sha256']
 assert audit['printed_key_transcription']==KEYS and audit['printed_codes_in_question_order']==CODES
 assert audit['held_source_questions']=={'ex1':list(range(1,101)),'ex2':[11,25]}
 assert audit['q11_hold_reason'].startswith('Printed key (4)')
 assert audit['prior_ex2_late_cards']==16 and audit['prior_ex3_cards']==9 and not audit['production_verified']
 assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
 assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,37,12,9),(390,844,37,12,9)]
 assert idx['chapterCounts']['Physics|Gravitation']==25 and BANK not in idx['files'] and not (DATA/BANK).exists()
 bank=json.loads((OUT/'data'/BANK).read_text());qs=bank['questions'];reviews=audit['questions']
 assert len(qs)==len(reviews)==12 and (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex2',audit['source_pdf'])
 assert len(audit['figures'])==9 and len({f['ref'] for f in audit['figures']})==9
 assert {f['printed_number'] for f in audit['figures']}=={2,8,13}
 for n,key,code,q,r in zip(NUMBERS,KEYS,CODES,qs,reviews):
  page=14 if n<=8 else 15
  assert q['id']==q['qKey']==r['id']==f'physics-gravitation-pdf-ex2-q{n:03}'
  assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==page
  assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==code and code in q['note']
  assert q['a']==r['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4
  assert [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert q['img']==r['stem_figures']==(['pdf-figures/physics-gravitation-ex2-q013.png'] if n==13 else [])
  assert q['optionImages']==r['ordered_option_figures']
  assert [len(x) for x in q['optionImages']]==([1,1,1,1] if n in (2,8) else [0,0,0,0])
  assert (all(not x for x in q['o']) if n in (2,8) else all(q['o']))
  assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
 for f in audit['figures']:
  assert f['ref'].startswith('pdf-figures/physics-gravitation-ex2-q0') and f['pdf_page'] in (14,15)
  assert f['slot']==('stem' if f['printed_number']==13 else 'option')
  assert f['visually_compared_with_print'] and f['excludes_neighbouring_questions']
  raw=(OUT/'images'/f['ref']).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
  target=ROOT/'images'/f['ref'];assert not target.exists();target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(OUT/'images'/f['ref'],target)
 shutil.copyfile(OUT/'data'/BANK,DATA/BANK)
 audit.update(status='LOCALLY PUBLISHED GRAVITATION II Q1–10/Q12–13; EX1 AND II Q11/Q25 HELD; PRODUCTION NOT VERIFIED',
              local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=12)
 (DATA/'pdf-gravitation-ex2-early-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
  'chapter_counts':{'Physics|Gravitation':37},'bank_files':[BANK],
  'previously_published_exercises':prior['previously_published_exercises']+prior['bank_files'],
  'new_questions':12,'new_ordered_choices':48,'printed_key_cells':12,
  'held_source_questions':{'ex1':{'numbers':list(range(1,101)),'count':100},'ex2':{'numbers':[11,25],'count':2}},
  'figure_files':{f['ref']:f['sha256'] for f in audit['figures']},'figure_assignments':9,
  'local_preview_passed':True,'source_review_file':'data/pdf-gravitation-ex2-early-source-review.json',
  'production_verified':False,'scope':'Exercise II Q1–10/Q12–13 only; Q11/Q25 and Exercise I held.'}
 (DATA/'pdf-gravitation-ex2-early-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 print('Locally published Gravitation II Q1–10/Q12–13, 12 cards, nine plots; Q11/Q25 held')
if __name__=='__main__':main()
