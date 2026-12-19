#!/usr/bin/env python3
"""Pin reviewed Semiconductor Exercise I PDF p.8: seven cards, four figures and five documented holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex1z07.json'
REVIEW='pdf-semiconductor-ex1-page8-source-review.json';MANIFEST='pdf-semiconductor-ex1-page8-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[2,4,3,1,1,3,3,1,1,4,3,4]
CODES=['SC0089','SC0090','SC0091','SC0092','SC0093','SC0094','SC0095','SC0096','SC0097','SC0098','SC0099','SC0100']
EXPECTED_DIGEST='732c7506a09db0725ec3e5091d406527fceb53ae13f4cc052277e67ea5ec973e'
EXPECTED_FIGURES={'q69-or-and': '257e9580286dc927af9710683286c8df57b2e46b9023c6d69210d6aeeccdbc70', 'q73-nor-pair': '1f68964e20537f61b9ece2e475fb32d0c73ed5a6ccaff929fcbb7ab059cd600b', 'q75-bubbled-gates': '8755045c91a02261c482e6fee97619835e64c0e55e3351e67e7c790c3a248eeb', 'q77-xor-network': '4aba0eabee7ef258a7937d748552b15fb029654c75fb84311b6a14faf9c62c5b'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][65:77]==KEY and sec['candidate_key_cells']==87 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[8]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[67,71,72,74,76] and set(review['held_source_questions'])=={'67','71','72','74','76'} and [review['held_source_questions'][str(n)]['printed_key'] for n in (67,71,72,74,76)]==[4,3,3,1,3]
 assert len(idx['files'])>=453 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=64
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 assert [q['no'] for q in questions]==[66,68,69,70,73,75,77]
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-66]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==8 and r['publisher_code']==CODES[n-66]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n}-') and '-option' not in name]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==4
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor I p.8: seven reviewed cards, four figures and five holds; production unverified')
if __name__=='__main__':main()
