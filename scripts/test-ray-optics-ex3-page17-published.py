#!/usr/bin/env python3
"""Guard Ray Optics Exercise II Exercise III PDF p.17 local release, seven final cards and Q19 duplicate hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex3z03.json'
REVIEW='pdf-ray-optics-ex3-page17-source-review.json';MANIFEST='pdf-ray-optics-ex3-page17-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[3,3,4,3,4,1,2,1]
CODES=['GO0112','GO0117','GO0121','GO0170','GO0167','GO0165','GO0164','GO0114']
EXPECTED_DIGEST='eb866a37d57d27fc3d8f5a5839f6a7c550aa4c894324af4035bd98f7a20f7eba'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][17:25]==KEY and sec['candidate_key_cells']==25 and sec['printed_key_pdf_page']==17
 assert review['printed_key_pdf_page']==17 and review['source_question_pdf_pages']==[17]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[19] and set(review['held_source_questions'])=={'19'} and review['held_source_questions']['19']['printed_key']==3
 assert len(idx['files'])>=446 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=139
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex3'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 assert [q['no'] for q in questions]==[18,20,21,22,23,24,25]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-18]
  assert q['id']==q['qKey']==r['id']==f'physics-ray-optics-and-optical-instruments-pdf-ex3-q{n:03}'
  assert q['source']=='allen-pdf-ray-optics' and q['sourcePage']==r['pdf_page']==17 and r['publisher_code']==CODES[n-18]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img']) for q in questions)==0
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Ray Optics Exercise III p.17: seven final cards, Q19 duplicate held; production unverified')
if __name__=='__main__':main()
