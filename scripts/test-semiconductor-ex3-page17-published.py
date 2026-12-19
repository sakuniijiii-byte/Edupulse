#!/usr/bin/env python3
"""Pin reviewed Semiconductor Exercise III PDF p.17: five cards, two figures and three documented holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex3z02.json'
REVIEW='pdf-semiconductor-ex3-page17-source-review.json';MANIFEST='pdf-semiconductor-ex3-page17-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[4,2,1,3,4,2,2,2]
CODES=['SC0210','SC0213','SC0214','SC0215','SC0219','SC0220','SC0221','SC0223']
EXPECTED_DIGEST='306d4a77f8740047c0bd17bbc3b68fa86595677edbf30b3728116168c22fbb0e'
EXPECTED_FIGURES={'q14-anti-parallel-silicon': '5da61359c6e3ad2820e4e4735b534ed124127a59c12f3cb2456a58ff92bfc7b1', 'q15-three-branch-diodes': '24d3d99ae8d08918dbb79522e83ee419ba2faa51a9ca491de93aa851a36fc25d'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][7:15]==KEY and sec['candidate_key_cells']==30 and sec['printed_key_pdf_page']==19
 assert review['printed_key_pdf_page']==19 and review['source_question_pdf_pages']==[17]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[10,11,12] and set(review['held_source_questions'])=={'10','11','12'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (10,11,12)]==[1,3,4]
 assert len(idx['files'])>=462 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=111
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex3' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==5 and manifest['new_ordered_choices']==20
 assert [q['no'] for q in questions]==[8,9,13,14,15]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex3-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-8]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex3-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==17 and r['publisher_code']==CODES[n-8]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-') and '-option' not in name]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==2
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor III p.17: five reviewed cards, two figures and three holds; production unverified')
if __name__=='__main__':main()
