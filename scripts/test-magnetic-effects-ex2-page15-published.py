#!/usr/bin/env python3
"""Guard source-reviewed Magnetic Effects Exercise II PDF p.15, three-wire geometry and four graph choices."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex2-page15-source-review.json';MANIFEST='pdf-magnetic-effects-ex2-page15-chapter-manifest.json'
BANKS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a02.json',
       'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex2b02.json'}
KEY=[3,4,4,3,4,3,1,3]
CODES={8:'MG0194',9:'MG0195',10:'MG0196',11:'MG0197',12:'MG0203',13:'MG0204',14:'MG0213',15:'MG0334'}
FIG_SHA={'q13-three-wires': 'b3753e0cb7133a248499908e55d505f8a86e86222c12ada83c9db994c2488d4a', 'q15-graph-a': '08289be7e76c5a091b135abba1b3172e035dc76aff5475e9fe491a489fb0024b', 'q15-graph-b': 'abee9bb8587b1092f4c633eb1d2dd0ab879346d83c840e9f3da5583793db13c3', 'q15-graph-c': '47461dbfb3808f2c013a38a9437d0db630f57f419b3a4ab85f58ab8c2e9c7a88', 'q15-graph-d': '02d72ebe4f15b25f9d8bd44a115b12d74b3f26d88e157fd927da6a12ca3bd73c'}
DIGEST='a640709ae4519dd781cea217c3db880fe632b4ce129fa8fb517fbed8a32afc27'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert sec['text_layer_key_candidate'][7:15]==KEY and sec['candidate_key_cells']==44
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=410 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert idx['chapterCounts']['Physics|Moving Charges and Magnetism']>=88 and idx['chapterCounts']['Physics|Magnetism and Matter']>=40
 assert review['transcription_digest']==DIGEST and review['source_question_pdf_pages']==[15] and review['printed_key_pdf_page']==20
 assert manifest['source_review_file']=='data/'+REVIEW and review['production_verified'] is manifest['production_verified'] is False
 assert manifest['held_questions']==[] and review['held_source_questions']=={} and len(review['questions'])==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Moving Charges and Magnetism':7,'Magnetism and Matter':1}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==DIGEST
 byno={q['no']:q for questions in banks.values() for q in questions};assert set(byno)==set(range(8,16))
 assert len({q['id'] for q in byno.values()})==8 and len(manifest['figure_files'])==len(review['figure_sha256'])==5
 for name,digest in FIG_SHA.items():
  path=f'pdf-figures/physics-moving-charges-and-magnetism-ex2-{name}.png'
  assert manifest['figure_files'][name]==path and sha((R/'images'/path).read_bytes())==digest==review['figure_sha256'][name]
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  ident=f'physics-{q["c"].lower().replace(" ","-")}-pdf-ex2-q{n:03}'
  assert q['id']==q['qKey']==r['id']==ident and q['sourcePage']==r['pdf_page']==15 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==KEY[n-8] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==CODES[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q13-three-wires']] if n==13 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==([[manifest['figure_files']['q15-graph-'+letter]] for letter in 'abcd'] if n==15 else [[],[],[],[]])
 print('PASS Magnetic Effects Exercise II p.15: eight cards, five source figures; production unverified')
if __name__=='__main__':main()
