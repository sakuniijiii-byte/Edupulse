#!/usr/bin/env python3
"""Guard Ray Optics Exercise II PDF p.12 local release, eleven cards and source prism."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex2z03.json'
REVIEW='pdf-ray-optics-ex2-page12-source-review.json';MANIFEST='pdf-ray-optics-ex2-page12-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[3,4,2,4,1,2,1,2,3,2,1]
CODES=['GO0212','GO0213','GO0214','GO0215','GO0216','GO0217','GO0218','GO0219','GO0221','GO0223','GO0225']
EXPECTED_DIGEST='7a1bbf0de6dfc402fdb6506d5aa79ffc038cac56ec9b99850f8892615364d3db'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][16:27]==KEY and sec['candidate_key_cells']==37 and sec['printed_key_pdf_page']==14
 assert review['printed_key_pdf_page']==14 and review['source_question_pdf_pages']==[12]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(idx['files'])>=441 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=111
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex2'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==11 and manifest['new_ordered_choices']==44
 assert [q['no'] for q in questions]==list(range(17,28))
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={'q23-prism-ray':'pdf-figures/physics-ray-optics-and-optical-instruments-ex2-q23-prism-ray.png'}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-17]
  assert q['id']==q['qKey']==r['id']==f'physics-ray-optics-and-optical-instruments-pdf-ex2-q{n:03}'
  assert q['source']=='allen-pdf-ray-optics' and q['sourcePage']==r['pdf_page']==12 and r['publisher_code']==CODES[n-17]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert q['img']==r['stem_figures']==([figs['q23-prism-ray']] if n==23 else []) and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img']) for q in questions)==1
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Ray Optics Exercise II p.12: eleven reviewed cards, one prism figure, no holds; production unverified')
if __name__=='__main__':main()
