#!/usr/bin/env python3
"""Guard Kinematics Exercise II pp.26–27 source graph, ordered x–t options and Q33 hold."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf'
REVIEW='pdf-kinematics-ex2-pages26-27-source-review.json';MANIFEST='pdf-kinematics-ex2-pages26-27-chapter-manifest.json'
BANKS={'Motion in a Straight Line': 'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex2z04.json', 'Motion in a Plane': 'physics-motion-in-a-plane-allen-pdf-kinematics-ex2z04.json'}
FIG_SHA={'q27-stop': 'ee8548e82e36624a32ca76499d3d17614c73460237f7a71d39a0452084c95474', 'q29-opt1': '6107bede5bf877a905737c3e6a501e0a20047dfee93017c24564b4b21dd5fc34', 'q29-opt2': 'a3d3d70299ddae5f5d404c1dd855d8e337f52289dd2361d3a662243eab7bdacb', 'q29-opt3': '6dd1c6bba315321bd01eb9805dfb2fc45b4e403745fe53c17c01e96d3399bc88', 'q29-opt4': 'd326e25aed38862a8ea257c0c8cbdc0c88f8b0cb4b578f21c4806b892c3f2f72', 'q35-apex': '54bfb2b7299c928d424f6bd05efcd361becaae734c8cc915f94ad84c06ffde26'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/kinematics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex2')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=313 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Motion in a Straight Line',94),('Motion in a Plane',123)])
 assert review['transcription_digest']=='f09256e6b905a5d2600c4b88cd019bfaff32ce5de1e9a0fbe01631fdd88bd04a'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[33] and set(review['held_source_questions'])=={'33'}
 assert len(review['questions'])==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Motion in a Straight Line':3,'Motion in a Plane':5}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(27,36))-{33} and len({q['id'] for q in byno.values()})==8
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==6
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-kinematics-ex2-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 assert review['held_source_questions']['33']['printed_key']==k.PRINTED_KEYS[32] and review['held_source_questions']['33']['reason']
 codes=dict(zip(range(27,36),'KN0316 KN0317 KN0318 KN0319 KN0320 KN0321 KN0322 KN0323 KN0324'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-kinematics-pdf-ex2-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==(26 if n<=34 else 27) and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q27-stop']] if n==27 else [manifest['figure_files']['q35-apex']] if n==35 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==([[manifest['figure_files'][f'q29-opt{i}']] for i in range(1,5)] if n==29 else [[],[],[],[]])
 print('PASS Kinematics Exercise II pp.26–27: eight cards, Q33 held, ordered x–t diagrams; Exercise II reviewed; production unverified')
if __name__=='__main__':main()
