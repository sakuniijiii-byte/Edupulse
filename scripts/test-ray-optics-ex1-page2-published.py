#!/usr/bin/env python3
"""Guard Ray Optics PDF p.2 local release, eleven ordered cards and Q2 hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex1z01.json'
REVIEW='pdf-ray-optics-ex1-page2-source-review.json';MANIFEST='pdf-ray-optics-ex1-page2-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[1,1,2,1,2,2,1,3,4,1,2,3]
CODES=['GO0001','GO0002','GO0007','GO0010','GO0011','GO0118','GO0012','GO0013','GO0014','GO0015','GO0016','GO0017']
EXPECTED_DIGEST='5ac03d863658111f54f4a64bb053f71e28d351a0a1eec160697b319d63f0d429'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][:12]==KEY and sec['candidate_key_cells']==91 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[2]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[2] and set(review['held_source_questions'])=={'2'}
 assert review['held_source_questions']['2']['printed_key']==KEY[1] and review['held_source_questions']['2']['publisher_code']==CODES[1]
 assert 'normal' in review['held_source_questions']['2']['reason']
 assert len(idx['files'])>=431 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=11
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==11 and manifest['new_ordered_choices']==44
 assert [q['no'] for q in questions]==[n for n in range(1,13) if n!=2]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-1]
  assert q['id']==q['qKey']==r['id']==f'physics-ray-optics-and-optical-instruments-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-ray-optics' and q['sourcePage']==r['pdf_page']==2 and r['publisher_code']==CODES[n-1]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Ray Optics Exercise I p.2: 11 reviewed cards, Q2 angle held; production unverified')
if __name__=='__main__':main()
