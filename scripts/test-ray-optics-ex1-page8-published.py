#!/usr/bin/env python3
"""Guard Ray Optics PDF p.8 local release, ten ordered cards and Q74 hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex1z07.json'
REVIEW='pdf-ray-optics-ex1-page8-source-review.json';MANIFEST='pdf-ray-optics-ex1-page8-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[2,2,2,2,4,2,1,3,1,2,3]
CODES=['GO0075','GO0076','GO0077','GO0078','GO0079','GO0080','GO0081','GO0082','GO0083','GO0084','GO0085']
EXPECTED_DIGEST='95ce49945275bdfb174a6b73e3329f734a15754cdcad22a6535410a909084f02'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][72:83]==KEY and sec['candidate_key_cells']==91 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[8]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[74] and set(review['held_source_questions'])=={'74'}
 assert review['held_source_questions']['74']['printed_key']==KEY[1] and review['held_source_questions']['74']['publisher_code']==CODES[1]
 assert 'assign' in review['held_source_questions']['74']['reason']
 assert len(idx['files'])>=437 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=80
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==10 and manifest['new_ordered_choices']==40
 assert [q['no'] for q in questions]==[n for n in range(73,84) if n!=74]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-73]
  assert q['id']==q['qKey']==r['id']==f'physics-ray-optics-and-optical-instruments-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-ray-optics' and q['sourcePage']==r['pdf_page']==8 and r['publisher_code']==CODES[n-73]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Ray Optics Exercise I p.8: 10 reviewed cards, Q74 material assignment held; production unverified')
if __name__=='__main__':main()
