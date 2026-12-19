#!/usr/bin/env python3
"""Pin reviewed Semiconductor Exercise I PDF p.9: seven cards, seven figures and three duplicate holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex1z08.json'
REVIEW='pdf-semiconductor-ex1-page9-source-review.json';MANIFEST='pdf-semiconductor-ex1-page9-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[1,2,4,2,3,2,3,1,4,2]
CODES=['SC0101','SC0102','SC0103','SC0104','SC0105','SC0106','SC0107','SC0108','SC0109','SC0110']
EXPECTED_DIGEST='00a94f85bc9d0e92e192f4040d6c266daac3d65a657bf7769e5346fe93b73b69'
EXPECTED_FIGURES={'q78-network': '63a8161bcd5530537405701d39e6a9da79b55bc98de192b136022f334570c6c7', 'q78-option1': '348637c1d451f5e5a47dffeacfe819dd2cf91038678c810d860cd20725147411', 'q78-option2': '6195d07ad413e36aad3a0dc95e4822468187e3e87b19c92cf386d85ab26cf0bf', 'q78-option3': '83d649894b2c787e5a70b4c9439427673a199cc6125562af6d9180f6d273ccae', 'q78-option4': '22b59adad2eab015de1c51ffbdabc953cbb0898bdd942dd4c0b65f0d60eae48e', 'q79-boolean-source': '802e5667ef26a917a3d178ffbaa83236bbc19a986f56b8508e9bfb2ac599dd86', 'q82-gate-symbols': 'd5fd5afd81a1b55303711460ddb871d5761814f772348acd21e499813e174cbf'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][77:87]==KEY and sec['candidate_key_cells']==87 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[9]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[83,86,87] and set(review['held_source_questions'])=={'83','86','87'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (83,86,87)]==[2,4,2]
 assert len(idx['files'])>=454 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=71
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 assert [q['no'] for q in questions]==[78,79,80,81,82,84,85]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-78]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==9 and r['publisher_code']==CODES[n-78]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n}-') and '-option' not in name]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==([[figs[f'q78-option{i}']] for i in range(1,5)] if n==78 else [[],[],[],[]])
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==7
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor I p.9: seven reviewed cards, seven figures and three duplicate holds; production unverified')
if __name__=='__main__':main()
