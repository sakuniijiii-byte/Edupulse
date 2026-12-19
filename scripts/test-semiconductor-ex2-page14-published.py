#!/usr/bin/env python3
"""Pin reviewed Semiconductor Exercise II PDF p.14: five cards, eleven figures and one duplicate hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex2z05.json'
REVIEW='pdf-semiconductor-ex2-page14-source-review.json';MANIFEST='pdf-semiconductor-ex2-page14-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[2,2,4,4,3,1]
CODES=['SC0284','SC0285','SC0287','SC0288','SC0289','SC0290']
EXPECTED_DIGEST='da8ab269cd8a5a07d8a045e404f8dc8fb59328aa3c4e6b09aaddd0178f99eae1'
EXPECTED_FIGURES={'q31-nand-network': '6f8647d8e6d168a62a0b1f2e2f5de9ac4a2ad9824f48801b664f3e4cef7817e5', 'q31-option1': '0a4e3c63b63821097dc043a1b273439154a673249fe5e873e367c063be08c05f', 'q31-option2': '635b2c45e727d3f1e68beab2e3a24ba208cc73c17d5b95967e2d0556d49d1751', 'q31-option3': '16c8ab89a689d4fc579f6b250a4f47fa688866f3980706b5a5ff275c3d3e96d7', 'q31-option4': '596de1b8cf89d23e808a8ac3185f643289e29c9c9c24a65c11487df2f1509817', 'q33-bridge-switch': '322cea8b0f49412109ed9e7611e2d349f547097f1e7e7c042d77ee39381bb940', 'q33-option1': '5b1e1615e97c4e0276d0ec39f5424f0b7a2d0fad53685b29f1e17cdb404fc2a1', 'q33-option2': 'ee52b802b2d2e899b27fa2a547a99d795daa4becee22012480d3b95b4f520cc8', 'q33-option3': '4d1145a406f451d16eaf2868d0e77f3509eaabd6bb3df37d5d03991b87a4fe3c', 'q33-option4': '87edb3145949a17082f0d85c0b49b599e35c06471ab33c106e4275cfa034aba1', 'q35-led-or': '320489c105642c20b2599f83f63854a5130ad2e01933ec13d05b4fd4ce03ce44'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][29:35]==KEY and sec['candidate_key_cells']==40 and sec['printed_key_pdf_page']==15
 assert review['printed_key_pdf_page']==15 and review['source_question_pdf_pages']==[14]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[32] and set(review['held_source_questions'])=={'32'} and review['held_source_questions']['32']['printed_key']==4
 assert len(idx['files'])>=459 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=96
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex2' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==5 and manifest['new_ordered_choices']==20
 assert [q['no'] for q in questions]==[30,31,33,34,35]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex2-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-30]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex2-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==14 and r['publisher_code']==CODES[n-30]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-') and '-option' not in name]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==([[figs[f'q{n}-option{i}']] for i in range(1,5)] if n in (31,33) else [[],[],[],[]])
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==11
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor II p.14: five reviewed cards, eleven figures and Q32 held; production unverified')
if __name__=='__main__':main()
