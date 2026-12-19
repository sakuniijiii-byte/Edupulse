#!/usr/bin/env python3
"""Pin reviewed Semiconductor Exercise III PDF p.18: five cards, nine figures and four duplicate holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex3z03.json'
REVIEW='pdf-semiconductor-ex3-page18-source-review.json';MANIFEST='pdf-semiconductor-ex3-page18-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[2,4,1,3,4,3,4,2,2]
CODES=['SC0224','SC0121','SC0124','SC0226','SC0227','SC0228','SC0229','SC0230','SC0231']
EXPECTED_DIGEST='9b1ce6de693ae08b3c98bd7e2e6dc718918ddf3c99c8225d4819ab354bb742b5'
EXPECTED_FIGURES={'q16-option1': '6f625908de07095c4cd57afaacd040b10c151d2224df7ae58be466faa701edd5', 'q16-option2': '3e766d6197559af8f8f06bc1bc359cbd1037bbd94fd3713745ded76c86dfa2a1', 'q16-option3': '65c28135d9db97af680b2790571a649bb47f661ffba2b5b20ee6e59290aea774', 'q20-nand-truth-table': '1bdfdb3c6dac7309351258eea1444aa38285a26b9a01292c1f07134d440d54c2', 'q22-tied-nand-nor': '10e82f4d2fc8c1277d0eb9791a04209661d3b5250c3371a5f2bb8686f0964038', 'q22-option1': '4203194655939cf41b973075e1206f8aaf0a509b9fca0699f4a1cd9181ccea33', 'q22-option2': 'ff124634235e660981cb70707b058246ed60e6d057025d62261ac14ef010aeec', 'q22-option3': '247932b3ddac57eeca184b2eba416fa9408791cfadf795fe2d32593e50f39898', 'q22-option4': 'e66a8ff81cfbb1e87a7b35729a0060ebf10484491fafe9224b563d41ba6ba3ab'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][15:24]==KEY and sec['candidate_key_cells']==30 and sec['printed_key_pdf_page']==19
 assert review['printed_key_pdf_page']==19 and review['source_question_pdf_pages']==[18]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[19,21,23,24] and set(review['held_source_questions'])=={'19','21','23','24'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (19,21,23,24)]==[3,3,2,2]
 assert len(idx['files'])>=463 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=116
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex3' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==5 and manifest['new_ordered_choices']==20
 assert [q['no'] for q in questions]==[16,17,18,20,22]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex3-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-16]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex3-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==18 and r['publisher_code']==CODES[n-16]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-') and '-option' not in name]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==(([[figs[f'q16-option{i}']] for i in range(1,4)]+[[]]) if n==16 else ([[figs[f'q22-option{i}']] for i in range(1,5)] if n==22 else [[],[],[],[]]))
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==9
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor III p.18: five reviewed cards, nine figures and four holds; production unverified')
if __name__=='__main__':main()
