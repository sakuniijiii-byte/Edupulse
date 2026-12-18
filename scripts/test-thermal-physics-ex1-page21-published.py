#!/usr/bin/env python3
"""Guard Thermodynamics I p.21 four ordered graphs, keys and three holds."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermodynamics-allen-pdf-thermal-ex1z04.json'
REVIEW='pdf-thermal-physics-ex1-page21-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page21-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def ref(i):return f'pdf-figures/physics-thermodynamics-ex1-q213-opt{i}.png'
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==8
 assert len(idx['files'])>=262 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Thermodynamics']>=31
 assert audit['transcription_digest']=='af033b78259c0a9eac6a55dd5c0b947654c823dbf6801062cc7aa1c7c8f7c9f1'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 assert set(audit['held_source_questions'])=={'216','217','218'} and manifest['held_questions']==[216,217,218]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 figs={1:'ee345738c8c40f1f3ce24750ef2e12000768690acbb936a6d6b77e9d34eea456',
 2:'2398b3e89fe7a1df3def20ace92932786e819f345f6769965f64398a268ddddd',
 3:'ad2a44ad55f369b2031c77e74e569915ef390b907e6e81a9c6b16707d5364516',
 4:'38ef08404b82dd1b14b76a43dd222d702bbf453788d7202e5e700ba25f2b73d6'}
 assert audit['figure_sha256']=={str(i):d for i,d in figs.items()} and manifest['figure_files']=={str(i):ref(i) for i in figs}
 assert {q['no'] for q in bank['questions']}==set(range(208,216))
 codes={208:'HT0263',209:'HT0252',210:'HT0258',211:'HT0264',212:'HT0236',213:'HT0234',214:'HT0249',215:'HT0250',216:'HT0235',217:'HT0237',218:'HT0239'}
 for n in (216,217,218):
  held=audit['held_source_questions'][str(n)]
  assert held['publisher_code']==codes[n] and held['printed_key']==g.PRINTED_KEYS[PDF][n-1] and held['pdf_page']==21 and held['reason']
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==21
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']==r['chapter']=='Thermodynamics'
  opts=[[ref(i)] for i in range(1,5)] if n==213 else [[],[],[],[]]
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==opts
  for i,images in enumerate(opts,1):
   for image in images:assert sha((R/'images'/image).read_bytes())==figs[i]
 print('PASS Thermodynamics I p.21: eight cards, Q213 four ordered graphs, three holds; production unverified')
if __name__=='__main__':main()
