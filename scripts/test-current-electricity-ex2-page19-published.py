#!/usr/bin/env python3
"""Guard Current Electricity II p.19 seven cards and three source circuits."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex2-page19-source-review.json';MANIFEST='pdf-current-electricity-ex2-page19-chapter-manifest.json'
BANKS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex2z05.json'}
FIG_SHA={'q30-circular-network': '55c94fab66c7edae291a7332e0ae7925fd59dd7cd57edc1691a7a54346b9a13c', 'q35-wheatstone-bridge': '289c0d435a806352984f61ee2fae5032ad38fdc65f674ee0d29ca3cb2f0a30eb', 'q36-series-parallel-network': '9b8954e77f2b9b8bdb0274c93ec26a080d8cd837b90f88e32901a4c2a3c54bed'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex2')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=379 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Current Electricity',65)])
 assert review['transcription_digest']=='a4c4cef5187c1f9dade31f9207cb829c60a31c45daa1d516d734e033ec2df96f'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Current Electricity':7}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(30,37)) and len({q['id'] for q in byno.values()})==7
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==3
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-current-electricity-ex2-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(30,37),'CE0265 CE0266 CE0267 CE0268 CE0269 CE0270 CE0271'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-current-electricity-pdf-ex2-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==19 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{30:'q30-circular-network',35:'q35-wheatstone-bridge',36:'q36-series-parallel-network'}[n]]] if n in (30,35,36) else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Current Electricity Exercise II p.19: seven cards, three source circuits; production unverified')
if __name__=='__main__':main()
