#!/usr/bin/env python3
"""Pin reviewed Properties of Matter Exercise I PDF p.9: eight cards, one figure, five holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'
BANK='physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z06.json'
REVIEW='pdf-properties-ex1-page9-source-review.json';MANIFEST='pdf-properties-ex1-page9-chapter-manifest.json'
CH='Mechanical Properties of Fluids';KEY=[1,4,4,4,3,1,2,1,2,2,3,2,1]
CODES=['FL0085','FL0086','FL0087','FL0088','FL0089','FL0090','FL0091','FL0092','FL0093','FL0094','FL0095','FL0096','FL0097']
EXPECTED_DIGEST='18b8b0f9d835ce67658edc2c26dea5c5d131f25d53e0718c3932e8d66e06760e'
EXPECTED_FIGURES={'q89-bubbles-common-surface': '8ec49034dc3f2d699ce8ca58152bab40435a2f6cdeb607fd92fcf2f659931f92'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][82:95]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 assert review['printed_key_pdf_page']==11 and review['source_question_pdf_pages']==[9]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[84,90,93,94,95] and set(review['held_source_questions'])=={'84','90','93','94','95'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (84,90,93,94,95)]==[4,1,3,2,1]
 assert len(idx['files'])>=506 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=56
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-properties'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 assert [q['no'] for q in questions]==[83,85,86,87,88,89,91,92]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-83]
  assert q['id']==q['qKey']==r['id']==f'physics-properties-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-properties' and q['sourcePage']==r['pdf_page']==9 and r['publisher_code']==CODES[n-83]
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
 print('PASS Properties of Matter I p.9: eight reviewed cards, one figure and five holds; production unverified')
if __name__=='__main__':main()
