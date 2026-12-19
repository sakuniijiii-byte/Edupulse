#!/usr/bin/env python3
"""Guard SHM Exercise I pp.9–10 eleven cards, two Earth-scale pendulum holds."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex1-pages9-10-source-review.json';MANIFEST='pdf-shm-ex1-pages9-10-chapter-manifest.json'
BANKS={'Oscillations': 'physics-oscillations-allen-pdf-shm-ex1z08.json'}
FIG_SHA={}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex1')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=326 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Oscillations',137)])
 assert review['transcription_digest']=='e8dc1e9a588a39dd48b40eef2f159b6cf8350d2cddd7f6efe3f1b6ee70050a44'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[96,97] and set(review['held_source_questions'])=={'96','97'}
 assert len(review['questions'])==manifest['new_questions']==11 and manifest['new_ordered_choices']==44
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Oscillations':11}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(89,102))-{96,97} and len({q['id'] for q in byno.values()})==11
 assert manifest['figure_files']==review['figure_sha256']=={}
 for n in (96,97):
  assert review['held_source_questions'][str(n)]['printed_key']==k.PRINTED_KEYS[n-1] and review['held_source_questions'][str(n)]['reason']
 codes=dict(zip(range(89,102),'SH0096 SH0097 SH0098 SH0099 SH0100 SH0101 SH0103 SH0104 SH0105 SH0106 SH0107 SH0108 SH0109'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-shm-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==(9 if n<=100 else 10) and q['section']=='ex1' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[]
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS SHM Exercise I pp.9–10: eleven cards, Q96/Q97 held; Exercise I reviewed; production unverified')
if __name__=='__main__':main()
