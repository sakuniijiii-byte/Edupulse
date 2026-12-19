#!/usr/bin/env python3
"""Pin reviewed Semiconductor Exercise II PDF p.10: seven cards and ten figures."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex2z01.json'
REVIEW='pdf-semiconductor-ex2-page10-source-review.json';MANIFEST='pdf-semiconductor-ex2-page10-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[1,4,2,3,2,2,4]
CODES=['SC0152','SC0153','SC0156','SC0157','SC0158','SC0165','SC0167']
EXPECTED_DIGEST='a9e567f66d4476ea4360cebfa57eb8765bbd18eb1a425f9b83ff0f6330e220e9'
EXPECTED_FIGURES={'q01-solar-cell-iv': 'e8d3b42076d81c6cac9bd095965c0e735d962ff9166875fc16cf038ce4ffecc4', 'q03-inverters-nor': 'a0551205802a27f683e746f87dfca0b768e3a94a58cd606fe8aca31a0c8e079c', 'q04-square-input-diode': '2cb6453393fb0e250f4440740a7e3566b9bf58d285415482c38ee4738c611924', 'q04-option1': '3f94afafefe006eeb812f493ad90eff95b7981f954cff3e1d2bcd7a94563dcbc', 'q04-option2': '51e52c683830216e409c446884263f0216ba9eae1ef9a33effe72d516d5f46a2', 'q04-option3': 'f9b27f36f1c30bd58f8ddeeb6fa97bd6da7595fc95eda1042ea38e400b780805', 'q04-option4': '327dfafb43f42607503e58c8dfda708c9dd06d48a44fbbe8cd16c4dc7ed5ac7a', 'q05-battery-diode': 'aae110d02ac62c4a43d1393da5911d1c6600e455dd355f9fe2537e9d29f5ae04', 'q06-ideal-diode': 'a6f6a86f2453667078b9721760835ca4488f068c60c88cb951f2a88070bacaa0', 'q07-or-and': 'de2fd7a31192268969af3bfac61038ab84e9bfb3901cda81c204ce204090a767'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][:7]==KEY and sec['candidate_key_cells']==40 and sec['printed_key_pdf_page']==15
 assert review['printed_key_pdf_page']==15 and review['source_question_pdf_pages']==[10]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(idx['files'])>=455 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=78
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex2' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 assert [q['no'] for q in questions]==[1,2,3,4,5,6,7]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex2-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-1]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex2-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==10 and r['publisher_code']==CODES[n-1]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n:02}-') and '-option' not in name]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==([[figs[f'q04-option{i}']] for i in range(1,5)] if n==4 else [[],[],[],[]])
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==10
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor II p.10: seven reviewed cards and ten source figures; production unverified')
if __name__=='__main__':main()
