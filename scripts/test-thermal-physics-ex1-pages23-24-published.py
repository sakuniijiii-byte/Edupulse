#!/usr/bin/env python3
"""Guard the independently transcribed end of Thermal Exercise I, key, ordered diagrams and hold."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermodynamics-allen-pdf-thermal-ex1z06.json';REVIEW='pdf-thermal-physics-ex1-pages23-24-source-review.json';MANIFEST='pdf-thermal-physics-ex1-pages23-24-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==17
 assert len(idx['files'])>=264 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|Thermodynamics']>=55
 assert audit['transcription_digest']=='a7121839c7fdb3cb316d39408de91e937afeb89b3c85c0ee49ae47a42d65a0ba'
 assert sha(json.dumps(bank['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==audit['transcription_digest']
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 assert set(audit['held_source_questions'])=={'232'} and manifest['held_questions']==[232]
 assert 'total heat content' in audit['held_source_questions']['232']['reason']
 assert audit['held_source_questions']['232']['printed_key']==3 and audit['held_source_questions']['232']['publisher_code']=='HT0267'
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 assert {q['no'] for q in bank['questions']}==set(range(228,246))-{232}
 assert manifest['new_ordered_choices']==68 and len(manifest['figure_files'])==len(audit['figure_sha256'])==8
 for name,ref in manifest['figure_files'].items():
  assert ref==f'pdf-figures/physics-thermodynamics-ex1-{name}.png'
  assert sha((R/'images'/ref).read_bytes())==audit['figure_sha256'][name]
 codes=dict(zip(range(228,246),'HT0259 HT0261 HT0265 HT0266 HT0267 HT0269 HT0271 HT0233 HT0245 HT0247 HT0272 HT0309 HT0277 HT0278 HT0279 HT0275 HT0285 HT0292'.split()))
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==(23 if n<=236 else 24)
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert q['id']==q['qKey']==r['id']==f'physics-thermal-physics-pdf-ex1-q{n:03}'
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']==r['chapter']=='Thermodynamics'
  stem={231:['q231-paths'],234:['q234-processes'],238:['q238-container'],240:['q240-carnot'],241:['q240-carnot']}.get(n,[])
  assert q['img']==r['stem_figures']==[manifest['figure_files'][x] for x in stem]
  opts=[[manifest['figure_files'][f'q239-opt{i}']] if n==239 else [] for i in range(1,5)]
  assert q['optionImages']==r['ordered_option_figures']==opts
 assert bank['questions'][[q['no'] for q in bank['questions']].index(233)]['o'][0] != bank['questions'][[q['no'] for q in bank['questions']].index(233)]['o'][1]
 print('PASS Thermodynamics I pp.23–24: 17 cards, eight source crops, Q232 held; production unverified')
if __name__=='__main__':main()
