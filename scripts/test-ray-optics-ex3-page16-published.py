#!/usr/bin/env python3
"""Guard Ray Optics Exercise II Exercise III PDF p.16 local release, six cards, one source figure and Q12/Q13 holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex3z02.json'
REVIEW='pdf-ray-optics-ex3-page16-source-review.json';MANIFEST='pdf-ray-optics-ex3-page16-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[4,1,3,1,1,4,2,4]
CODES=['GO0108','GO0160','GO0166','GO0171','GO0168','GO0119','GO0162','GO0107']
EXPECTED_DIGEST='02347e6ebaa5bbd9aca246effaef228a1f7578568954960428a18f1f474c57b4'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][9:17]==KEY and sec['candidate_key_cells']==25 and sec['printed_key_pdf_page']==17
 assert review['printed_key_pdf_page']==17 and review['source_question_pdf_pages']==[16]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[12,13] and set(review['held_source_questions'])=={'12','13'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (12,13)]==[3,1]
 assert len(idx['files'])>=445 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=132
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex3'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==6 and manifest['new_ordered_choices']==24
 assert [q['no'] for q in questions]==[10,11,14,15,16,17]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={'q11-prism-in-water':'pdf-figures/physics-ray-optics-and-optical-instruments-ex3-q11-prism-in-water.png'}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-10]
  assert q['id']==q['qKey']==r['id']==f'physics-ray-optics-and-optical-instruments-pdf-ex3-q{n:03}'
  assert q['source']=='allen-pdf-ray-optics' and q['sourcePage']==r['pdf_page']==16 and r['publisher_code']==CODES[n-10]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert q['img']==r['stem_figures']==([figs['q11-prism-in-water']] if n==11 else []) and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img']) for q in questions)==1
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Ray Optics Exercise III p.16: six reviewed cards, prism ray, Q12 threshold/Q13 duplicate held; production unverified')
if __name__=='__main__':main()
