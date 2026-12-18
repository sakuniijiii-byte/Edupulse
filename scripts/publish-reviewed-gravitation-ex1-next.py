#!/usr/bin/env python3
"""One-shot publisher for printed Gravitation Exercise I Q13–25; never rerun."""
from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data';OUT=ROOT/'.cache/new-physics-review/gravitation-ex1-next-preview'
BANK='physics-gravitation-allen-pdf-gravitation-ex1z01.json';NUMBERS=list(range(13,26));KEYS=[2,4,4,2,3,3,4,3,3,2,4,3,2]
CODES=[f'GR{n:04}' for n in NUMBERS]
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 audit=json.loads((OUT/'source-audit.json').read_text());browser=json.loads((OUT/'browser-audit.json').read_text())
 prior=json.loads((DATA/'pdf-gravitation-ex1-first-chapter-manifest.json').read_text());idx=json.loads((DATA/'practice-bank-index.json').read_text())
 assert audit['status']=='UNPUBLISHED GRAVITATION EXERCISE I Q13–25 PREVIEW'
 assert sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']==prior['source_sha256']
 assert audit['printed_key_transcription']==KEYS and audit['printed_codes_in_question_order']==CODES
 assert audit['held_source_questions']=={'ex1':[1,11,12]+list(range(26,101)),'ex2':[11,25]}
 assert audit['first_page_cards']==9 and audit['prior_ex2_cards']==28 and audit['prior_ex3_cards']==9
 assert not audit['production_verified'] and audit['figures']==[]
 assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
 assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,59,13,0),(390,844,59,13,0)]
 assert idx['chapterCounts']['Physics|Gravitation']==46 and BANK not in idx['files'] and not (DATA/BANK).exists()
 bank=json.loads((OUT/'data'/BANK).read_text());qs=bank['questions'];rows=audit['questions']
 assert len(qs)==len(rows)==13 and (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex1',audit['source_pdf'])
 for n,key,code,q,r in zip(NUMBERS,KEYS,CODES,qs,rows):
  page=3 if n<=14 else 4
  assert q['id']==q['qKey']==r['id']==f'physics-gravitation-pdf-ex1-q{n:03}'
  assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==page
  assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==code and code in q['note']
  assert q['a']==r['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and all(q['o'])
  assert [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
 shutil.copyfile(OUT/'data'/BANK,DATA/BANK)
 audit.update(status='LOCALLY PUBLISHED GRAVITATION I Q13–25; Q1/Q11–12/Q26–100 AND II Q11/Q25 HELD; PRODUCTION NOT VERIFIED',
              local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=13)
 (DATA/'pdf-gravitation-ex1-next-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
  'chapter_counts':{'Physics|Gravitation':59},'bank_files':[BANK],
  'previously_published_exercises':prior['previously_published_exercises']+prior['bank_files'],
  'new_questions':13,'new_ordered_choices':52,'printed_key_cells':13,
  'held_source_questions':{'ex1':{'numbers':[1,11,12]+list(range(26,101)),'count':78},'ex2':{'numbers':[11,25],'count':2}},
  'figure_files':{},'figure_assignments':0,'local_preview_passed':True,
  'source_review_file':'data/pdf-gravitation-ex1-next-source-review.json','production_verified':False,
  'scope':'Exercise I Q13–25 only; Q1/Q11–12/Q26–100 and Exercise II Q11/Q25 held.'}
 (DATA/'pdf-gravitation-ex1-next-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 print('Locally published Gravitation Exercise I Q13–25: thirteen cards; Q1/Q11–12/Q26–100 and II Q11/Q25 held')
if __name__=='__main__':main()
