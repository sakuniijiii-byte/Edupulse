#!/usr/bin/env python3
"""Guard source-reviewed Magnetic Effects Exercise III PDF p.21, six analytical cards and four diagrams."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex3-page21-source-review.json';MANIFEST='pdf-magnetic-effects-ex3-page21-chapter-manifest.json'
BANKS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a01.json'}
KEY=[3,2,3,2,2,3]
CODES={1:'MG0223',2:'MG0224',3:'MG0226',4:'MG0228',5:'MG0229',6:'MG0230'}
FIG_SHA={'q1-finite-wire': 'd99ad5dc79ea25d58995f85b7a267defdc6d065ad44892e7e83faabcb848029f', 'q2-opposite-currents': '30a41fe9c74f88a1906dc8cfa2d6f395aaeeab285f5244b42c28117916f2257e', 'q4-right-angle-wires': 'bc123d9ffa86273e214aa5ed6387f6ed343a0c13af85fec87dd15a49ec316c7e', 'q6-split-loop': '793cdbc53fb5b6f9a06fa6d83c360511f67c40d6bf60f85855c4e687520f7c24'}
DIGEST='7d5bd2516bc28282135ecda14c801bb00a71cf0044ecad84158f2c61fe536161'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert sec['text_layer_key_candidate'][:6]==KEY and sec['candidate_key_cells']==61
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=419 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert idx['chapterCounts']['Physics|Moving Charges and Magnetism']>=115 and idx['chapterCounts']['Physics|Magnetism and Matter']>=44
 assert review['transcription_digest']==DIGEST and review['source_question_pdf_pages']==[21] and review['printed_key_pdf_page']==28
 assert manifest['source_review_file']=='data/'+REVIEW and review['production_verified'] is manifest['production_verified'] is False
 assert manifest['held_questions']==[] and review['held_source_questions']=={} and len(review['questions'])==manifest['new_questions']==6 and manifest['new_ordered_choices']==24
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Moving Charges and Magnetism':6}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==DIGEST
 byno={q['no']:q for questions in banks.values() for q in questions};assert set(byno)==set(range(1,7))
 assert len({q['id'] for q in byno.values()})==6 and len(manifest['figure_files'])==len(review['figure_sha256'])==4
 for name,digest in FIG_SHA.items():
  path=f'pdf-figures/physics-moving-charges-and-magnetism-ex3-{name}.png'
  assert manifest['figure_files'][name]==path and sha((R/'images'/path).read_bytes())==digest==review['figure_sha256'][name]
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  ident=f'physics-{q["c"].lower().replace(" ","-")}-pdf-ex3-q{n:03}'
  assert q['id']==q['qKey']==r['id']==ident and q['sourcePage']==r['pdf_page']==21 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==KEY[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==CODES[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{1:'q1-finite-wire',2:'q2-opposite-currents',4:'q4-right-angle-wires',6:'q6-split-loop'}[n]]] if n in (1,2,4,6) else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Magnetic Effects Exercise III p.21: six analytical cards, four source diagrams; production unverified')
if __name__=='__main__':main()
