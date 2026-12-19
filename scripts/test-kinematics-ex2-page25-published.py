#!/usr/bin/env python3
"""Guard Kinematics Exercise II p.25 source graph, keys, routes and singular-motion hold."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf'
REVIEW='pdf-kinematics-ex2-page25-source-review.json';MANIFEST='pdf-kinematics-ex2-page25-chapter-manifest.json'
BANKS={'Motion in a Straight Line': 'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex2z03.json', 'Motion in a Plane': 'physics-motion-in-a-plane-allen-pdf-kinematics-ex2z03.json'}
FIG_SHA={'q22-slopes': '935103814a9dec223e7e1f56b3145991f8eabc6d80c30cc36bae04096eb613fc'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/kinematics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex2')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=311 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Motion in a Straight Line',91),('Motion in a Plane',118)])
 assert review['transcription_digest']=='03280367304d9d685987e35b83235b66cff6e6da0bdaedb125fb087cfc129410'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[20] and set(review['held_source_questions'])=={'20'}
 assert len(review['questions'])==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Motion in a Straight Line':3,'Motion in a Plane':4}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(19,27))-{20} and len({q['id'] for q in byno.values()})==7
 assert manifest['figure_files']=={'q22-slopes':'pdf-figures/physics-kinematics-ex2-q22-slopes.png'}
 assert sha((R/'images'/manifest['figure_files']['q22-slopes']).read_bytes())==review['figure_sha256']['q22-slopes']==FIG_SHA['q22-slopes']
 for n in (20,):
  assert review['held_source_questions'][str(n)]['printed_key']==k.PRINTED_KEYS[n-1] and review['held_source_questions'][str(n)]['reason']
 codes=dict(zip(range(19,27),'KN0308 KN0309 KN0310 KN0311 KN0312 KN0313 KN0314 KN0315'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-kinematics-pdf-ex2-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==25 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q22-slopes']] if n==22 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Kinematics Exercise II p.25: seven cards, Q20 held, one source graph; Exercise II in progress; production unverified')
if __name__=='__main__':main()
