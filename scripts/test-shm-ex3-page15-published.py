#!/usr/bin/env python3
"""Guard SHM Exercise III p.15 printed grid, source phase diagram and Q6 hold."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex3-page15-source-review.json';MANIFEST='pdf-shm-ex3-page15-chapter-manifest.json'
BANKS={'Oscillations': 'physics-oscillations-allen-pdf-shm-ex3z01.json'}
FIG_SHA={'q1-phases': 'b26a6127ac72a64950fc4b5f439c9d62ea500faddd073a8e9429f0087e5e8030'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex3')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=314 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Oscillations',8)])
 assert review['transcription_digest']=='bea94527bb74f14032b0401454c1408cf5734b8a2dce4523769ffb2e3371195d'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[6] and set(review['held_source_questions'])=={'6'}
 assert len(review['questions'])==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Oscillations':8}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(1,10))-{6} and len({q['id'] for q in byno.values()})==8
 assert manifest['figure_files']=={'q1-phases':'pdf-figures/physics-shm-ex3-q1-phases.png'}
 assert sha((R/'images'/manifest['figure_files']['q1-phases']).read_bytes())==review['figure_sha256']['q1-phases']==FIG_SHA['q1-phases']
 assert review['held_source_questions']['6']['printed_key']==k.PRINTED_KEYS[5] and review['held_source_questions']['6']['reason']
 codes=dict(zip(range(1,10),'SH0142 SH0144 SH0145 SH0146 SH0147 SH0148 SH0149 SH0150 SH0151'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-shm-pdf-ex3-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==15 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q1-phases']] if n==1 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS SHM Exercise III p.15: eight cards, Q6 held and source phase diagram; production unverified')
if __name__=='__main__':main()
