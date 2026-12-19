#!/usr/bin/env python3
"""Guard source-reviewed Magnetic Effects Exercise II PDF p.19, source diagrams and split chapters."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex2-page19-source-review.json';MANIFEST='pdf-magnetic-effects-ex2-page19-chapter-manifest.json'
BANKS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex2a06.json',
       'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex2b05.json'}
KEY=[4,2,3,1,2,2,1]
CODES={n:f'MG{n+319:04}' for n in range(36,43)}
FIG_SHA={'q40-bent-wire': 'd1cb98aec5edbea9c395f2a6ac0ff24572c9e984a0239b4380103d72a14d8c18', 'q42-graph-a': 'c9e95083a17e5779abb62b49a6625677261da99f19f57c09230ecf45b215c882', 'q42-graph-b': 'c3ac5643d7b8438c89fd5c710f02b45124a942590a2aeda82458cfe7feff0a84', 'q42-graph-c': '8e8a7abe8b6aed710a9a6a1d3af702111dbbf0cb6f747de71fb603390298dea1', 'q42-graph-d': 'edbb051f366d4eedebd6a676a3d54d79a473a4bcf2bc8f1652a8e7b02cf908b5'}
DIGEST='673c4bb3a2d8d15f8d22315801909d158f0605f64c609bd1608b7a6bf5f45454'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert sec['text_layer_key_candidate'][35:42]==KEY and sec['candidate_key_cells']==44
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=417 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert idx['chapterCounts']['Physics|Moving Charges and Magnetism']>=108 and idx['chapterCounts']['Physics|Magnetism and Matter']>=44
 assert review['transcription_digest']==DIGEST and review['source_question_pdf_pages']==[19] and review['printed_key_pdf_page']==20
 assert manifest['source_review_file']=='data/'+REVIEW and review['production_verified'] is manifest['production_verified'] is False
 assert manifest['held_questions']==[] and review['held_source_questions']=={} and len(review['questions'])==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Moving Charges and Magnetism':6,'Magnetism and Matter':1}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==DIGEST
 byno={q['no']:q for questions in banks.values() for q in questions};assert set(byno)==set(range(36,43))
 assert len({q['id'] for q in byno.values()})==7 and len(manifest['figure_files'])==len(review['figure_sha256'])==5
 for name,digest in FIG_SHA.items():
  path=f'pdf-figures/physics-{"magnetism-and-matter" if name.startswith("q42") else "moving-charges-and-magnetism"}-ex2-{name}.png'
  assert manifest['figure_files'][name]==path and sha((R/'images'/path).read_bytes())==digest==review['figure_sha256'][name]
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  ident=f'physics-{q["c"].lower().replace(" ","-")}-pdf-ex2-q{n:03}'
  assert q['id']==q['qKey']==r['id']==ident and q['sourcePage']==r['pdf_page']==19 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==KEY[n-36] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==CODES[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q40-bent-wire']] if n==40 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==([[manifest['figure_files']['q42-graph-'+letter]] for letter in 'abcd'] if n==42 else [[],[],[],[]])
 print('PASS Magnetic Effects Exercise II p.19: seven cards, five source figures; production unverified')
if __name__=='__main__':main()
