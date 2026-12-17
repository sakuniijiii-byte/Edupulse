#!/usr/bin/env python3
"""One-shot publication of printed Gravitation Exercise III after preview; never rerun."""
from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.cache/new-physics-review/gravitation-ex3-preview';DATA=ROOT/'data'
BANK='physics-gravitation-allen-pdf-gravitation-ex3.json'
KEYS=[1,4,4,4,4,4,1,1,2]
CODES=['GR0129','GR0130','GR0132','GR0133','GR0134','GR0135','GR0136','GR0137','GR0099']
REF='pdf-figures/physics-gravitation-ex3-q007.png'
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 audit=json.loads((OUT/'source-audit.json').read_text())
 browser=json.loads((OUT/'browser-audit.json').read_text())
 intake=json.loads((DATA/'pdf-new-physics-intake.json').read_text())
 src=next(x for x in intake['sources'] if x['source_pdf']==audit['source_pdf'])
 assert audit['status']=='UNPUBLISHED GRAVITATION EXERCISE III PREVIEW'
 assert audit['source_sha256']==src['sha256']==sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())
 assert audit['printed_key_transcription']==KEYS and audit['printed_publisher_codes']==CODES
 assert audit['pdf_pages_question']==[18,19] and audit['pdf_page_printed_key']==19
 assert audit['held_source_questions']=={'ex1':list(range(1,101)),'ex2':list(range(1,31))}
 assert not audit['production_verified'] and not audit['all_scientific_answers_independently_verified']
 assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
 assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,9,9,1),(390,844,9,9,1)]
 idx=json.loads((DATA/'practice-bank-index.json').read_text())
 assert idx['chapterCounts']['Physics|Gravitation']==0 and BANK not in idx['files']
 assert not (DATA/BANK).exists() and not (ROOT/'images'/REF).exists()
 bank=json.loads((OUT/'data'/BANK).read_text());rows=bank['questions'];reviews=audit['questions']
 assert len(rows)==len(reviews)==9 and (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex3',audit['source_pdf'])
 assert len(audit['figures'])==1
 figure=audit['figures'][0];raw=(OUT/'images'/REF).read_bytes()
 assert (figure['ref'],figure['pdf_page'],figure['printed_number'],figure['slot'],figure['clip_points'])==(REF,18,7,'stem',[369,552,487,638])
 assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==figure['sha256']
 assert figure['visually_compared_with_print'] and figure['excludes_neighbouring_options']
 for n,(q,r) in enumerate(zip(rows,reviews),1):
  page=18 if n<=7 else 19
  assert q['id']==q['qKey']==r['id']==f'physics-gravitation-pdf-ex3-q{n:03}'
  assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==page
  assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==CODES[n-1] and CODES[n-1] in q['note']
  assert q['a']==r['printed_key']==KEYS[n-1] and q['acceptedCorrect']==[KEYS[n-1]-1]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
  assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4
  assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert q['img']==r['stem_figures']==([REF] if n==7 else [])
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 assert reviews[8]['nonsequential_code_retained'] and all(not r['nonsequential_code_retained'] for r in reviews[:8])
 shutil.copyfile(OUT/'data'/BANK,DATA/BANK)
 target=ROOT/'images'/REF;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(OUT/'images'/REF,target)
 audit.update(status='LOCALLY PUBLISHED GRAVITATION EXERCISE III; EXERCISES I/II HELD; PRODUCTION NOT VERIFIED',
              local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=9)
 (DATA/'pdf-gravitation-ex3-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
  'chapter_counts':{'Physics|Gravitation':9},'bank_files':[BANK],
  'new_questions':9,'new_ordered_choices':36,'printed_key_cells':9,
  'held_source_questions':{'ex1':{'numbers':list(range(1,101)),'count':100},'ex2':{'numbers':list(range(1,31)),'count':30}},
  'figure_files':{REF:figure['sha256']},'figure_assignments':1,'local_preview_passed':True,
  'source_review_file':'data/pdf-gravitation-ex3-source-review.json','production_verified':False,
  'scope':'Exercise III Q1–9 only; Exercises I/II held.'}
 (DATA/'pdf-gravitation-ex3-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 print('Locally published Gravitation Exercise III: nine cards, 36 choices, one complete source diagram; Exercises I/II held')
if __name__=='__main__':main()
