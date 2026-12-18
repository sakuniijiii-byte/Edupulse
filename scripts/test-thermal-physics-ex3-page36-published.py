#!/usr/bin/env python3
"""Guard Thermal Exercise III p.36 final Q20–23 source-locked cycle and printed key."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex3-page36-source-review.json';MANIFEST='pdf-thermal-physics-ex3-page36-chapter-manifest.json'
BANKS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex3z03.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex3z03.json'}
FIG_SHA={'q20-cycle': 'eaebf9a895c53c48f6417c572905c9d76bc50b358fda207cd6fb115988e73751'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex3')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=295 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Thermal Properties of Matter',125),('Thermodynamics',85)])
 assert review['transcription_digest']=='87d2a0f57e6b54dcfda294baad8ab6f851c69fb9657c9208e901c2dc95188f54'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==4 and manifest['new_ordered_choices']==16
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Thermal Properties of Matter':1,'Thermodynamics':3}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(20,24)) and len({q['id'] for q in byno.values()})==4
 assert manifest['figure_files']=={'q20-cycle':'pdf-figures/physics-thermal-ex3-q20-cycle.png'}
 assert sha((R/'images'/manifest['figure_files']['q20-cycle']).read_bytes())==review['figure_sha256']['q20-cycle']==FIG_SHA['q20-cycle']
 codes=dict(zip(range(20,24),'HT0422 HT0423 HT0424 HT0300'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-thermal-physics-pdf-ex3-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==36 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q20-cycle']] if n==20 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Thermal Exercise III p.36: four cards, one source P–V cycle; Exercise III reviewed; production unverified')
if __name__=='__main__':main()
