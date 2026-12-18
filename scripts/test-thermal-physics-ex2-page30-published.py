#!/usr/bin/env python3
"""Guard Exercise II p.30 source-locked Q38–49 and three contested/duplicate holds."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex2-page30-source-review.json';MANIFEST='pdf-thermal-physics-ex2-page30-chapter-manifest.json'
BANKS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex2z05.json',
 'Kinetic Theory of Gases':'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex2z05.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex2z05.json'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex2')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=279 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Thermal Properties of Matter',113),('Kinetic Theory of Gases',79),('Thermodynamics',71)])
 assert review['transcription_digest']=='e42fa0ba55bb58708c3268a00d480d8547276ae04eeca023b5e9fb6ffb911d09'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[39,40,48] and set(review['held_source_questions'])=={'39','40','48'}
 assert len(review['questions'])==manifest['new_questions']==9 and manifest['new_ordered_choices']==36
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Thermal Properties of Matter':2,'Kinetic Theory of Gases':5,'Thermodynamics':2}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(38,50))-{39,40,48} and len({q['id'] for q in byno.values()})==9
 assert manifest['figure_files']==review['figure_sha256']=={}
 assert review['held_source_questions']['39']['printed_key']==4 and 'equal increases' in review['held_source_questions']['39']['reason']
 assert review['held_source_questions']['40']['printed_key']==4 and 'um-allen-ex3-008' in review['held_source_questions']['40']['reason']
 assert review['held_source_questions']['48']['printed_key']==3 and 'isothermal' in review['held_source_questions']['48']['reason']
 codes=dict(zip(range(38,50),'HT0497 HT0498 HT0499 HT0500 HT0502 HT0503 HT0504 HT0505 HT0506 HT0507 HT0508 HT0509'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-thermal-physics-pdf-ex2-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==30 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[]
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Thermal Exercise II p.30: nine cards, Q39/Q40/Q48 held; production unverified')
if __name__=='__main__':main()
