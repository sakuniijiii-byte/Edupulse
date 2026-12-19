#!/usr/bin/env python3
"""One-shot publisher for printed Gravitation I Q63–71; do not rerun."""
from pathlib import Path
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data';OUT=ROOT/'.cache/new-physics-review/gravitation-ex1-planetary-preview'
BANK='physics-gravitation-allen-pdf-gravitation-ex1z05.json';NUMBERS=list(range(63,72));KEYS=[1,3,2,1,3,1,3,4,3]
FIG_SHA={'pdf-figures/physics-gravitation-ex1-q063-ellipse.png':'bf21f892436876a7f4d3cc2fdf2c689939c612606a20d06b5e16a0c6489ac419',
'pdf-figures/physics-gravitation-ex1-q064-energy.png':'c3f8c8a898a4673e2af9436ff268519678578e741d7d035da27e41959e4fe014'}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 audit=json.loads((OUT/'source-audit.json').read_text());browser=json.loads((OUT/'browser-audit.json').read_text())
 prior=json.loads((DATA/'pdf-gravitation-ex1-orbits-chapter-manifest.json').read_text());idx=json.loads((DATA/'practice-bank-index.json').read_text())
 assert audit['status']=='UNPUBLISHED GRAVITATION EXERCISE I Q63–71 PREVIEW'
 assert audit['source_sha256']==prior['source_sha256']==sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())
 assert audit['pdf_pages_question']==[9] and audit['pdf_page_printed_key']==13
 assert audit['printed_key_transcription']==KEYS and audit['printed_codes_in_question_order']==[f'GR{n-1:04}' for n in NUMBERS]
 held={'ex1':[1,11,12]+list(range(72,101)),'ex2':[11,25]}
 assert audit['held_source_questions']==held and audit['prior_ex1_cards']==59 and audit['prior_ex2_cards']==28 and audit['prior_ex3_cards']==9
 assert audit['all_scientific_answers_independently_verified'] and sorted(audit['scientific_answer_checks'])==[str(n) for n in NUMBERS]
 assert not audit['production_verified']
 assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
 assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,105,9,2),(390,844,105,9,2)]
 assert idx['chapterCounts']['Physics|Gravitation']==96 and BANK not in idx['files'] and not (DATA/BANK).exists()
 bank=json.loads((OUT/'data'/BANK).read_text());qs=bank['questions'];rows=audit['questions']
 assert len(qs)==len(rows)==9 and (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Gravitation','ex1',audit['source_pdf'])
 figures={f['ref']:f for f in audit['figures']};assert set(figures)==set(FIG_SHA)
 assigned=[]
 for n,key,q,r in zip(NUMBERS,KEYS,qs,rows):
  assert q['id']==q['qKey']==r['id']==f'physics-gravitation-pdf-ex1-q{n:03}'
  assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']==9
  assert q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==f'GR{n-1:04}' and r['publisher_code'] in q['note']
  assert q['a']==r['printed_key']==key and q['acceptedCorrect']==[key-1]
  assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and all(q['o'])
  assert [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert q['img']==r['stem_figures']==([f'pdf-figures/physics-gravitation-ex1-q{n:03}-'+('ellipse' if n==63 else 'energy')+'.png'] if n in (63,64) else [])
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
  assigned+=q['img']
 assert len(assigned)==2 and set(assigned)==set(FIG_SHA)
 # Independent printed-source regression guards, not derived from the audit itself.
 assert qs[5]['o'][3]=='all locations are eqaully good'
 assert 'additional velocity be given' in qs[6]['q']
 assert qs[8]['o'][1]==r'$h=\left[\frac{4\pi^2GM}{T^2}\right]^{1/2}-R$'
 assert '$r_p$' in qs[4]['q']
 for ref,f in figures.items():
  assert f['pdf_page']==9 and f['printed_number'] in (63,64) and f['slot']=='stem'
  assert f['clip_points']==({63:[103,115,231,223],64:[103,315,258,418]}[f['printed_number']])
  assert f['visually_compared_with_print'] and f['excludes_neighbouring_questions']
  raw=(OUT/'images'/ref).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']==FIG_SHA[ref]
  assert not (ROOT/'images'/ref).exists()
 # Write only after every source, figure and browser precondition passes.
 shutil.copyfile(OUT/'data'/BANK,DATA/BANK)
 for ref in figures:
  target=ROOT/'images'/ref;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(OUT/'images'/ref,target)
 audit.update(status='LOCALLY PUBLISHED GRAVITATION I Q63–71; Q1/Q11–12/Q72–100 AND II Q11/Q25 HELD; PRODUCTION NOT VERIFIED',
              local_published=True,local_browser_viewports=[1280,390],browser_rendered_per_viewport=9)
 review='pdf-gravitation-ex1-planetary-source-review.json'
 (DATA/review).write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],'chapter_counts':{'Physics|Gravitation':105},'bank_files':[BANK],
  'previously_published_exercises':prior['previously_published_exercises']+prior['bank_files'],
  'new_questions':9,'new_ordered_choices':36,'printed_key_cells':9,
  'held_source_questions':{'ex1':{'numbers':held['ex1'],'count':32},'ex2':{'numbers':[11,25],'count':2}},
  'figure_files':FIG_SHA,'figure_assignments':2,'local_preview_passed':True,
  'source_review_file':'data/'+review,'production_verified':False,
  'scope':'Exercise I Q63–71 only; Q1/Q11–12/Q72–100 and Exercise II Q11/Q25 held.'}
 (DATA/'pdf-gravitation-ex1-planetary-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 print('Locally published Gravitation I Q63–71: nine reviewed cards, two source-matched figures; production unverified')
if __name__=='__main__':main()
