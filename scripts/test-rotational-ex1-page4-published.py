#!/usr/bin/env python3
"""Pin reviewed Rotational Motion Exercise I PDF p.4: thirteen cards, two figures, no holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Rotational Motion - Exercise (1).pdf'
BANK='physics-rotational-motion-allen-pdf-rotational-ex1z03.json'
REVIEW='pdf-rotational-ex1-page4-source-review.json';MANIFEST='pdf-rotational-ex1-page4-chapter-manifest.json'
CH='Rotational Motion';KEY=[1,2,2,2,2,2,3,4,2,4,4,2,3]
CODES=[f'RT{n:04}' for n in range(25,38)]
EXPECTED_DIGEST='19cd6cbfdba172de8c73b84cedc55b4872746fdb955c100a1dc29fc06cd14880'
EXPECTED_FIGURES={'q29-equilateral-masses': '0079e5a373d78d4e187f5d5684a7d4aa1d5d2df6bd6a4ed701f1c5eb13860cd9', 'q34-rectangle-axes': '449bc3f08a267af52a5e06880b36be6f41663ce0b6de2f77c9a0c1e3a158319f'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][24:37]==KEY and sec['candidate_key_cells']==112 and sec['printed_key_pdf_page']==11
 assert review['printed_key_pdf_page']==11 and review['source_question_pdf_pages']==[4]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(idx['files'])>=467 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=37
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-rotational-motion'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==13 and manifest['new_ordered_choices']==52
 assert [q['no'] for q in questions]==list(range(25,38))
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-rotational-motion-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-25]
  assert q['id']==q['qKey']==r['id']==f'physics-rotational-motion-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-rotational-motion' and q['sourcePage']==r['pdf_page']==4 and r['publisher_code']==CODES[n-25]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-')]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==2
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Rotational Motion I p.4: thirteen reviewed cards and two figures; production unverified')
if __name__=='__main__':main()
