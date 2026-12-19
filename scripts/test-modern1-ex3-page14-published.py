#!/usr/bin/env python3
"""Pin reviewed Modern Physics I Exercise III PDF p.14: seven cards, no figures, two holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'
BANK='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex3z01.json'
REVIEW='pdf-modern1-ex3-page14-source-review.json';MANIFEST='pdf-modern1-ex3-page14-chapter-manifest.json'
CH='Dual Nature of Radiation and Matter';KEY=[2,3,1,3,2,2,2,3,4]
CODES=['MP0112','MP0113','MP0114','MP0115','MP0116','MP0118','MP0119','MP0120','MP0121']
EXPECTED_DIGEST='c4998833e673aa9b3747d2febc5a69363272e8c6dd2dbe78e37698f388576458'
EXPECTED_FIGURES={}

def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][:9]==KEY and sec['candidate_key_cells']==29 and sec['printed_key_pdf_page']==17
 assert review['printed_key_pdf_page']==17 and review['source_question_pdf_pages']==[14]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[2,9] and set(review['held_source_questions'])=={'2','9'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (2,9)]==[3,4]
 assert len(idx['files'])>=494 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=99
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex3' and bank['sourceId']=='allen-pdf-modern1'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 assert [q['no'] for q in questions]==[1,3,4,5,6,7,8]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex3-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-1]
  assert q['id']==q['qKey']==r['id']==f'physics-dual-nature-pdf-ex3-q{n:03}'
  assert q['source']=='allen-pdf-modern1' and q['sourcePage']==r['pdf_page']==14 and r['publisher_code']==CODES[n-1]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[]
  assert q['img']==r['stem_figures']==expected
  expected_options=[[],[],[],[]]
  assert q['optionImages']==r['ordered_option_figures']==expected_options
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==0
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Modern Physics I p.14: seven reviewed cards and two holds; production unverified')
if __name__=='__main__':main()
