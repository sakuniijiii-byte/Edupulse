#!/usr/bin/env python3
"""Pin reviewed Properties of Matter Exercise I PDF p.3: eleven cards, one figure, three holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'
BANK='physics-mechanical-properties-of-solids-allen-pdf-properties-ex1z02.json'
REVIEW='pdf-properties-ex1-page3-source-review.json';MANIFEST='pdf-properties-ex1-page3-chapter-manifest.json'
CH='Mechanical Properties of Solids';KEY=[1,1,2,3,2,3,1,4,1,2,2,4,3,2]
CODES=['FL0011','FL0012','FL0013','FL0014','FL0015','FL0016','FL0018','FL0020','FL0022','FL0023','FL0024','FL0025','FL0026','FL0027']
EXPECTED_DIGEST='09248e2b11a38d92abbd8e9a6cf4c7e29203bc00cb36ee24c373a609d5c97a12'
EXPECTED_FIGURES={'q17-load-elongation': '0b00851c2bf5f89b119bffd5ec02565835522c27b40bdc752e1769b78655248f'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][10:24]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 assert review['printed_key_pdf_page']==11 and review['source_question_pdf_pages']==[3]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[12,13,18] and set(review['held_source_questions'])=={'12','13','18'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (12,13,18)]==[1,2,4]
 assert len(idx['files'])>=499 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=20
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-properties'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==11 and manifest['new_ordered_choices']==44
 assert [q['no'] for q in questions]==[11,14,15,16,17,19,20,21,22,23,24]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-mechanical-properties-of-solids-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-11]
  assert q['id']==q['qKey']==r['id']==f'physics-properties-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-properties' and q['sourcePage']==r['pdf_page']==3 and r['publisher_code']==CODES[n-11]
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
 print('PASS Properties of Matter I p.3: eleven reviewed cards, one figure and three holds; production unverified')
if __name__=='__main__':main()
