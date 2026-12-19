#!/usr/bin/env python3
"""Pin reviewed Semiconductor Exercise I PDF p.5: ten cards and five source diagrams."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex1z04.json'
REVIEW='pdf-semiconductor-ex1-page5-source-review.json';MANIFEST='pdf-semiconductor-ex1-page5-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[1,2,1,2,3,3,1,2,4,2]
CODES=['SC0031','SC0032','SC0033','SC0034','SC0035','SC0133','SC0037','SC0038','SC0039','SC0040']
EXPECTED_DIGEST='4393b5bd76368cb07380ae1b25bfc7c71e4083d7994caecc0415c25355bdeb9d'
EXPECTED_FIGURES={
 'q37-series-diode':'4607136a417ac4adee7e24e375de5e9b1519e2280c5b18bd3a913a2e1f0da21c',
 'q38-four-biased-diodes':'dcad6c1daf1406b323d3bed6716d5eaeedd181481cf88cd7d973c28ed41908aa',
 'q39-diode-divider':'0d8fcbf3e37e785b7aa0f2f5ac849d6a4b972ed8a1c27766348adb1edf17883a',
 'q40-diode-two-potentials':'d0c315ad319d0c87066500e3a6391779e86bc3a338be46980b3c9ef5b50382f9',
 'q42-diode-network':'ce3090d2a929772e6f165fe6c93e92dfca19d987a3e173ba37f8d6cd9b765fcf',
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][32:42]==KEY and sec['candidate_key_cells']==87 and sec['printed_key_pdf_page']==9
 assert review['printed_key_pdf_page']==9 and review['source_question_pdf_pages']==[5]
 assert manifest['bank_files']==[BANK] and manifest['chapter_bank_files']=={CH:BANK}
 assert manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(idx['files'])>=450 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|'+CH]>=35
 assert bank['chapter']==CH and bank['sourcePdf']==PDF and bank['exercise']=='ex1' and bank['sourceId']=='allen-pdf-semiconductor'
 questions=bank['questions'];rows=review['questions'];assert len(questions)==len(rows)==manifest['new_questions']==10 and manifest['new_ordered_choices']==40
 assert [q['no'] for q in questions]==list(range(33,43))
 assert review['transcription_digest']==EXPECTED_DIGEST==sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex1-'+name+'.png' for name in EXPECTED_FIGURES}
 for q,r in zip(questions,rows):
  n=q['no'];a=KEY[n-33]
  assert q['id']==q['qKey']==r['id']==f'physics-semiconductor-electronics-pdf-ex1-q{n:03}'
  assert q['source']=='allen-pdf-semiconductor' and q['sourcePage']==r['pdf_page']==5 and r['publisher_code']==CODES[n-33]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1]
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  expected=[figs[name] for name in EXPECTED_FIGURES if name.startswith(f'q{n}-')]
  assert q['img']==r['stem_figures']==expected
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['transcribed_from_rendered_print'] is True and r['scientific_answer_check']
 assert manifest['figure_files']==figs
 assert review['figure_sha256']==EXPECTED_FIGURES=={name:sha((R/'images'/path).read_bytes()) for name,path in figs.items()}
 assert sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)==5
 assert review['production_verified'] is manifest['production_verified'] is False
 print('PASS Semiconductor I p.5: ten reviewed cards and five source diagrams; production unverified')
if __name__=='__main__':main()
