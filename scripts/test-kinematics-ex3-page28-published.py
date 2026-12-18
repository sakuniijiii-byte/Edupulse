#!/usr/bin/env python3
"""Guard Kinematics Exercise III p.28 source keys, motion routes, two launch diagrams and Q3 hold."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf'
REVIEW='pdf-kinematics-ex3-page28-source-review.json';MANIFEST='pdf-kinematics-ex3-page28-chapter-manifest.json'
BANKS={'Motion in a Straight Line': 'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex3z01.json', 'Motion in a Plane': 'physics-motion-in-a-plane-allen-pdf-kinematics-ex3z01.json'}
FIG_SHA={'q7-launch': '6474da0819087b2a6b1df2b546b50498bad7e6763ff6aa37f36a99adf769fc53', 'q8-trajectory': '7f22d503006331b4a7c25322f0fea9dec84902935c81640d868339f379479d50'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/kinematics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex3')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=301 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Motion in a Straight Line',70),('Motion in a Plane',103)])
 assert review['transcription_digest']=='d736c97577bff473b1632a276b429b1b5f99c8f25da6a76761311b4238fe2eeb'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[3] and set(review['held_source_questions'])=={'3'}
 assert len(review['questions'])==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Motion in a Straight Line':4,'Motion in a Plane':3}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(1,9))-{3} and len({q['id'] for q in byno.values()})==7
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==2
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-kinematics-ex3-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 assert review['held_source_questions']['3']['printed_key']==k.PRINTED_KEYS[2] and review['held_source_questions']['3']['reason']
 codes=dict(zip(range(1,9),'KN0240 KN0244 KN0245 KN0246 KN0247 KN0249 KN0250 KN0251'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-kinematics-pdf-ex3-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==28 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q7-launch']] if n==7 else [manifest['figure_files']['q8-trajectory']] if n==8 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Kinematics Exercise III p.28: seven cards, Q3 held, two source diagrams; production unverified')
if __name__=='__main__':main()
