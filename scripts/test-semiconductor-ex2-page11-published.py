#!/usr/bin/env python3
"""Pin reviewed Semiconductor Exercise II PDF p.11: seven cards, eight figures and one duplicate hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex2z02.json'
REVIEW='pdf-semiconductor-ex2-page11-source-review.json';MANIFEST='pdf-semiconductor-ex2-page11-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[3,1,2,4,2,4,3,2]
CODES=['SC0169','SC0170','SC0178','SC0179','SC0183','SC0185','SC0265','SC0266']
EXPECTED_DIGEST='19acd7209efbf1e604972fe3ed746d174f2f6cf841e6b91517a3864d547424c5'
EXPECTED_FIGURES={'q08-two-diodes': 'b896a4110c4b023bc5155a352a2de46655868edf3ed302ff68334c5c2f3407e6', 'q09-and-nand': '1dab8113107f349907dcb9f8df3b5e9536c1bb086cc6eae4758689c71c19a028', 'q10-nor-network': '7233fed56fef3403e4a89f6d086b2f2ea23db496383a341339eb4fa587387453', 'q11-option1': '534687e241827d56af5d00501635eba63f3db4a8038a60a51d72f4ec36ae04cc', 'q11-option2': '0675be0372f6900f2e5ae1565e4aa5b8d791b91028967727582bb9a99a283c77', 'q11-option3': '97397fbaa1e6044afc539c59d726ffc76cc4ed37055b41455b5d589863a32c26', 'q11-option4': '6fa24ee5e27925082980e27f9e273b7cb054c174679cb3a5147d4deb10e2d76f', 'q14-led-switches': 'c5f03e04bf54a5b2b08a0b7601c31ce226d6b64520b464b459b16fc36367fdee'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][7:15]==KEY and sec['candidate_key_cells']==40 and sec['printed_key_pdf_page']==15
 assert review['printed_key_pdf_page']==15 and review['source_question_pdf_pages']==[11]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[12] and set(review['held_source_questions'])=={'12'} and review['held_source_questions']['12']['printed_key']==2
 assert len(idx['files'])>=456 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=85
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex2' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 assert [q['no'] for q in questions]==[8,9,10,11,13,14,15]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex2-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-8]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex2-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==11 and r['publisher_code']==CODES[n-8]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-') and '-option' not in name]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==([[figs[f'q11-option{i}']] for i in range(1,5)] if n==11 else [[],[],[],[]])
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==8
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor II p.11: seven reviewed cards, eight figures and Q12 held; production unverified')
if __name__=='__main__':main()
