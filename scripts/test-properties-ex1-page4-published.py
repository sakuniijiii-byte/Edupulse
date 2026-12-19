#!/usr/bin/env python3
"""Pin source-reviewed Properties Exercise I p.4 mixed solids/fluids release."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'
SOLID='Mechanical Properties of Solids';FLUID='Mechanical Properties of Fluids'
BANKS={SOLID:'physics-mechanical-properties-of-solids-allen-pdf-properties-ex1z03.json',FLUID:'physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z01.json'}
REVIEW='pdf-properties-ex1-page4-source-review.json';MANIFEST='pdf-properties-ex1-page4-chapter-manifest.json'
KEY=[2,3,3,3,4,1,2,4];CODES=['FL0028','FL0029','FL0030','FL0031','FL0032','FL0033','FL0034','FL0035']
EXPECTED_DIGEST='a788583ccf2d5c90ee2d7d06eecf8fb12fdfc6428dc7ae394dc16b1a325c56d0'
EXPECTED_FIGURES={'q26-vessels': 'b8fc06e3c7a11ad9974c0882e9ad0cc5f29bb3fd38e5418ad89070dda2e2d125', 'q28-two-balances': '0b834ede6f16fc8cac3a9de3c21ca61ff94aac72fad7935c897c90fc1676e057', 'q29-liquid-interface': '124096fda8211a563485fc7b7ab253490c4fbd692bffe45370de2c7c33f41fe5', 'q32-coin-block': '23246a9c3de06086d310d92aab69c7bbd85cab0141a93a13e1f6971205534ece'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][24:32]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 assert review['printed_key_pdf_page']==11 and review['source_question_pdf_pages']==[4]
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(idx['files'])>=501 and idx['chapterCounts']['Physics|'+SOLID]>=21 and idx['chapterCounts']['Physics|'+FLUID]>=7
 questions=[]
 for chapter,name in BANKS.items():
  assert idx['files'].count(name)==1
  bank=json.loads((D/name).read_text())
  assert bank['chapter']==chapter and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-properties'
  questions.extend(bank['questions'])
 questions.sort(key=lambda q:q['no']);rows=review['questions']
 assert len(questions)==len(rows)==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 assert [q['no'] for q in questions]==list(range(25,33))
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-25];ch=SOLID if n==25 else FLUID
  assert q['id']==q['qKey']==r['id']==f'physics-properties-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-properties' and q['sourcePage']==r['pdf_page']==4 and r['publisher_code']==CODES[n-25]
  assert q['c']==r['chapter']==ch and q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-')]
  assert q['img']==r['stem_figures']==expected and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img']) for q in questions)==4
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Properties I p.4: eight cards, two chapters, four source figures; production unverified')
if __name__=='__main__':main()
