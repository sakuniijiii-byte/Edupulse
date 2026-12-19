#!/usr/bin/env python3
"""Pin reviewed Semiconductor Exercise III PDF p.19: three cards, three figures and three duplicate holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex3z04.json'
REVIEW='pdf-semiconductor-ex3-page19-source-review.json';MANIFEST='pdf-semiconductor-ex3-page19-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[1,4,4,3,1,3]
CODES=['SC0232','SC0233','SC0234','SC0235','SC0236','SC0144']
EXPECTED_DIGEST='05bd5ea7e66cb84096d50008f3322545fb9810f9ff710882d58a1a115b8e8946'
EXPECTED_FIGURES={'q27-network': '3364cdccf9a4172be92b99bafbf30da70555a84da89ae28e64f26b5fe7521931', 'q29-and-absorption': '581bf7d1bb025d43a9137ce85c9a042a0571f74e00bfb07ef1a0669cd189e031', 'q30-timed-waveforms': '9aefac587e0380ac182b2a5c04257c0e2135b62d90f2ce55b7c82b2804baceac'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][24:30]==KEY and sec['candidate_key_cells']==30 and sec['printed_key_pdf_page']==19
 assert review['printed_key_pdf_page']==19 and review['source_question_pdf_pages']==[19]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[25,26,28] and set(review['held_source_questions'])=={'25','26','28'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (25,26,28)]==[1,4,3]
 assert len(idx['files'])>=464 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=119
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex3' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==3 and manifest['new_ordered_choices']==12
 assert [q['no'] for q in questions]==[27,29,30]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex3-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-25]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex3-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==19 and r['publisher_code']==CODES[n-25]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-') and '-option' not in name]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==3
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor III p.19: three reviewed cards, three figures and three holds; production unverified')
if __name__=='__main__':main()
