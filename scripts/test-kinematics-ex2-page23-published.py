#!/usr/bin/env python3
"""Guard Kinematics Exercise II p.23 printed grid, routes and Q6 hold."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf'
REVIEW='pdf-kinematics-ex2-page23-source-review.json';MANIFEST='pdf-kinematics-ex2-page23-chapter-manifest.json'
BANKS={'Motion in a Straight Line': 'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex2z01.json', 'Motion in a Plane': 'physics-motion-in-a-plane-allen-pdf-kinematics-ex2z01.json'}
FIG_SHA={}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/kinematics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex2')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=307 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Motion in a Straight Line',83),('Motion in a Plane',110)])
 assert review['transcription_digest']=='9fef8984626ca00afffc956857578456943fe0d39aab595cd5796cc8bf266a92'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[6] and set(review['held_source_questions'])=={'6'}
 assert len(review['questions'])==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Motion in a Straight Line':3,'Motion in a Plane':4}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(1,9))-{6} and len({q['id'] for q in byno.values()})==7
 assert manifest['figure_files']==review['figure_sha256']=={}
 for n in (6,):
  assert review['held_source_questions'][str(n)]['printed_key']==k.PRINTED_KEYS[n-1] and review['held_source_questions'][str(n)]['reason']
 codes=dict(zip(range(1,9),'KN0231 KN0232 KN0233 KN0234 KN0235 KN0236 KN0237 KN0238'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-kinematics-pdf-ex2-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==23 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[]
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Kinematics Exercise II p.23: seven cards, Q6 held; Exercise II in progress; production unverified')
if __name__=='__main__':main()
