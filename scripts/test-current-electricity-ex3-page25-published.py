#!/usr/bin/env python3
"""Guard Current Electricity III p.25 six cards, four figures and two source holds."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex3-page25-source-review.json';MANIFEST='pdf-current-electricity-ex3-page25-chapter-manifest.json'
BANKS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex3z04.json'}
FIG_SHA={'q24-parallel-resistors': '1480a4cacacb6fbfb299d5fbae5dfbeeb45dedeb83380ac92d6e0e332f4ccf78', 'q25-wire-circle': 'f891bc9eb64749174e1e845ed5f235eb0edbc6abe2473b270e8f8d03d64d4520', 'q28-ring-arcs': '024bc8646428525cf33996c8c3890388e6d4bef8ceb89f6b5f0f43c7ab3bd370', 'q30-cell-galvanometer': 'afa637e3465a54f2288245f43e727f705cdc6410186037d600ef9078c7eeb53c'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex3')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=373 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Current Electricity',29)])
 assert review['transcription_digest']=='ed57ca2654955c5451dc402171c8a433474c1e4c70098eec4e3491f6db535fd3'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[26,31] and set(review['held_source_questions'])=={'26','31'}
 assert len(review['questions'])==manifest['new_questions']==6 and manifest['new_ordered_choices']==24
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Current Electricity':6}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)=={24,25,27,28,29,30} and len({q['id'] for q in byno.values()})==6
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==4
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-current-electricity-ex3-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(24,32),'CE0129 CE0132 CE0141 CE0142 CE0143 CE0144 CE0145 CE0146'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-current-electricity-pdf-ex3-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==25 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{24:'q24-parallel-resistors',25:'q25-wire-circle',28:'q28-ring-arcs',30:'q30-cell-galvanometer'}[n]]] if n in (24,25,28,30) else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Current Electricity Exercise III p.25: six cards, four diagrams, Q26/Q31 held; production unverified')
if __name__=='__main__':main()
