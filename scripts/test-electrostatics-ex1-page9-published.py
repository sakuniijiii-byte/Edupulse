#!/usr/bin/env python3
"""Guard Electrostatics III p.18 7 cards and 1 diagrams."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex1-page9-source-review.json';MANIFEST='pdf-electrostatics-ex1-page9-chapter-manifest.json'
BANKS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex1z08.json',
 'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex1z08.json'}
FIG_SHA={'q71-field-deflections': 'ad99045eaec7c60d944d8acf84c8dae0c68d36003e7a58da56733a8e6353f628'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex1')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=367 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Electric Charges and Fields', 9), ('Electrostatic Potential and Capacitance', 10)])
 assert review['transcription_digest']=='959af8a50c426f839fec1a7fa27fea0968f0cff51e428d17d77f86a1ea998452'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==12 and manifest['new_ordered_choices']==48
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Electric Charges and Fields':9,'Electrostatic Potential and Capacitance':3}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(64,76)) and len({q['id'] for q in byno.values()})==12
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==1
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-electrostatics-ex1-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(64,76),'ES0074 ES0075 ES0076 ES0078 ES0079 ES0080 ES0081 ES0082 ES0084 ES0085 ES0086 ES0087'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-electrostatics-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==9 and q['section']=='ex1' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q71-field-deflections']] if n==71 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Electrostatics Exercise I p.9: twelve cards, one figure; production unverified')
if __name__=='__main__':main()
