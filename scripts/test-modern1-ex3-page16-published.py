#!/usr/bin/env python3
"""Pin reviewed Modern Physics I Exercise III PDF p.16: eight cards, one graph, one hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'
BANK='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex3z03.json'
REVIEW='pdf-modern1-ex3-page16-source-review.json';MANIFEST='pdf-modern1-ex3-page16-chapter-manifest.json'
CH='Dual Nature of Radiation and Matter';KEY=[2,3,2,3,2,2,3,1,3]
CODES=['MP0069','MP0073','MP0074','MP0076','MP0080','MP0083','MP0084','MP0085','MP0086']
EXPECTED_DIGEST='80aec0bb17b6aabfc24ee1d2b266bfb1760c0ecbe17b25a3960fd8b8b308f996'
EXPECTED_FIGURES={'q20-three-curves': 'f768c7921623e6ab3f45a8f640879aed0d70518cc4bebd5bc465f4fc60e25cf7'}

def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][18:27]==KEY and sec['candidate_key_cells']==29 and sec['printed_key_pdf_page']==17
 assert review['printed_key_pdf_page']==17 and review['source_question_pdf_pages']==[16]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[19] and set(review['held_source_questions'])=={'19'} and review['held_source_questions']['19']['printed_key']==2
 assert len(idx['files'])>=496 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=115
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex3' and bank['sourceId']=='allen-pdf-modern1'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 assert [q['no'] for q in questions]==[20,21,22,23,24,25,26,27]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex3-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-19]
  assert q['id']==q['qKey']==r['id']==f'physics-dual-nature-pdf-ex3-q{n:03}'
  assert q['source']=='allen-pdf-modern1' and q['sourcePage']==r['pdf_page']==16 and r['publisher_code']==CODES[n-19]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-')]
  assert q['img']==r['stem_figures']==expected
  expected_options=[[],[],[],[]]
  assert q['optionImages']==r['ordered_option_figures']==expected_options
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==1
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Modern Physics I p.16: eight reviewed cards, one graph and one hold; production unverified')
if __name__=='__main__':main()
