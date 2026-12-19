#!/usr/bin/env python3
"""Guard Current Electricity III p.22 nine cards and six circuit diagrams."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex3-page22-source-review.json';MANIFEST='pdf-current-electricity-ex3-page22-chapter-manifest.json'
BANKS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex3z01.json'}
FIG_SHA={'q2-three-branch-circuit': '27bf35a5a1f8b3d98a6527463652aa7950d76747d101e639bc764e021e7c02bd', 'q3-potential-circuit': '2dfb1d05ded3c9bb88895f9ee4c7e7650c10c183bc5bb1a18c9286997d6ae9b5', 'q4-resistor-network': 'b696e9e49389451f3a7d2ab68610187f9126154c2376970b3361b222e2d483ba', 'q5-shorted-network': 'bb01ca4abe0a5789ee1893efe4319f6cf7c65bae055c1fbc0ca0257772896829', 'q6-ammeter-circuit': 'a924f1de2024bf160e359a91425948a98428040d98c9abf921082e0e2c83739e', 'q9-parallel-batteries': '12c1f878a7200ebb240d9141ec11ca03f6f7ba09a721ef85336c3b97e86515d9'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex3')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=370 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Current Electricity',9)])
 assert review['transcription_digest']=='a90fe3fb4761476258c4d86e269a1be7ef7b724a68eb6b68c43a1163f9526321'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==9 and manifest['new_ordered_choices']==36
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Current Electricity':9}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(1,10)) and len({q['id'] for q in byno.values()})==9
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==6
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-current-electricity-ex3-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(1,10),'CE0186 CE0190 CE0191 CE0192 CE0193 CE0194 CE0195 CE0196 CE0197'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-current-electricity-pdf-ex3-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==22 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{2:'q2-three-branch-circuit',3:'q3-potential-circuit',4:'q4-resistor-network',5:'q5-shorted-network',6:'q6-ammeter-circuit',9:'q9-parallel-batteries'}[n]]] if n in (2,3,4,5,6,9) else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Current Electricity Exercise III p.22: nine cards, six circuit diagrams; production unverified')
if __name__=='__main__':main()
