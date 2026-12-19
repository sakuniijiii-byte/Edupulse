#!/usr/bin/env python3
"""One-shot publisher for Gravitation I Q81–85/Q87/Q89–91; Q86/Q88 held."""
from pathlib import Path
import hashlib,json,shutil
R=Path(__file__).resolve().parents[1];D=R/'data';OUT=R/'.cache/new-physics-review/gravitation-ex1-page11-preview'
BANK='physics-gravitation-allen-pdf-gravitation-ex1z07.json'
NUMBERS=[81,82,83,84,85,87,89,90,91];KEYS=[1,1,2,1,4,4,3,2,1]
CODES=['GR0081','GR0082','GR0083','GR0085','GR0086','GR0089','GR0091','GR0092','GR0093']
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 a=json.loads((OUT/'source-audit.json').read_text());b=json.loads((OUT/'browser-audit.json').read_text())
 prior=json.loads((D/'pdf-gravitation-ex1-page10-chapter-manifest.json').read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 assert a['status']=='UNPUBLISHED GRAVITATION EXERCISE I Q81–85/Q87/Q89–91 PREVIEW'
 assert a['source_sha256']==prior['source_sha256']==sha((R/'source-pdfs'/a['source_pdf']).read_bytes())
 assert a['pdf_pages_question']==[11] and a['pdf_page_printed_key']==13
 assert a['printed_key_transcription']==KEYS and a['printed_codes_in_question_order']==CODES
 held={'ex1':[1,11,12,86,88]+list(range(92,101)),'ex2':[11,25]}
 assert a['held_source_questions']==held and '11.2' in a['special_hold'] and '-1/2' in a['special_hold']
 assert a['prior_ex1_cards']==77 and a['prior_ex2_cards']==28 and a['prior_ex3_cards']==9
 assert a['all_scientific_answers_independently_verified'] and sorted(a['scientific_answer_checks'])==[str(n) for n in NUMBERS]
 assert not a['production_verified'] and a['figures']==[]
 assert b['status'].startswith('UNPUBLISHED') and b['errors']==[]
 assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in b['viewports']]==[(1280,900,123,9,0),(390,844,123,9,0)]
 assert idx['chapterCounts']['Physics|Gravitation']==114 and BANK not in idx['files'] and not (D/BANK).exists()
 bank=json.loads((OUT/'data'/BANK).read_text());qs=bank['questions'];rows=a['questions']
 assert len(qs)==len(rows)==9 and (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex1',a['source_pdf'])
 for n,key,code,q,row in zip(NUMBERS,KEYS,CODES,qs,rows):
  assert q['id']==q['qKey']==row['id']==f'physics-gravitation-pdf-ex1-q{n:03}'
  assert q['no']==row['printed_number']==n and q['sourcePage']==row['pdf_page']==11
  assert q['sourcePdf']==a['source_pdf'] and row['publisher_code']==code and code in q['note']
  assert q['a']==row['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert sha(q['q'].encode())==row['stem_sha256'] and len(q['o'])==4 and all(q['o'])
  assert [sha(o.encode()) for o in q['o']]==row['ordered_choice_sha256']
  assert q['img']==row['stem_figures']==[] and q['optionImages']==row['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and row['transcribed_from_print']
 assert [x['no'] for x in qs]==NUMBERS and 86 not in NUMBERS and 88 not in NUMBERS
 assert 'projected form' in qs[5]['q'] and 'radius R a round' in qs[-1]['q']
 assert qs[6]['o'][2]==r'$\sqrt{\frac{2}{3}}v_0$'
 shutil.copyfile(OUT/'data'/BANK,D/BANK)
 a.update(status='LOCALLY PUBLISHED GRAVITATION I Q81–85/Q87/Q89–91; Q86/Q88 HELD; PRODUCTION NOT VERIFIED',
          local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=9)
 review='pdf-gravitation-ex1-page11-source-review.json'
 (D/review).write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
 manifest={'source_pdf':a['source_pdf'],'source_sha256':a['source_sha256'],'chapter_counts':{'Physics|Gravitation':123},'bank_files':[BANK],
  'previously_published_exercises':prior['previously_published_exercises']+prior['bank_files'],
  'new_questions':9,'new_ordered_choices':36,'printed_key_cells':9,
  'held_source_questions':{'ex1':{'numbers':held['ex1'],'count':14},'ex2':{'numbers':[11,25],'count':2}},
  'figure_files':{},'figure_assignments':0,'local_preview_passed':True,
  'source_review_file':'data/'+review,'production_verified':False,
  'scope':'Exercise I Q81–85/Q87/Q89–91 only; Q86/Q88 rounding/sign issues and Q1/Q11–12/Q92–100 held.'}
 (D/'pdf-gravitation-ex1-page11-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 print('Locally published Gravitation I Q81–85/Q87/Q89–91; Q86/Q88 held for conflicting key interpretations')
if __name__=='__main__':main()
