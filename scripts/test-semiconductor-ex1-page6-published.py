#!/usr/bin/env python3
"""Pin reviewed Semiconductor Exercise I PDF p.6: eleven cards and three source diagrams."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex1z05.json'
REVIEW='pdf-semiconductor-ex1-page6-source-review.json';MANIFEST='pdf-semiconductor-ex1-page6-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[3,1,4,2,3,1,1,2,2,4,1]
CODES=['SC0041','SC0042','SC0043','SC0044','SC0046','SC0047','SC0045','SC0048','SC0049','SC0050','SC0132']
EXPECTED_DIGEST='f4aa0ea0db02b0b59f9286258b61e879de550b0c85d5ea9ee6642bc916214eb6'
EXPECTED_FIGURES={'q50-bridge': '7bee75e7a3276293d794f1793c45fbc46cc5594f2f9b78594347354fb384f8c9', 'q52-zener-load': 'a46bc3ca7cd08d96252ff87d498c8bb1130082376f5cf45d86169fba1dd62c7a', 'q53-zener-regulator': 'd9ee7e9b0bef27fcf681c87fe7de16074ed5b4850d13639ad194f9842cb7bc65'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][42:53]==KEY and sec['candidate_key_cells']==87 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[6]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(idx['files'])>=451 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=46
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==11 and manifest['new_ordered_choices']==44
 assert [q['no'] for q in questions]==list(range(43,54))
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-43]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==6 and r['publisher_code']==CODES[n-43]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n}-')]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==3
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor I p.6: eleven reviewed cards and three source diagrams; production unverified')
if __name__=='__main__':main()
