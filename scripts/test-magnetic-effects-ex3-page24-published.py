#!/usr/bin/env python3
"""Guard source-reviewed Magnetic Effects Exercise III PDF p.24, nine analytical cards, five figures and Q31 hold."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex3-page24-source-review.json';MANIFEST='pdf-magnetic-effects-ex3-page24-chapter-manifest.json'
BANKS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a04.json',
       'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex3b01.json'}
KEY=[4,3,3,2,2,1,2,2,1,3]
CODES={22:'MG0249',23:'MG0250',24:'MG0252',25:'MG0253',26:'MG0254',27:'MG0255',28:'MG0256',29:'MG0258',30:'MG0259',31:'MG0262'}
FIG_SHA={'q23-graph-a': 'a5cd233bde7f8e47a41fc996af3bd7bc6c3e5cb013ef3582483945b298ad6e72', 'q23-graph-b': '6625b33929d24ce1c194001bffb957b3888135e1e01de13a809d75a231b6ca2b', 'q23-graph-c': 'bd69f75e756f93cad9851be38cf8aa24906b9e6bc93d0160a67e0a68842b0559', 'q23-graph-d': 'bfa4bb8c87b0b1fcf27cf1dfaf03875c7eb4567a0ae23f4bd471a6baa0ace22e', 'q30-wires-and-electrons': '3c6730040fc719adebfccabcad9d4e891be60de47bf4b1ee5367a7cceb79895d'}
DIGEST='dc7c6bd9e29927a9eaf5a6a16a861808b3b274807c206ea806147375109c099c'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert sec['text_layer_key_candidate'][21:31]==KEY and sec['candidate_key_cells']==61
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=423 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert idx['chapterCounts']['Physics|Moving Charges and Magnetism']>=130 and idx['chapterCounts']['Physics|Magnetism and Matter']>=52
 assert review['transcription_digest']==DIGEST and review['source_question_pdf_pages']==[24] and review['printed_key_pdf_page']==28
 assert manifest['source_review_file']=='data/'+REVIEW and review['production_verified'] is manifest['production_verified'] is False
 assert manifest['held_questions']==[31] and set(review['held_source_questions'])=={'31'} and len(review['questions'])==manifest['new_questions']==9 and manifest['new_ordered_choices']==36
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Moving Charges and Magnetism':1,'Magnetism and Matter':8}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==DIGEST
 byno={q['no']:q for questions in banks.values() for q in questions};assert set(byno)==set(range(22,32))-{31}
 assert len({q['id'] for q in byno.values()})==9 and len(manifest['figure_files'])==len(review['figure_sha256'])==5
 for name,digest in FIG_SHA.items():
  path=f'pdf-figures/physics-{"magnetism-and-matter" if name.startswith("q23") else "moving-charges-and-magnetism"}-ex3-{name}.png'
  assert manifest['figure_files'][name]==path and sha((R/'images'/path).read_bytes())==digest==review['figure_sha256'][name]
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  ident=f'physics-{q["c"].lower().replace(" ","-")}-pdf-ex3-q{n:03}'
  assert q['id']==q['qKey']==r['id']==ident and q['sourcePage']==r['pdf_page']==24 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==KEY[n-22] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==CODES[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q30-wires-and-electrons']] if n==30 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==([[manifest['figure_files']['q23-graph-'+letter]] for letter in 'abcd'] if n==23 else [[],[],[],[]])
 print('PASS Magnetic Effects Exercise III p.24: nine analytical cards, Q31 held, five source figures; production unverified')
if __name__=='__main__':main()
