#!/usr/bin/env python3
"""Guard printed Exercise II p.27 Q10–19, Q13/Q14 disputes and source P–V diagram."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex2-page27-source-review.json';MANIFEST='pdf-thermal-physics-ex2-page27-chapter-manifest.json'
BANKS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex2z02.json',
 'Kinetic Theory of Gases':'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex2z02.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex2z02.json'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex2')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=270 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Thermal Properties of Matter',105),('Kinetic Theory of Gases',72),('Thermodynamics',61)])
 assert review['transcription_digest']=='7c772e5a3ba1ecd9a1f14dc3e5c3c731076c4f44f4e76dc712a881077ed659ef'
 assert review['production_verified'] is manifest['production_verified'] is False
 assert set(review['held_source_questions'])=={'13','14'} and manifest['held_questions']==[13,14]
 assert review['held_source_questions']['13']['printed_key']==2 and 'Cp−Cv=R' in review['held_source_questions']['13']['reason']
 assert review['held_source_questions']['14']['printed_key']==2 and 'Carnot' in review['held_source_questions']['14']['reason']
 assert len(review['questions'])==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Thermal Properties of Matter':4,'Kinetic Theory of Gases':2,'Thermodynamics':2}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(10,20))-{13,14} and len({q['id'] for q in byno.values()})==8
 assert manifest['figure_files']=={'10':'pdf-figures/physics-thermal-ex2-q10-paths.png'}
 assert sha((R/'images'/manifest['figure_files']['10']).read_bytes())==review['figure_sha256']['10']=='47afe88722bf261172911fd9fc4cbef655ccc9f1a5a7d0d36f97b9af912255c0'
 codes=dict(zip(range(10,20),'HT0342 HT0343 HT0344 HT0345 HT0346 HT0347 HT0348 HT0354 HT0355 HT0356'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-thermal-physics-pdf-ex2-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==27 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['10']] if n==10 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Thermal Exercise II p.27: eight cards, Q10 figure, Q13/Q14 held; production unverified')
if __name__=='__main__':main()
