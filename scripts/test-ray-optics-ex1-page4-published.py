#!/usr/bin/env python3
"""Guard Ray Optics PDF p.4 local release, thirteen ordered cards."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex1z03.json'
REVIEW='pdf-ray-optics-ex1-page4-source-review.json';MANIFEST='pdf-ray-optics-ex1-page4-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[1,4,3,2,3,3,1,4,1,4,3,4,1]
CODES=['GO0031','GO0032','GO0033','GO0034','GO0035','GO0036','GO0037','GO0038','GO0039','GO0040','GO0041','GO0042','GO0101']
EXPECTED_DIGEST='8d5de8dd8284d11474b1cd94f109dcc7e3c7688657ea4040fcd699f2edd4e6f7'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][25:38]==KEY and sec['candidate_key_cells']==91 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[4]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(idx['files'])>=433 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=37
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==13 and manifest['new_ordered_choices']==52
 assert [q['no'] for q in questions]==list(range(26,39))
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 fig='pdf-figures/physics-ray-optics-and-optical-instruments-ex1-q26-critical-colours.png'
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-26]
  assert q['id']==q['qKey']==r['id']==f'physics-ray-optics-and-optical-instruments-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-ray-optics' and q['sourcePage']==r['pdf_page']==4 and r['publisher_code']==CODES[n-26]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert q['img']==r['stem_figures']==([fig] if n==26 else []) and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']=={'q26-critical-colours':fig}
 assert review['figure_sha256']=={'q26-critical-colours':sha((R/'images'/fig).read_bytes())}
 assert questions[0]['img']==rows[0]['stem_figures']==[fig] and all(q['img']==[] for q in questions[1:])
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Ray Optics Exercise I p.4: 13 reviewed cards, one source diagram, no holds; production unverified')
if __name__=='__main__':main()
