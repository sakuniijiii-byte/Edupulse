#!/usr/bin/env python3
"""Pin reviewed Semiconductor Exercise II PDF p.12: three cards, one figure and six documented holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex2z03.json'
REVIEW='pdf-semiconductor-ex2-page12-source-review.json';MANIFEST='pdf-semiconductor-ex2-page12-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[2,1,3,1,2,4,3,1,3]
CODES=['SC0267','SC0268','SC0270','SC0271','SC0272','SC0273','SC0275','SC0276','SC0277']
EXPECTED_DIGEST='ce7ee90464365c58f227216aec41ddf0d5e6a81b54b24fc1e0339c198b8a0cdc'
EXPECTED_FIGURES={'q17-led-parallel-switches': '4514e579c26fc1246553fd068f5efc7383c06e6e50700acc105ffe052d23e165'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][15:24]==KEY and sec['candidate_key_cells']==40 and sec['printed_key_pdf_page']==15
 assert review['printed_key_pdf_page']==15 and review['source_question_pdf_pages']==[12]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[18,20,21,22,23,24] and set(review['held_source_questions'])=={'18','20','21','22','23','24'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (18,20,21,22,23,24)]==[3,2,4,3,1,3] and 'geometry' in review['held_source_questions']['24']['reason']
 assert len(idx['files'])>=457 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=88
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex2' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==3 and manifest['new_ordered_choices']==12
 assert [q['no'] for q in questions]==[16,17,19]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex2-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-16]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex2-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==12 and r['publisher_code']==CODES[n-16]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-') and '-option' not in name]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==1
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor II p.12: three reviewed cards, one circuit and six holds; production unverified')
if __name__=='__main__':main()
