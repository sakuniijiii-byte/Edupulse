#!/usr/bin/env python3
"""Guard Thermal Exercise III p.34 Q1–10 source review, chapter routing and four holds."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex3-page34-source-review.json';MANIFEST='pdf-thermal-physics-ex3-page34-chapter-manifest.json'
BANKS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex3z01.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex3z01.json'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex3')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=290 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Thermal Properties of Matter',123),('Thermodynamics',79)])
 assert review['transcription_digest']=='22ff2113587c446100939e50bcde5e85adcc0f271ee8a2641fe4ef2c0e33d772'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[5,7,9,10] and set(review['held_source_questions'])=={'5','7','9','10'}
 assert len(review['questions'])==manifest['new_questions']==6 and manifest['new_ordered_choices']==24
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Thermal Properties of Matter':5,'Thermodynamics':1}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(1,11))-{5,7,9,10} and len({q['id'] for q in byno.values()})==6
 assert manifest['figure_files']==review['figure_sha256']=={}
 assert review['held_source_questions']['7']['printed_key']==4 and 'Exercise II Q33' in review['held_source_questions']['7']['reason']
 assert review['held_source_questions']['10']['printed_key']==2 and '304 W' in review['held_source_questions']['10']['reason']
 codes=dict(zip(range(1,11),'HT0395 HT0396 HT0397 HT0398 HT0400 HT0401 HT0402 HT0403 HT0404 HT0405'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-thermal-physics-pdf-ex3-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==34 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[]
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Thermal Exercise III p.34: six cards, Q5/Q7/Q9/Q10 held; production unverified')
if __name__=='__main__':main()
