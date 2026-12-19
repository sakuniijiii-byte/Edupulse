#!/usr/bin/env python3
"""Guard Ray Optics Exercise II PDF p.13 local release, five cards, slab figure and two duplicate holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex2z04.json'
REVIEW='pdf-ray-optics-ex2-page13-source-review.json';MANIFEST='pdf-ray-optics-ex2-page13-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[2,4,4,3,2,3,4]
CODES=['GO0226','GO0227','GO0229','GO0230','GO0231','GO0232','GO0233']
EXPECTED_DIGEST='c985da9a2b41117117f5379501f52559e072e5b5df4c7983850c8faa34a4a63a'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][27:34]==KEY and sec['candidate_key_cells']==37 and sec['printed_key_pdf_page']==14
 assert review['printed_key_pdf_page']==14 and review['source_question_pdf_pages']==[13]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[33,34] and set(review['held_source_questions'])=={'33','34'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (33,34)]==[3,4]
 assert len(idx['files'])>=442 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=116
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex2'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==5 and manifest['new_ordered_choices']==20
 assert [q['no'] for q in questions]==list(range(28,33))
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={'q32-immersed-lens':'pdf-figures/physics-ray-optics-and-optical-instruments-ex2-q32-immersed-lens.png'}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-28]
  assert q['id']==q['qKey']==r['id']==f'physics-ray-optics-and-optical-instruments-pdf-ex2-q{n:03}'
  assert q['source']=='allen-pdf-ray-optics' and q['sourcePage']==r['pdf_page']==13 and r['publisher_code']==CODES[n-28]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert q['img']==r['stem_figures']==([figs['q32-immersed-lens']] if n==32 else []) and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img']) for q in questions)==1
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Ray Optics Exercise II p.13: five reviewed cards, one slab figure, Q33/Q34 duplicates held; production unverified')
if __name__=='__main__':main()
