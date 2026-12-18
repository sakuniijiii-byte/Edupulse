#!/usr/bin/env python3
"""Guard Electrostatics III p.17 five cards, two diagrams and two held."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex3-page17-source-review.json';MANIFEST='pdf-electrostatics-ex3-page17-chapter-manifest.json'
BANKS={'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex3z02.json'}
FIG_SHA={'q8-isosceles': '3ec84f61544824091039478f0e005ecdca3a96fb7de8a4b4b3829cd6aa25d648', 'q13-dipole-points': '238711546ce98bb7e7872070768e0d27b7e3085f9cc6a69f0cfbbf583c43b864'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex3')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=342 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Electric Charges and Fields',5),('Electrostatic Potential and Capacitance',7)])
 assert review['transcription_digest']=='08288da96cc1a0c4d11642006dcc0c0466f0d483df7764423e486bb26dfa9952'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[12,14] and set(review['held_source_questions'])=={'12','14'}
 assert len(review['questions'])==manifest['new_questions']==5 and manifest['new_ordered_choices']==20
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Electrostatic Potential and Capacitance':5}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)=={8,9,10,11,13} and len({q['id'] for q in byno.values()})==5
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==2
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-electrostatics-ex3-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(8,15),'ES0164 ES0166 ES0167 ES0168 ES0169 ES0171 ES0172'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-electrostatics-pdf-ex3-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==17 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{8:'q8-isosceles',13:'q13-dipole-points'}[n]]] if n in (8,13) else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Electrostatics Exercise III p.17: five cards, two diagrams, Q12/Q14 held; production unverified')
if __name__=='__main__':main()
