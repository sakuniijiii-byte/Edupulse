#!/usr/bin/env python3
"""Pin reviewed Properties of Matter Exercise I PDF p.5: ten cards, no figures, three holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'
BANK='physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z02.json'
REVIEW='pdf-properties-ex1-page5-source-review.json';MANIFEST='pdf-properties-ex1-page5-chapter-manifest.json'
CH='Mechanical Properties of Fluids';KEY=[3,2,1,3,3,3,1,3,3,1,1,4,3]
CODES=['FL0036','FL0037','FL0038','FL0039','FL0040','FL0041','FL0042','FL0043','FL0044','FL0045','FL0046','FL0047','FL0048']
EXPECTED_DIGEST='733c16cd62e8fdf2b5cdf412de66c7cdb073b7a5f90e144c613555bf4bd107b2'
EXPECTED_FIGURES={}

def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][32:45]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 assert review['printed_key_pdf_page']==11 and review['source_question_pdf_pages']==[5]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[39,41,42] and set(review['held_source_questions'])=={'39','41','42'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (39,41,42)]==[1,3,1]
 assert len(idx['files'])>=502 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=17
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-properties'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==10 and manifest['new_ordered_choices']==40
 assert [q['no'] for q in questions]==[33,34,35,36,37,38,40,43,44,45]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-33]
  assert q['id']==q['qKey']==r['id']==f'physics-properties-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-properties' and q['sourcePage']==r['pdf_page']==5 and r['publisher_code']==CODES[n-33]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-')]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==0
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Properties of Matter I p.5: ten reviewed cards and three holds; production unverified')
if __name__=='__main__':main()
