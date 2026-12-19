#!/usr/bin/env python3
"""Pin reviewed Modern Physics I Exercise I PDF p.5: six cards, four ordered option figures, two holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'
BANK='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex1z04.json'
REVIEW='pdf-modern1-ex1-page5-source-review.json';MANIFEST='pdf-modern1-ex1-page5-chapter-manifest.json'
CH='Dual Nature of Radiation and Matter';KEY=[2,1,3,3,3,4,1,3]
CODES=['MP0014','MP0015','MP0018','MP0019','MP0026','MP0027','MP0028','MP0070']
EXPECTED_DIGEST='b5437015b7a7439003136c2ee8d9205c4e1fc5448a80df6b7c9ca6a0a6b66c51'
EXPECTED_FIGURES={'q35-graph1': 'abfae4514283b306977555fc999ecad130046afa4d4f4a390207823a97b79aba', 'q35-graph2': '80f4fd34795ddb5884c93e4193840291d78ef46b55c5738adae10cb8510a1831', 'q35-graph3': '97d12bb81db63d358a8b5d0b17bdf1f957cb45f65d2588a9d97504d8735c82a0', 'q35-graph4': '6c97986cba1e9e878c7b1a9d6ff82d8a471f4f226bc8a9cc877197b1e3472569'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][30:38]==KEY and sec['candidate_key_cells']==77 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[5]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[33,36] and set(review['held_source_questions'])=={'33','36'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (33,36)]==[3,4]
 assert len(idx['files'])>=485 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=32
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-modern1'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==6 and manifest['new_ordered_choices']==24
 assert [q['no'] for q in questions]==[31,32,34,35,37,38]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-31]
  assert q['id']==q['qKey']==r['id']==f'physics-dual-nature-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-modern1' and q['sourcePage']==r['pdf_page']==5 and r['publisher_code']==CODES[n-31]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[]
  assert q['img']==r['stem_figures']==expected
  expected_options=[[figs[f'q35-graph{k}']] for k in range(1,5)] if n==35 else [[],[],[],[]]
  assert q['optionImages']==r['ordered_option_figures']==expected_options
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==4
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Modern Physics I p.5: six reviewed cards, four ordered figures and two holds; production unverified')
if __name__=='__main__':main()
