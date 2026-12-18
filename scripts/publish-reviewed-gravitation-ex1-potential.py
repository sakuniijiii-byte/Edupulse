#!/usr/bin/env python3
"""One-shot release gate for Gravitation I Q36–52; never rerun after publishing."""
from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data';OUT=ROOT/'.cache/new-physics-review/gravitation-ex1-potential-preview'
BANK='physics-gravitation-allen-pdf-gravitation-ex1z03.json';FIGDIR=ROOT/'images/pdf-figures'
NUMBERS=list(range(36,53));KEYS=[4,1,4,3,1,3,1,1,2,4,1,4,4,3,4,1,4]
CODES=['GR0100','GR0105','GR0036','GR0037','GR0038','GR0039','GR0040','GR0042','GR0043','GR0044','GR0045','GR0046','GR0048','GR0101','GR0049','GR0050','GR0051']
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 audit=json.loads((OUT/'source-audit.json').read_text());browser=json.loads((OUT/'browser-audit.json').read_text())
 prior=json.loads((DATA/'pdf-gravitation-ex1-acceleration-chapter-manifest.json').read_text());idx=json.loads((DATA/'practice-bank-index.json').read_text())
 assert audit['status']=='UNPUBLISHED GRAVITATION EXERCISE I Q36–52 PREVIEW'
 assert audit['pdf_pages_question']==[6,7] and audit['pdf_page_printed_key']==13
 assert sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']==prior['source_sha256']
 assert audit['printed_key_transcription']==KEYS and audit['printed_codes_in_question_order']==CODES
 held={'ex1':[1,11,12]+list(range(53,101)),'ex2':[11,25]}
 assert audit['held_source_questions']==held and audit['prior_ex1_cards']==32 and audit['prior_ex2_cards']==28 and audit['prior_ex3_cards']==9
 assert not audit['production_verified'] and not audit['all_scientific_answers_independently_verified']
 assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
 assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,86,17,5),(390,844,86,17,5)]
 assert idx['chapterCounts']['Physics|Gravitation']==69 and BANK not in idx['files'] and not (DATA/BANK).exists()
 bank=json.loads((OUT/'data'/BANK).read_text());qs=bank['questions'];rows=audit['questions']
 assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex1',audit['source_pdf'])
 assert len(qs)==len(rows)==17 and len(audit['figures'])==5
 figures={f['ref']:f for f in audit['figures']}
 assigned=set()
 for n,key,code,q,r in zip(NUMBERS,KEYS,CODES,qs,rows):
  page=6 if n<=42 else 7
  assert q['id']==q['qKey']==r['id']==f'physics-gravitation-pdf-ex1-q{n:03}'
  assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==page
  assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==code and code in q['note']
  assert q['a']==r['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4
  assert [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert q['img']==r['stem_figures'] and q['optionImages']==r['ordered_option_figures']
  assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
  assert all(option.strip() or q['optionImages'][i] for i,option in enumerate(q['o']))
  assigned.update(q['img']);assigned.update(f for group in q['optionImages'] for f in group)
  assert q['img']==(['pdf-figures/physics-gravitation-ex1-q036-graphs.png'] if n==36 else [])
  assert [len(x) for x in q['optionImages']]==([1,1,1,1] if n==39 else [0,0,0,0])
 assert assigned==set(figures)
 for ref,f in figures.items():
  assert f['pdf_page']==6 and f['printed_number'] in (36,39) and f['visually_compared_with_print'] and f['excludes_neighbouring_questions']
  assert f['slot']==('stem' if f['printed_number']==36 else 'option')
  raw=(OUT/'images'/ref).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']
  assert not (ROOT/'images'/ref).exists()
 # All assertions above must pass before writing the live bank, ledger and images.
 shutil.copyfile(OUT/'data'/BANK,DATA/BANK)
 for ref in figures:
  target=ROOT/'images'/ref;target.parent.mkdir(parents=True,exist_ok=True)
  shutil.copyfile(OUT/'images'/ref,target)
 audit.update(status='LOCALLY PUBLISHED GRAVITATION I Q36–52; Q1/Q11–12/Q53–100 AND II Q11/Q25 HELD; PRODUCTION NOT VERIFIED',
              local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=17)
 review='pdf-gravitation-ex1-potential-source-review.json'
 (DATA/review).write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
  'chapter_counts':{'Physics|Gravitation':86},'bank_files':[BANK],
  'previously_published_exercises':prior['previously_published_exercises']+prior['bank_files'],
  'new_questions':17,'new_ordered_choices':68,'printed_key_cells':17,
  'held_source_questions':{'ex1':{'numbers':held['ex1'],'count':51},'ex2':{'numbers':[11,25],'count':2}},
  'figure_files':{ref:f['sha256'] for ref,f in figures.items()},'figure_assignments':5,'local_preview_passed':True,
  'source_review_file':'data/'+review,'production_verified':False,
  'scope':'Exercise I Q36–52 only; Q1/Q11–12/Q53–100 and Exercise II Q11/Q25 held.'}
 (DATA/'pdf-gravitation-ex1-potential-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 print('Locally published Gravitation Exercise I Q36–52: 17 cards, five reviewed crops; Q1/Q11–12/Q53–100 and II Q11/Q25 held')
if __name__=='__main__':main()
