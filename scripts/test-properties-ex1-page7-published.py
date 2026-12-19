#!/usr/bin/env python3
"""Pin reviewed Properties of Matter Exercise I PDF p.7: ten cards, one figure, two holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'
BANK='physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z04.json'
REVIEW='pdf-properties-ex1-page7-source-review.json';MANIFEST='pdf-properties-ex1-page7-chapter-manifest.json'
CH='Mechanical Properties of Fluids';KEY=[1,3,1,3,4,2,2,3,1,1,1,2]
CODES=['FL0061','FL0062','FL0063','FL0064','FL0065','FL0066','FL0067','FL0068','FL0069','FL0070','FL0071','FL0072']
EXPECTED_DIGEST='7cf68de3013784d21034500fa71f91976fbc89a81a50fe8280411ae730a64463'
EXPECTED_FIGURES={'q67-film-slider': '60e74cea1140b0de6fdae4e95efb0bfab3beddc6d15ecbd13d921118d30f0d53'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][57:69]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 assert review['printed_key_pdf_page']==11 and review['source_question_pdf_pages']==[7]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[60,64] and set(review['held_source_questions'])=={'60','64'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (60,64)]==[1,2]
 assert len(idx['files'])>=504 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=36
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-properties'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==10 and manifest['new_ordered_choices']==40
 assert [q['no'] for q in questions]==[58,59,61,62,63,65,66,67,68,69]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-58]
  assert q['id']==q['qKey']==r['id']==f'physics-properties-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-properties' and q['sourcePage']==r['pdf_page']==7 and r['publisher_code']==CODES[n-58]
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
 print('PASS Properties of Matter I p.7: ten reviewed cards, one figure and two holds; production unverified')
if __name__=='__main__':main()
