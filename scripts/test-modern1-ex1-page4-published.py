#!/usr/bin/env python3
"""Pin reviewed Modern Physics I Exercise I PDF p.4: five cards, one figure, three holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'
BANK='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex1z03.json'
REVIEW='pdf-modern1-ex1-page4-source-review.json';MANIFEST='pdf-modern1-ex1-page4-chapter-manifest.json'
CH='Dual Nature of Radiation and Matter';KEY=[2,2,2,4,1,4,1,2]
CODES=['MP0011','MP0013','MP0017','MP0024','MP0025','MP0071','MP0010','MP0012']
EXPECTED_DIGEST='ad80c7df50d14baba1da18c9179bf96044d072590a15f24fd850320b484e4e39'
EXPECTED_FIGURES={'q24-stopping-potential-graphs': '7a6137240b35f46c8f4e0922c4aa4c65383996d0a55f966324494923c7d5f3ae'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][22:30]==KEY and sec['candidate_key_cells']==77 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[4]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[26,27,28] and set(review['held_source_questions'])=={'26','27','28'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (26,27,28)]==[4,1,4]
 assert len(idx['files'])>=484 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=26
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-modern1'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==5 and manifest['new_ordered_choices']==20
 assert [q['no'] for q in questions]==[23,24,25,29,30]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-23]
  assert q['id']==q['qKey']==r['id']==f'physics-dual-nature-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-modern1' and q['sourcePage']==r['pdf_page']==4 and r['publisher_code']==CODES[n-23]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-')]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==1
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Modern Physics I p.4: five reviewed cards, one figure and three holds; production unverified')
if __name__=='__main__':main()
