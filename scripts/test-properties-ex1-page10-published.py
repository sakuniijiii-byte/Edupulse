#!/usr/bin/env python3
"""Pin reviewed Properties of Matter Exercise I PDF p.10: nine cards, no figures, two holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'
BANK='physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z07.json'
REVIEW='pdf-properties-ex1-page10-source-review.json';MANIFEST='pdf-properties-ex1-page10-chapter-manifest.json'
CH='Mechanical Properties of Fluids';KEY=[1,2,1,1,3,2,4,1,4,4,1]
CODES=['FL0098','FL0099','FL0100','FL0101','FL0102','FL0103','FL0104','FL0105','FL0106','FL0107','FL0108']
EXPECTED_DIGEST='480ba180909dd50a22bb947c1e5c203f33cf3f5e08e71bdfd9b2807d4f485261'
EXPECTED_FIGURES={}

def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][95:106]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 assert review['printed_key_pdf_page']==11 and review['source_question_pdf_pages']==[10]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[100,102] and set(review['held_source_questions'])=={'100','102'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (100,102)]==[3,4]
 assert len(idx['files'])>=507 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=65
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-properties'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==9 and manifest['new_ordered_choices']==36
 assert [q['no'] for q in questions]==[96,97,98,99,101,103,104,105,106]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-96]
  assert q['id']==q['qKey']==r['id']==f'physics-properties-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-properties' and q['sourcePage']==r['pdf_page']==10 and r['publisher_code']==CODES[n-96]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-')]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==0
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Properties of Matter I p.10: nine reviewed cards and two holds; production unverified')
if __name__=='__main__':main()
