#!/usr/bin/env python3
"""Guard SHM Exercise I p.7 ten cards and four independently cropped spring schematics."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex1-page7-source-review.json';MANIFEST='pdf-shm-ex1-page7-chapter-manifest.json'
BANKS={'Oscillations': 'physics-oscillations-allen-pdf-shm-ex1z06.json'}
FIG_SHA={'q72-double-spring': '57d7472b5f1a53559e1843f846ba2b1f5eacb89059e6000b47a2926b12274207', 'q73-asymmetric-springs': '3fc086e31ba18117e19c2ca0200b9a48a46d655c84796846d03a1b7ef1adba5a', 'q75-series-springs': '62375f556c1081043fc8d775c958205dbf0bb641fdcfb98c3532cdb725ab4d03', 'q76-parallel-springs': '4d6a95cc2568644c30279d696578271654a0835de13026d5e03d8aeb4f7b3bc0'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex1')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=324 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Oscillations',114)])
 assert review['transcription_digest']=='3510dd480c489beb7b59e6ead69f98f42703dba6b3cdceacb5f61a14105489e7'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==10 and manifest['new_ordered_choices']==40
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Oscillations':10}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(67,77)) and len({q['id'] for q in byno.values()})==10
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==4
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-shm-ex1-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(67,77),'SH0070 SH0071 SH0072 SH0073 SH0074 SH0075 SH0076 SH0077 SH0078 SH0079'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-shm-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==7 and q['section']=='ex1' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{72:'q72-double-spring',73:'q73-asymmetric-springs',75:'q75-series-springs',76:'q76-parallel-springs'}[n]]] if n in (72,73,75,76) else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS SHM Exercise I p.7: ten cards, four source spring schematics; production unverified')
if __name__=='__main__':main()
