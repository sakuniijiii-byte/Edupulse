#!/usr/bin/env python3
"""Pin reviewed Semiconductor Exercise II PDF p.15: three cards, five figures and two duplicate holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex2z06.json'
REVIEW='pdf-semiconductor-ex2-page15-source-review.json';MANIFEST='pdf-semiconductor-ex2-page15-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[4,2,1,4,4]
CODES=['SC0292','SC0293','SC0294','SC0295','SC0296']
EXPECTED_DIGEST='cb234fb7d44e85da26f4554d0b6a3bc9600a1ab116e033288c42a027b4487c03'
EXPECTED_FIGURES={'q38-inverters-nand': '3e96512fbf69944c6270ac205fa33eecb7adca2464119da42f40240f859e3f2c', 'q38-option1': 'e843d91ea937c3de805f03ef7e232efe4b3acaea3c050deae5f825d627b547cf', 'q38-option2': '2b0033bc26de7b8dcf1c1c7129913124997fb250c9b31c9df440be57b8111964', 'q38-option3': '6e5d6b2ea201efa8ac154fa5237b33f0c488fe914cac94b0000a416a1cd8da86', 'q38-option4': '30e175689f1c8bb9e40dd83ae074ba93b9eabc8c7cb47656f301654f347bc810'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][35:40]==KEY and sec['candidate_key_cells']==40 and sec['printed_key_pdf_page']==15
 assert review['printed_key_pdf_page']==15 and review['source_question_pdf_pages']==[15]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[36,39] and set(review['held_source_questions'])=={'36','39'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (36,39)]==[4,4]
 assert len(idx['files'])>=460 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=99
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex2' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==3 and manifest['new_ordered_choices']==12
 assert [q['no'] for q in questions]==[37,38,40]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex2-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-36]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex2-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==15 and r['publisher_code']==CODES[n-36]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-') and '-option' not in name]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==([[figs[f'q38-option{i}']] for i in range(1,5)] if n==38 else [[],[],[],[]])
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==5
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor II p.15: three reviewed cards, five figures and two holds; production unverified')
if __name__=='__main__':main()
