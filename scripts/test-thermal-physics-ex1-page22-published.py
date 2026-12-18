#!/usr/bin/env python3
"""Guard Thermodynamics I p.22 adiabatic Q222 source figure and Q221/Q224 holds."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermodynamics-allen-pdf-thermal-ex1z05.json'
REVIEW='pdf-thermal-physics-ex1-page22-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page22-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
FIG='pdf-figures/physics-thermodynamics-ex1-q222-curves.png'
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==7
 assert len(idx['files'])>=263 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Thermodynamics']>=38
 assert audit['transcription_digest']=='f4b36bbadf1239822cc0d1c4f316d14f2899a4df9d8f234a202626ad3a6efe0c'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 assert set(audit['held_source_questions'])=={'221','224'} and manifest['held_questions']==[221,224]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 assert {q['no'] for q in bank['questions']}==set(range(219,228))-{221,224}
 digest='4ce7619a273c3d89021b1132bb835bb9a8cd04d14d81cf3f33a2f2b8baacc564'
 assert audit['figure_sha256']=={'222':digest} and manifest['figure_files']=={'222':FIG}
 codes={219:'HT0240',220:'HT0241',221:'HT0243',222:'HT0244',223:'HT0253',224:'HT0254',225:'HT0255',226:'HT0256',227:'HT0257'}
 for n in (221,224):
  held=audit['held_source_questions'][str(n)]
  assert held['publisher_code']==codes[n] and held['printed_key']==g.PRINTED_KEYS[PDF][n-1] and held['pdf_page']==22 and held['reason']
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==22
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']==r['chapter']=='Thermodynamics'
  expected=[FIG] if n==222 else []
  assert q['img']==r['stem_figures']==expected and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  for image in expected:assert sha((R/'images'/image).read_bytes())==digest
 print('PASS Thermodynamics I p.22: seven cards, Q222 source curves, Q221/Q224 held; production unverified')
if __name__=='__main__':main()
