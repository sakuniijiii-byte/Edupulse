#!/usr/bin/env python3
"""Guard Ray Optics Exercise II Exercise III PDF p.15 local release, eight cards, one source figure and Q9 hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex3z01.json'
REVIEW='pdf-ray-optics-ex3-page15-source-review.json';MANIFEST='pdf-ray-optics-ex3-page15-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[2,4,2,4,4,4,2,2,2]
CODES=['GO0156','GO0143','GO0157','GO0158','GO0169','GO0159','GO0161','GO0105','GO0109']
EXPECTED_DIGEST='6694332cf90d4dd7b4d94fc963ec4953153dd9ecfddaf01e0acffb6742cdf810'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][:9]==KEY and sec['candidate_key_cells']==25 and sec['printed_key_pdf_page']==17
 assert review['printed_key_pdf_page']==17 and review['source_question_pdf_pages']==[15]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[9] and set(review['held_source_questions'])=={'9'} and review['held_source_questions']['9']['printed_key']==2 and 'strictly' in review['held_source_questions']['9']['reason']
 assert len(idx['files'])>=444 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=126
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex3'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 assert [q['no'] for q in questions]==list(range(1,9))
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={'q08-coin-critical-ray':'pdf-figures/physics-ray-optics-and-optical-instruments-ex3-q08-coin-critical-ray.png'}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-1]
  assert q['id']==q['qKey']==r['id']==f'physics-ray-optics-and-optical-instruments-pdf-ex3-q{n:03}'
  assert q['source']=='allen-pdf-ray-optics' and q['sourcePage']==r['pdf_page']==15 and r['publisher_code']==CODES[n-1]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert q['img']==r['stem_figures']==([figs['q08-coin-critical-ray']] if n==8 else []) and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img']) for q in questions)==1
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Ray Optics Exercise III p.15: eight reviewed cards, one coin ray, Q9 equality held; production unverified')
if __name__=='__main__':main()
