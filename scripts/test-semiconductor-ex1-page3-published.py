#!/usr/bin/env python3
"""Guard source-reviewed Semiconductor Exercise I PDF p.3, eight cards and four holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex1z02.json'
REVIEW='pdf-semiconductor-ex1-page3-source-review.json';MANIFEST='pdf-semiconductor-ex1-page3-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[1,2,1,4,1,1,3,3,1,1,2,4]
CODES=['SC0009','SC0010','SC0012','SC0013','SC0014','SC0015','SC0016','SC0017','SC0018','SC0019','SC0020','SC0021']
EXPECTED_DIGEST='d3511eee5bf8d66cc6bc231ce100672183d33ba1b8191a18158a84416ca3d879'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][9:21]==KEY and sec['candidate_key_cells']==87 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[3]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[13,16,20,21] and set(review['held_source_questions'])=={'13','16','20','21'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (13,16,20,21)]==[4,3,2,4]
 assert len(idx['files'])>=448 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=17
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 assert [q['no'] for q in questions]==[10,11,12,14,15,17,18,19]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-10]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==3 and r['publisher_code']==CODES[n-10]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert q['img']==r['stem_figures']==[]
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==0
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor I p.3: eight reviewed cards and four documented holds; production unverified')
if __name__=='__main__':main()
