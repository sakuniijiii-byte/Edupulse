#!/usr/bin/env python3
"""Guard Kinematics Exercise III p.29 source keys, motion routes and Q12/Q13 holds."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf'
REVIEW='pdf-kinematics-ex3-page29-source-review.json';MANIFEST='pdf-kinematics-ex3-page29-chapter-manifest.json'
BANKS={'Motion in a Straight Line': 'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex3z02.json', 'Motion in a Plane': 'physics-motion-in-a-plane-allen-pdf-kinematics-ex3z02.json'}
FIG_SHA={}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/kinematics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex3')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=303 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Motion in a Straight Line',76),('Motion in a Plane',105)])
 assert review['transcription_digest']=='e3f6f4310817ca163f22f2bbf8c4e5a4a3dd422d66b92aa2cbebc919cc8294e2'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[12,13] and set(review['held_source_questions'])=={'12','13'}
 assert len(review['questions'])==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Motion in a Straight Line':6,'Motion in a Plane':2}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(9,19))-{12,13} and len({q['id'] for q in byno.values()})==8
 assert manifest['figure_files']==review['figure_sha256']=={}
 for n in (12,13):
  assert review['held_source_questions'][str(n)]['printed_key']==k.PRINTED_KEYS[n-1] and review['held_source_questions'][str(n)]['reason']
 codes=dict(zip(range(9,19),'KN0252 KN0253 KN0254 KN0255 KN0256 KN0258 KN0259 KN0260 KN0262 KN0263'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-kinematics-pdf-ex3-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==29 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[]
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Kinematics Exercise III p.29: eight cards, Q12/Q13 held; production unverified')
if __name__=='__main__':main()
