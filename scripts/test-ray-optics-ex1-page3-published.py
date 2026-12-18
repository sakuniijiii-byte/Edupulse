#!/usr/bin/env python3
"""Guard Ray Optics PDF p.3 local release, thirteen ordered cards."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex1z02.json'
REVIEW='pdf-ray-optics-ex1-page3-source-review.json';MANIFEST='pdf-ray-optics-ex1-page3-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[2,4,2,4,1,4,3,1,3,2,3,2,1]
CODES=['GO0018','GO0019','GO0020','GO0021','GO0022','GO0023','GO0024','GO0025','GO0026','GO0027','GO0028','GO0029','GO0030']
EXPECTED_DIGEST='f7b3e632e7aefd43b1d915cff09c1eb23e78506b060e20250ee20a987e100a5f'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][12:25]==KEY and sec['candidate_key_cells']==91 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[3]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(idx['files'])>=432 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=24
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==13 and manifest['new_ordered_choices']==52
 assert [q['no'] for q in questions]==list(range(13,26))
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-13]
  assert q['id']==q['qKey']==r['id']==f'physics-ray-optics-and-optical-instruments-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-ray-optics' and q['sourcePage']==r['pdf_page']==3 and r['publisher_code']==CODES[n-13]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Ray Optics Exercise I p.3: 13 reviewed cards, no holds; production unverified')
if __name__=='__main__':main()
