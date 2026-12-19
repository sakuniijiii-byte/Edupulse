#!/usr/bin/env python3
"""Pin reviewed Modern Physics I Exercise I PDF p.8: 10 cards, no figures, 2 holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'
BANK='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex1z07.json'
REVIEW='pdf-modern1-ex1-page8-source-review.json';MANIFEST='pdf-modern1-ex1-page8-chapter-manifest.json'
CH='Dual Nature of Radiation and Matter';KEY=[1, 4, 1, 4, 4, 2, 3, 2, 1, 2, 1, 1]
CODES=['MP0059', 'MP0060', 'MP0061', 'MP0062', 'MP0063', 'MP0082', 'MP0089', 'MP0041', 'MP0054', 'MP0058', 'MP0344', 'MP0345']
EXPECTED_DIGEST='5ec081c5eb660cc2585a8fe6dc7e04845e4b22769478c62d62dfe552fcc79818'
EXPECTED_FIGURES={}

def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][59:71]==KEY and sec['candidate_key_cells']==77 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[8]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[62, 66] and set(review['held_source_questions'])=={'66', '62'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (62, 66)]==[1, 3]
 assert len(idx['files'])>=488 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=61
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-modern1'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==10 and manifest['new_ordered_choices']==40
 assert [q['no'] for q in questions]==[60, 61, 63, 64, 65, 67, 68, 69, 70, 71]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-60]
  assert q['id']==q['qKey']==r['id']==f'physics-dual-nature-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-modern1' and q['sourcePage']==r['pdf_page']==8 and r['publisher_code']==CODES[n-60]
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
 print('PASS Modern Physics I p.8: 10 reviewed cards and 2 holds; production unverified')
if __name__=='__main__':main()
