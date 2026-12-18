#!/usr/bin/env python3
"""Guard Exercise II p.31 source-locked Q50–58, two diagrams and Q56 vibrational-mode hold."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex2-page31-source-review.json';MANIFEST='pdf-thermal-physics-ex2-page31-chapter-manifest.json'
BANKS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex2z06.json',
 'Kinetic Theory of Gases':'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex2z06.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex2z06.json'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex2')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=282 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Thermal Properties of Matter',116),('Kinetic Theory of Gases',82),('Thermodynamics',73)])
 assert review['transcription_digest']=='7b593479e4f6bce2587251a1cbe372d70ef2375c7c85beaaa4d2bfda3f501c98'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[56] and set(review['held_source_questions'])=={'56'}
 assert len(review['questions'])==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Thermal Properties of Matter':3,'Kinetic Theory of Gases':3,'Thermodynamics':2}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(50,59))-{56} and len({q['id'] for q in byno.values()})==8
 assert manifest['figure_files']=={'52':'pdf-figures/physics-thermal-ex2-q52-isobar.png',
                                '55':'pdf-figures/physics-thermal-ex2-q55-matching.png'}
 for n,digest in [('52','4932bcb4f456dc214ac42f2927700c25bfb28122a66e2a01fb9deeed5be97f9e'),
                  ('55','4e59f3ec41ce6767af1ba32b845fa81c4de988232bb8de0a7961f1f844f12b91')]:
  assert sha((R/'images'/manifest['figure_files'][n]).read_bytes())==review['figure_sha256'][n]==digest
 assert review['held_source_questions']['56']['printed_key']==4 and 'vibrational' in review['held_source_questions']['56']['reason']
 codes=dict(zip(range(50,59),'HT0510 HT0511 HT0512 HT0513 HT0514 HT0515 HT0516 HT0517 HT0518'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-thermal-physics-pdf-ex2-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==31 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][str(n)]] if str(n) in manifest['figure_files'] else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Thermal Exercise II p.31: eight cards, two figures, Q56 held; production unverified')
if __name__=='__main__':main()
