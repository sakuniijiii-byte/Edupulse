#!/usr/bin/env python3
"""One-shot Exercise II Q14–24/Q26–30 publisher; never rerun."""
from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data'
OUT=ROOT/'.cache/new-physics-review/gravitation-ex2-late-preview'
BANK='physics-gravitation-allen-pdf-gravitation-ex2z01.json'
NUMBERS=list(range(14,25))+list(range(26,31))
KEYS=[4,3,1,2,3,2,4,4,2,1,3,3,2,1,4,3]
CODES=['GR0159','GR0160','GR0161','GR0162','GR0163','GR0164','GR0165','GR0166','GR0167','GR0168','GR0169','GR0171','GR0172','GR0173','GR0174','GR0175']
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 audit=json.loads((OUT/'source-audit.json').read_text());browser=json.loads((OUT/'browser-audit.json').read_text())
 prior=json.loads((DATA/'pdf-gravitation-ex3-chapter-manifest.json').read_text());idx=json.loads((DATA/'practice-bank-index.json').read_text())
 assert audit['status'].startswith('UNPUBLISHED GRAVITATION EXERCISE II') and audit['source_sha256']==prior['source_sha256']
 assert sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']
 assert audit['printed_key_selected_in_question_order']==KEYS and audit['printed_codes_selected_in_question_order']==CODES
 assert audit['held_source_questions']=={'ex1':list(range(1,101)),'ex2':list(range(1,14))+[25]}
 assert audit['q25_hold_reason'].startswith('At t=4T/7') and audit['printed_key_entire_exercise_II'][24]==3
 assert audit['prior_ex3_cards']==9 and not audit['figures'] and not audit['production_verified']
 assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
 assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,25,16,0),(390,844,25,16,0)]
 assert idx['chapterCounts']['Physics|Gravitation']==9 and BANK not in idx['files'] and not (DATA/BANK).exists()
 bank=json.loads((OUT/'data'/BANK).read_text());qs=bank['questions'];reviews=audit['questions']
 assert len(qs)==len(reviews)==16 and (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex2',audit['source_pdf'])
 for n,key,code,q,r in zip(NUMBERS,KEYS,CODES,qs,reviews):
  page=15 if n<=17 else 16 if n<=27 else 17
  assert q['id']==q['qKey']==r['id']==f'physics-gravitation-pdf-ex2-q{n:03}'
  assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==page
  assert r['publisher_code']==code and code in q['note'] and q['sourcePdf']==audit['source_pdf']
  assert q['a']==r['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4
  assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
 shutil.copyfile(OUT/'data'/BANK,DATA/BANK)
 audit.update(status='LOCALLY PUBLISHED GRAVITATION II Q14–24/Q26–30; EX1, II Q1–13 AND Q25 HELD; PRODUCTION NOT VERIFIED',
              local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=16)
 (DATA/'pdf-gravitation-ex2-late-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],'chapter_counts':{'Physics|Gravitation':25},
  'bank_files':[BANK],'previously_published_exercises':prior['bank_files'],'new_questions':16,'new_ordered_choices':64,
  'printed_key_cells':16,'held_source_questions':{'ex1':{'numbers':list(range(1,101)),'count':100},
  'ex2':{'numbers':list(range(1,14))+[25],'count':14}},'figure_files':{},'figure_assignments':0,
  'local_preview_passed':True,'source_review_file':'data/pdf-gravitation-ex2-late-source-review.json',
  'production_verified':False,'scope':'Exercise II Q14–24/Q26–30 only; Q1–13/Q25 and Exercise I held.'}
 (DATA/'pdf-gravitation-ex2-late-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 print('Locally published Gravitation Exercise II Q14–24/Q26–30: 16 cards; Q25 held')
if __name__=='__main__':main()
