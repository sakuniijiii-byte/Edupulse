#!/usr/bin/env python3
"""Guard Ray Optics PDF p.9 local release, seven ordered cards and Q89 hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex1z08.json'
REVIEW='pdf-ray-optics-ex1-page9-source-review.json';MANIFEST='pdf-ray-optics-ex1-page9-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[1,4,3,3,4,1,2,1]
CODES=['GO0086','GO0087','GO0088','GO0089','GO0090','GO0091','GO0092','GO0093']
EXPECTED_DIGEST='79760f10a56d918459485020ec54967c96134607b42a17345a436cb01d3891cc'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][83:91]==KEY and sec['candidate_key_cells']==91 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[9]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[89] and set(review['held_source_questions'])=={'89'}
 assert review['held_source_questions']['89']['printed_key']==KEY[5] and review['held_source_questions']['89']['publisher_code']==CODES[5]
 assert 'viewing condition' in review['held_source_questions']['89']['reason']
 assert len(idx['files'])>=438 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=87
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 assert [q['no'] for q in questions]==[n for n in range(84,92) if n!=89]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-84]
  assert q['id']==q['qKey']==r['id']==f'physics-ray-optics-and-optical-instruments-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-ray-optics' and q['sourcePage']==r['pdf_page']==9 and r['publisher_code']==CODES[n-84]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Ray Optics Exercise I p.9: seven final cards, Q89 viewing condition held; production unverified')
if __name__=='__main__':main()
