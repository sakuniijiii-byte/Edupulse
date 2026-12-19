#!/usr/bin/env python3
"""Pin source-reviewed Properties Exercise II p.12 mixed solids/fluids release."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'
SOLID='Mechanical Properties of Solids';FLUID='Mechanical Properties of Fluids'
BANKS={SOLID:'physics-mechanical-properties-of-solids-allen-pdf-properties-ex2z01.json',FLUID:'physics-mechanical-properties-of-fluids-allen-pdf-properties-ex2z01.json'}
REVIEW='pdf-properties-ex2-page12-source-review.json';MANIFEST='pdf-properties-ex2-page12-chapter-manifest.json'
KEY=[2,3,2,2,3,3,3,2,4];CODES=['FL0119','FL0120','FL0121','FL0122','FL0123','FL0124','FL0125','WE0089','FL0129']
EXPECTED_DIGEST='c1fb5190c568425ce643acbee57d6a64ad692314885e577a0136c3cd430f8950'
EXPECTED_FIGURES={}

def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][:9]==KEY and sec['candidate_key_cells']==42 and sec['printed_key_pdf_page']==16
 assert review['printed_key_pdf_page']==16 and review['source_question_pdf_pages']==[12]
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert manifest['held_questions']==[1,5,9] and set(review['held_source_questions'])=={'1','5','9'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (1,5,9)]==[2,3,4]
 assert len(idx['files'])>=510 and idx['chapterCounts']['Physics|'+SOLID]>=22 and idx['chapterCounts']['Physics|'+FLUID]>=71
 questions=[]
 for chapter,name in BANKS.items():
  assert idx['files'].count(name)==1
  bank=json.loads((D/name).read_text())
  assert bank['chapter']==chapter and bank['sourcePdf']==PDF and bank['exercise']=='ex2' and bank['sourceId']=='allen-pdf-properties'
  questions.extend(bank['questions'])
 questions.sort(key=lambda q:q['no']);rows=review['questions']
 assert len(questions)==len(rows)==manifest['new_questions']==6 and manifest['new_ordered_choices']==24
 assert [q['no'] for q in questions]==[2,3,4,6,7,8]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex2-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-1];ch=SOLID if n==6 else FLUID
  assert q['id']==q['qKey']==r['id']==f'physics-properties-pdf-ex2-q{n:03}'
  assert q['source']=='allen-pdf-properties' and q['sourcePage']==r['pdf_page']==12 and r['publisher_code']==CODES[n-1]
  assert q['c']==r['chapter']==ch and q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-')]
  assert q['img']==r['stem_figures']==expected and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img']) for q in questions)==0
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Properties II p.12: six cards, two chapters, three holds; production unverified')
if __name__=='__main__':main()
