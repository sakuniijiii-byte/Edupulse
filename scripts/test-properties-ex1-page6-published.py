#!/usr/bin/env python3
"""Pin reviewed Properties of Matter Exercise I PDF p.6: nine cards, five figures, three holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'
BANK='physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z03.json'
REVIEW='pdf-properties-ex1-page6-source-review.json';MANIFEST='pdf-properties-ex1-page6-chapter-manifest.json'
CH='Mechanical Properties of Fluids';KEY=[1,1,1,3,4,1,1,4,4,1,1,1]
CODES=['FL0049','FL0050','FL0051','FL0052','FL0053','FL0054','FL0055','FL0056','FL0057','FL0058','FL0059','FL0060']
EXPECTED_DIGEST='955853a94d093f55b96ca8884fab319718535113483f105fbf19fc1938dff646'
EXPECTED_FIGURES={'q46-duct': '35d308a3e58649ea2d66f82293b4d0630b2c8d6ec5082ec3bf4578d278a03f36', 'q46-graph1': '765cf577db2750b50a09ddac3793e8f3d83b29034c6554aaa65a950285cd8b92', 'q46-graph2': '7624abf4be61de467156be95479ff3d69db0f6290f5d7090ca58edb1e94cc7c8', 'q46-graph3': '98a1adbeb3bb86291d06853fd8f7a628f72f1babe0e76862a6456e483750c259', 'q46-graph4': '9cf73ba19f09ccaf290d3fb0516aadb2d8dac7d0a7088173c7c61de5eba526ae'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][45:57]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 assert review['printed_key_pdf_page']==11 and review['source_question_pdf_pages']==[6]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[50,55,56] and set(review['held_source_questions'])=={'50','55','56'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (50,55,56)]==[4,1,1]
 assert len(idx['files'])>=503 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=26
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-properties'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==9 and manifest['new_ordered_choices']==36
 assert [q['no'] for q in questions]==[46,47,48,49,51,52,53,54,57]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-46]
  assert q['id']==q['qKey']==r['id']==f'physics-properties-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-properties' and q['sourcePage']==r['pdf_page']==6 and r['publisher_code']==CODES[n-46]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs['q46-duct']] if n==46 else []
  assert q['img']==r['stem_figures']==expected
  expected_options=[[figs[f'q46-graph{k}']] for k in range(1,5)] if n==46 else [[],[],[],[]]
  assert q['optionImages']==r['ordered_option_figures']==expected_options
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==5
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Properties of Matter I p.6: nine reviewed cards, five figures and three holds; production unverified')
if __name__=='__main__':main()
