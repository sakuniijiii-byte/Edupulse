#!/usr/bin/env python3
"""Guard SHM Exercise III pp.16–17 printed grid, O–P diagram and science keys."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex3-pages16-17-source-review.json';MANIFEST='pdf-shm-ex3-pages16-17-chapter-manifest.json'
BANKS={'Oscillations': 'physics-oscillations-allen-pdf-shm-ex3z02.json'}
FIG_SHA={'q11-mean-point': '927ae20084581fb4920df3caf0d7bc9b6479580f1fb0f5226003dc5e70a82df8'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex3')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=315 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Oscillations',18)])
 assert review['transcription_digest']=='4c0b1360e8534afc5858e688a968641392fb60a3745a62b1150b03b9dc522cb1'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==10 and manifest['new_ordered_choices']==40
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Oscillations':10}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(10,20)) and len({q['id'] for q in byno.values()})==10
 assert manifest['figure_files']=={'q11-mean-point':'pdf-figures/physics-shm-ex3-q11-mean-point.png'}
 assert sha((R/'images'/manifest['figure_files']['q11-mean-point']).read_bytes())==review['figure_sha256']['q11-mean-point']==FIG_SHA['q11-mean-point']
 codes=dict(zip(range(10,20),'SH0153 SH0154 SH0155 SH0118 SH0120 SH0121 SH0122 SH0123 SH0125 SH0126'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-shm-pdf-ex3-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==(16 if n<=18 else 17) and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q11-mean-point']] if n==11 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS SHM Exercise III pp.16–17: ten cards and O–P diagram; Exercise III reviewed; production unverified')
if __name__=='__main__':main()
