#!/usr/bin/env python3
"""Guard source-reviewed Magnetic Effects Exercise II PDF p.17, original diagrams and two disputed holds."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex2-page17-source-review.json';MANIFEST='pdf-magnetic-effects-ex2-page17-chapter-manifest.json'
BANKS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a04.json'}
KEY=[4,2,1,3,2,3,1]
CODES={23:'MG0342',24:'MG0343',25:'MG0344',26:'MG0345',27:'MG0346',28:'MG0347',29:'MG0348'}
FIG_SHA={'q23-wire-electron': 'c4716d1203b5ff79c8cec0ed228aff0aaeb35b2a70646a4ccd4dbdde7876a4f9', 'q27-three-wires': '530de8cf1b2d82573222bb2041fe1ccbca95f5c9a2a8ed2377c8a8bb7a3d90c5'}
DIGEST='14d563213765fdd4e0c5e46e8d81a58eee81b1791e3d33f890d1493c6c27eb98'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert sec['text_layer_key_candidate'][22:29]==KEY and sec['candidate_key_cells']==44
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=413 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert idx['chapterCounts']['Physics|Moving Charges and Magnetism']>=99 and idx['chapterCounts']['Physics|Magnetism and Matter']>=41
 assert review['transcription_digest']==DIGEST and review['source_question_pdf_pages']==[17] and review['printed_key_pdf_page']==20
 assert manifest['source_review_file']=='data/'+REVIEW and review['production_verified'] is manifest['production_verified'] is False
 assert manifest['held_questions']==[24,26] and set(review['held_source_questions'])=={'24','26'} and len(review['questions'])==manifest['new_questions']==5 and manifest['new_ordered_choices']==20
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Moving Charges and Magnetism':5}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==DIGEST
 byno={q['no']:q for questions in banks.values() for q in questions};assert set(byno)==set(range(23,30))-{24,26}
 assert len({q['id'] for q in byno.values()})==5 and len(manifest['figure_files'])==len(review['figure_sha256'])==2
 for name,digest in FIG_SHA.items():
  path=f'pdf-figures/physics-moving-charges-and-magnetism-ex2-{name}.png'
  assert manifest['figure_files'][name]==path and sha((R/'images'/path).read_bytes())==digest==review['figure_sha256'][name]
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  ident=f'physics-{q["c"].lower().replace(" ","-")}-pdf-ex2-q{n:03}'
  assert q['id']==q['qKey']==r['id']==ident and q['sourcePage']==r['pdf_page']==17 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==KEY[n-23] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==CODES[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q23-wire-electron']] if n==23 else [manifest['figure_files']['q27-three-wires']] if n==27 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Magnetic Effects Exercise II p.17: five cards, Q24/Q26 held, two source figures; production unverified')
if __name__=='__main__':main()
