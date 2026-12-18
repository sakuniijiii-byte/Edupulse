#!/usr/bin/env python3
"""Guard Current Electricity I p.5 eight cards and seven source circuits."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page5-source-review.json';MANIFEST='pdf-current-electricity-ex1-page5-chapter-manifest.json'
BANKS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z04.json'}
FIG_SHA={'q31-open-ladder': '16e21718ef1f90a06c8b0dfcab6cac75f9ac117b3d860375435a11643f9e7e74', 'q32-parallel-unknown': '598c90cd389e34e7af910cc4a71b0873261c024d3a7e68a9f87d0adfa1ff1d50', 'q33-triangle-mesh': '963e70669667f83ed245c12192e6c8c69255c5996eb31a0d6920a500bddb6736', 'q34-hexagonal-mesh': '849fbaa985440277eab3270057ce3582367dc3ebf2ecf05502e243a0ef021f9c', 'q35-thirteen-resistors': '3c5476b8207cc324ee049375e815202f607d2112876aa5a8cd6bf51f0d59d836', 'q36-short-wires': 'fe8407848b22b471cbe54ea4cf334f676c6ac7d2a69fba848c83bd9bbd19682f', 'q38-nested-network': 'cf59f36bd2fc35f1986697ffecf92b5a1576e74d6100cff137a0eef7c959ce36'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex1')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=385 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Current Electricity',114)])
 assert review['transcription_digest']=='354f1a82db0a0ef7e85b72a92aa7062c5ba65506d7c07e2870d64a084e9330b4'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Current Electricity':8}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(31,39)) and len({q['id'] for q in byno.values()})==8
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==7
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-current-electricity-ex1-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(31,39),'CE0033 CE0034 CE0035 CE0036 CE0037 CE0038 CE0039 CE0040'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-current-electricity-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==5 and q['section']=='ex1' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{31:'q31-open-ladder',32:'q32-parallel-unknown',33:'q33-triangle-mesh',34:'q34-hexagonal-mesh',35:'q35-thirteen-resistors',36:'q36-short-wires',38:'q38-nested-network'}[n]]] if n in (31,32,33,34,35,36,38) else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Current Electricity Exercise I p.5: eight cards, seven circuits; production unverified')
if __name__=='__main__':main()
