#!/usr/bin/env python3
"""Pin reviewed Modern Physics I Exercise III PDF p.15: eight cards, one graph, one hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'
BANK='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex3z02.json'
REVIEW='pdf-modern1-ex3-page15-source-review.json';MANIFEST='pdf-modern1-ex3-page15-chapter-manifest.json'
CH='Dual Nature of Radiation and Matter';KEY=[1,1,1,2,3,3,3,2,4]
CODES=['MP0122','MP0123','MP0124','MP0125','MP0127','MP0128','MP0129','MP0064','MP0065']
EXPECTED_DIGEST='18c9e20e2e69e9e900127b4350372086cfebd5b2fc7982e84bef7df21b48031a'
EXPECTED_FIGURES={'q11-stopping-graph': 'b07d4e1b193a81755e9aed6a45343197b3b43940c3731b7ed301db491508f9e5'}

def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][9:18]==KEY and sec['candidate_key_cells']==29 and sec['printed_key_pdf_page']==17
 assert review['printed_key_pdf_page']==17 and review['source_question_pdf_pages']==[15]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[17] and set(review['held_source_questions'])=={'17'} and review['held_source_questions']['17']['printed_key']==2
 assert len(idx['files'])>=495 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=107
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex3' and bank['sourceId']=='allen-pdf-modern1'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 assert [q['no'] for q in questions]==[10,11,12,13,14,15,16,18]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex3-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-10]
  assert q['id']==q['qKey']==r['id']==f'physics-dual-nature-pdf-ex3-q{n:03}'
  assert q['source']=='allen-pdf-modern1' and q['sourcePage']==r['pdf_page']==15 and r['publisher_code']==CODES[n-10]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-')]
  assert q['img']==r['stem_figures']==expected
  expected_options=[[],[],[],[]]
  assert q['optionImages']==r['ordered_option_figures']==expected_options
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==1
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Modern Physics I p.15: eight reviewed cards, one graph and one hold; production unverified')
if __name__=='__main__':main()
