#!/usr/bin/env python3
"""Guard Ray Optics PDF p.5 local release, ten ordered cards with option graphs."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='RAY OPTICS PDF (1).pdf'
BANK='physics-ray-optics-and-optical-instruments-allen-pdf-ray-optics-ex1z04.json'
REVIEW='pdf-ray-optics-ex1-page5-source-review.json';MANIFEST='pdf-ray-optics-ex1-page5-chapter-manifest.json'
CH='Ray Optics and Optical Instruments';KEY=[4,2,2,4,1,3,1,2,2,1]
CODES=['GO0104','GO0043','GO0044','GO0045','GO0046','GO0047','GO0048','GO0049','GO0050','GO0051']
EXPECTED_DIGEST='05867780bd50b16a12d57b47186c54522b8a8644ca79294505982ebf80bdff46'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][38:48]==KEY and sec['candidate_key_cells']==91 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[5]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(idx['files'])>=434 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=47
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==10 and manifest['new_ordered_choices']==40
 assert [q['no'] for q in questions]==list(range(39,49))
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-ray-optics-and-optical-instruments-ex1-'+name+'.png' for name in ['q47-prism-path','q48-option1','q48-option2','q48-option3','q48-option4']}
 figure_sha={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-39]
  assert q['id']==q['qKey']==r['id']==f'physics-ray-optics-and-optical-instruments-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-ray-optics' and q['sourcePage']==r['pdf_page']==5 and r['publisher_code']==CODES[n-39]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert q['img']==r['stem_figures']==([figs['q47-prism-path']] if n==47 else [])
  assert q['optionImages']==r['ordered_option_figures']==([[figs[f'q48-option{i}']] for i in range(1,5)] if n==48 else [[],[],[],[]])
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs and review['figure_sha256']==figure_sha
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==5
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Ray Optics Exercise I p.5: 10 reviewed cards, one diagram and four ordered graphs; production unverified')
if __name__=='__main__':main()
