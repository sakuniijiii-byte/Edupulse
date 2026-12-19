#!/usr/bin/env python3
"""Pin reviewed Modern Physics I Exercise I PDF p.10: seven cards, four ordered figures, two holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'
BANK='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex2z01.json'
REVIEW='pdf-modern1-ex2-page10-source-review.json';MANIFEST='pdf-modern1-ex2-page10-chapter-manifest.json'
CH='Dual Nature of Radiation and Matter';KEY=[2,2,2,1,1,1,4,2,1]
CODES=['MP0094','MP0095','MP0096','MP0097','MP0098','MP0099','MP0100','MP0101','MP0103']
EXPECTED_DIGEST='1f4af280f0cc1cb77121b72dad0f9f2ba618ca49755c5ecebda17de6df5f8c0f'
EXPECTED_FIGURES={'q06-graph1': '45b1f074052b57e454276563f5cd65d0126c8d2fb4aa1c1f8a9971bed388b947', 'q06-graph2': 'cb20dc854e61106f8e5d37d1d23af0720f3de172b3a9f0bfc388c42f9713d96f', 'q06-graph3': 'b914d858a4bac01cd4573233e786f2de58030be33f490427646c828130f094c0', 'q06-graph4': '2c2754f885986d5cb9e2fdf622b576ef4347dc9498fc7c8088c68e2cb14f856b'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][:9]==KEY and sec['candidate_key_cells']==37 and sec['printed_key_pdf_page']==13
 assert review['printed_key_pdf_page']==13 and review['source_question_pdf_pages']==[10]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[7,9] and set(review['held_source_questions'])=={'7','9'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (7,9)]==[4,1]
 assert len(idx['files'])>=490 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=74
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex2' and bank['sourceId']=='allen-pdf-modern1'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 assert [q['no'] for q in questions]==[1,2,3,4,5,6,8]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex2-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-1]
  assert q['id']==q['qKey']==r['id']==f'physics-dual-nature-pdf-ex2-q{n:03}'
  assert q['source']=='allen-pdf-modern1' and q['sourcePage']==r['pdf_page']==10 and r['publisher_code']==CODES[n-1]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[]
  assert q['img']==r['stem_figures']==expected
  expected_options=[[figs[f'q06-graph{k}']] for k in range(1,5)] if n==6 else [[],[],[],[]]
  assert q['optionImages']==r['ordered_option_figures']==expected_options
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==4
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Modern Physics I p.10: seven reviewed cards, four ordered figures and two holds; production unverified')
if __name__=='__main__':main()
