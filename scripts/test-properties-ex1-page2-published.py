#!/usr/bin/env python3
"""Pin reviewed Properties of Matter Exercise I PDF p.2: nine cards, one figure, one hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'
BANK='physics-mechanical-properties-of-solids-allen-pdf-properties-ex1z01.json'
REVIEW='pdf-properties-ex1-page2-source-review.json';MANIFEST='pdf-properties-ex1-page2-chapter-manifest.json'
CH='Mechanical Properties of Solids';KEY=[4,2,3,1,1,3,1,2,1,4]
CODES=['FL0001','FL0002','FL0003','FL0004','FL0005','FL0006','FL0007','FL0008','FL0009','FL0010']
EXPECTED_DIGEST='a656075d296d55a5254075461b950511e0fb2117dc6c1cab0141052fe5952ce0'
EXPECTED_FIGURES={'q04-load-extension': '562d51b644dc35878644406838f6ceaf02fe4830de608ebe0093e7febf39a26b'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][:10]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 assert review['printed_key_pdf_page']==11 and review['source_question_pdf_pages']==[2]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[5] and set(review['held_source_questions'])=={'5'} and review['held_source_questions']['5']['printed_key']==1
 assert len(idx['files'])>=498 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=9
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-properties'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==9 and manifest['new_ordered_choices']==36
 assert [q['no'] for q in questions]==[1,2,3,4,6,7,8,9,10]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-mechanical-properties-of-solids-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-1]
  assert q['id']==q['qKey']==r['id']==f'physics-properties-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-properties' and q['sourcePage']==r['pdf_page']==2 and r['publisher_code']==CODES[n-1]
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
 print('PASS Properties of Matter I p.2: nine reviewed cards, one figure and one hold; production unverified')
if __name__=='__main__':main()
