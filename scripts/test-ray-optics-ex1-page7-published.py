#!/usr/bin/env python3
"""Guard Ray Optics PDF p.7 local release, twelve ordered cards."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex1z06.json'
REVIEW='pdf-ray-optics-ex1-page7-source-review.json';MANIFEST='pdf-ray-optics-ex1-page7-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[1,3,4,3,2,2,2,2,3,4,2,1]
CODES=['GO0062','GO0063','GO0064','GO0065','GO0066','GO0067','GO0068','GO0070','GO0071','GO0072','GO0073','GO0074']
EXPECTED_DIGEST='7705167bd0c0fe7cc1f90cfd0453d946b6d03807c6e2351ea594b2652f920080'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][60:72]==KEY and sec['candidate_key_cells']==91 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[7]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(idx['files'])>=436 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=70
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==12 and manifest['new_ordered_choices']==48
 assert [q['no'] for q in questions]==list(range(61,73))
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-ray-optics-and-optical-instruments-ex1-'+name+'.png' for name in ('q66-three-material-lens','q72-lens-cut-axes')}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-61]
  assert q['id']==q['qKey']==r['id']==f'physics-ray-optics-and-optical-instruments-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-ray-optics' and q['sourcePage']==r['pdf_page']==7 and r['publisher_code']==CODES[n-61]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert q['img']==r['stem_figures']==([figs['q66-three-material-lens']] if n==66 else [figs['q72-lens-cut-axes']] if n==72 else []) and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img']) for q in questions)==2
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Ray Optics Exercise I p.7: 12 reviewed cards, two source diagrams, no holds; production unverified')
if __name__=='__main__':main()
