#!/usr/bin/env python3
"""Guard Ray Optics Exercise II PDF p.14 local release, two final cards, prism figure and duplicate hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex2z05.json'
REVIEW='pdf-ray-optics-ex2-page14-source-review.json';MANIFEST='pdf-ray-optics-ex2-page14-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[1,1,3]
CODES=['GO0235','GO0236','GO0237']
EXPECTED_DIGEST='d5d933558fd1ba1c049983f0e2c880d2020f22747a86065e9d34cd292544367b'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][34:37]==KEY and sec['candidate_key_cells']==37 and sec['printed_key_pdf_page']==14
 assert review['printed_key_pdf_page']==14 and review['source_question_pdf_pages']==[14]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[36] and set(review['held_source_questions'])=={'36'} and review['held_source_questions']['36']['printed_key']==1
 assert len(idx['files'])>=443 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=118
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex2'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==2 and manifest['new_ordered_choices']==8
 assert [q['no'] for q in questions]==[35,37]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={'q35-shallow-prism':'pdf-figures/physics-ray-optics-and-optical-instruments-ex2-q35-shallow-prism.png'}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-35]
  assert q['id']==q['qKey']==r['id']==f'physics-ray-optics-and-optical-instruments-pdf-ex2-q{n:03}'
  assert q['source']=='allen-pdf-ray-optics' and q['sourcePage']==r['pdf_page']==14 and r['publisher_code']==CODES[n-35]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert q['img']==r['stem_figures']==([figs['q35-shallow-prism']] if n==35 else []) and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img']) for q in questions)==1
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Ray Optics Exercise II p.14: two final cards, one prism figure, Q36 duplicate held; production unverified')
if __name__=='__main__':main()
