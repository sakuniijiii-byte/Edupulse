#!/usr/bin/env python3
"""Guard source-reviewed Semiconductor Exercise I PDF p.2, nine cards and five figures."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex1z01.json'
REVIEW='pdf-semiconductor-ex1-page2-source-review.json';MANIFEST='pdf-semiconductor-ex1-page2-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[2,2,3,2,2,4,2,3,2]
CODES=['SC0001','SC0002','SC0003','SC0004','SC0005','SC0006','SC0118','SC0007','SC0008']
EXPECTED_DIGEST='f1327cdf9e3d698ba5aecc4d07276629be0b2ae147462813459406f1c203a42b'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][:9]==KEY and sec['candidate_key_cells']==87 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[2]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(idx['files'])>=447 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=9
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==9 and manifest['new_ordered_choices']==36
 assert [q['no'] for q in questions]==list(range(1,10))
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex1-'+name+'.png' for name in ('q05-option1','q05-option2','q05-option3','q05-option4','q07-carrier-bands')}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-1]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==2 and r['publisher_code']==CODES[n-1]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert q['img']==r['stem_figures']==([figs['q07-carrier-bands']] if n==7 else [])
  assert q['optionImages']==r['ordered_option_figures']==([[figs[f'q05-option{i}']] for i in range(1,5)] if n==5 else [[],[],[],[]])
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==5
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor I p.2: nine reviewed cards, four ordered graphic choices and one band diagram; production unverified')
if __name__=='__main__':main()
