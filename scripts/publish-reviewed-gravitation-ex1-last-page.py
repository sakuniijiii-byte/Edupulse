#!/usr/bin/env python3
"""One-shot publisher: Gravitation I Q92–93/Q96–100, with Q94/Q95 held."""
from pathlib import Path
import hashlib,json,shutil
R=Path(__file__).resolve().parents[1];D=R/'data';OUT=R/'.cache/new-physics-review/gravitation-ex1-last-page-preview'
BANK='physics-gravitation-allen-pdf-gravitation-ex1z08.json'
NUMBERS=[92,93,96,97,98,99,100];KEYS=[3,2,4,4,3,2,2]
CODES=['GR0094','GR0095','GR0096','GR0097','GR0098','GR0102','GR0107']
FIG_SHA={'pdf-figures/physics-gravitation-ex1-q092-energy.png':'299994cd448d6c4bebc1c5b100775e6c60feea23e51e5576627124af20501f93',
'pdf-figures/physics-gravitation-ex1-q097-ellipse.png':'dcab371dd09852d07603dcd9f397ba700917992b0e67413d6ebbbdbc0fd307ad'}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 a=json.loads((OUT/'source-audit.json').read_text());b=json.loads((OUT/'browser-audit.json').read_text())
 prior=json.loads((D/'pdf-gravitation-ex1-page11-chapter-manifest.json').read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 assert a['status']=='UNPUBLISHED GRAVITATION EXERCISE I Q92–93/Q96–100 PREVIEW'
 assert a['source_sha256']==prior['source_sha256']==sha((R/'source-pdfs'/a['source_pdf']).read_bytes())
 assert a['pdf_pages_question']==[12,13] and a['pdf_page_printed_key']==13
 assert a['printed_key_transcription']==KEYS and a['printed_codes_in_question_order']==CODES
 held={'ex1':[1,11,12,86,88,94,95],'ex2':[11,25]}
 assert a['held_source_questions']==held and 'GR0041/GR0047' in a['special_hold']
 assert a['prior_ex1_cards']==86 and a['prior_ex2_cards']==28 and a['prior_ex3_cards']==9
 assert a['all_scientific_answers_independently_verified'] and sorted(a['scientific_answer_checks'],key=int)==[str(n) for n in NUMBERS]
 assert not a['production_verified']
 assert b['status'].startswith('UNPUBLISHED') and b['errors']==[]
 assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in b['viewports']]==[(1280,900,130,7,2),(390,844,130,7,2)]
 assert idx['chapterCounts']['Physics|Gravitation']==123 and BANK not in idx['files'] and not (D/BANK).exists()
 bank=json.loads((OUT/'data'/BANK).read_text());qs=bank['questions'];rows=a['questions']
 assert len(qs)==len(rows)==7 and (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex1',a['source_pdf'])
 figures={f['ref']:f for f in a['figures']};assert set(figures)==set(FIG_SHA)
 refs=[]
 for n,key,code,q,row in zip(NUMBERS,KEYS,CODES,qs,rows):
  page=13 if n==100 else 12
  assert q['id']==q['qKey']==row['id']==f'physics-gravitation-pdf-ex1-q{n:03}'
  assert q['no']==row['printed_number']==n and q['sourcePage']==row['pdf_page']==page
  assert q['sourcePdf']==a['source_pdf'] and row['publisher_code']==code and code in q['note']
  assert q['a']==row['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert sha(q['q'].encode())==row['stem_sha256'] and len(q['o'])==4 and all(q['o'])
  assert [sha(o.encode()) for o in q['o']]==row['ordered_choice_sha256']
  assert q['img']==row['stem_figures']==([f'pdf-figures/physics-gravitation-ex1-q{n:03}-'+('energy' if n==92 else 'ellipse')+'.png'] if n in (92,97) else [])
  assert q['optionImages']==row['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and row['transcribed_from_print']
  refs+=q['img']
 assert len(refs)==2 and set(refs)==set(FIG_SHA)
 assert [q['no'] for q in qs]==NUMBERS and all(n not in NUMBERS for n in [94,95])
 assert qs[-1]['o']==[r'$v_e=\sqrt{2v_0}$',r'$v_e=\sqrt{2}v_0$',r'$v_0=\sqrt{2v_e}$',r'$v_0=v_e$']
 for ref,f in figures.items():
  assert f['pdf_page']==12 and f['printed_number'] in (92,97) and f['slot']=='stem'
  assert f['clip_points']==({92:[111,170,219,279],97:[405,405,550,486]}[f['printed_number']])
  assert f['visually_compared_with_print'] and f['excludes_neighbouring_questions']
  raw=(OUT/'images'/ref).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']==FIG_SHA[ref]
  assert not (R/'images'/ref).exists()
 shutil.copyfile(OUT/'data'/BANK,D/BANK)
 for ref in figures:
  target=R/'images'/ref;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(OUT/'images'/ref,target)
 a.update(status='LOCALLY PUBLISHED GRAVITATION I Q92–93/Q96–100; Q94/Q95 HELD; PRODUCTION NOT VERIFIED',
          local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=7)
 review='pdf-gravitation-ex1-last-page-source-review.json'
 (D/review).write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
 manifest={'source_pdf':a['source_pdf'],'source_sha256':a['source_sha256'],'chapter_counts':{'Physics|Gravitation':130},'bank_files':[BANK],
  'previously_published_exercises':prior['previously_published_exercises']+prior['bank_files'],
  'new_questions':7,'new_ordered_choices':28,'printed_key_cells':7,
  'held_source_questions':{'ex1':{'numbers':held['ex1'],'count':7},'ex2':{'numbers':[11,25],'count':2}},
  'figure_files':FIG_SHA,'figure_assignments':2,'local_preview_passed':True,
  'source_review_file':'data/'+review,'production_verified':False,
  'scope':'Exercise I Q92–93/Q96–100 only; Q94/Q95 repeated code, Q86/Q88 key issues, Q1/Q11–12 and Exercise II Q11/Q25 held.'}
 (D/'pdf-gravitation-ex1-last-page-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 print('Locally published Gravitation I Q92–93/Q96–100: seven cards, two reviewed figures; Q94/Q95 held')
if __name__=='__main__':main()
