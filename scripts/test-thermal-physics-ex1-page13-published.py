#!/usr/bin/env python3
"""Guard Kinetic Theory Exercise I p.13 gas laws, ordered graphs, held Q125."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z02.json';REVIEW='pdf-thermal-physics-ex1-page13-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page13-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==11
 assert len(idx['files'])>=253 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Kinetic Theory of Gases']>=17 and idx['chapterCounts']['Physics|Thermal Properties of Matter']>=98
 assert audit['transcription_digest']=='8073823e1ae850fdee66ed440c029f95fb025ae14544792d293722c32eae3e01'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 assert set(audit['held_source_questions'])=={'125'} and manifest['held_questions']==[125]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 assert audit['held_source_questions']['125']['printed_key']==g.PRINTED_KEYS[PDF][124]==4
 assert audit['held_source_questions']['125']['publisher_code']=='HT0146' and 'volume' in audit['held_source_questions']['125']['reason']
 figs={1:'14f7eb08a99d2f8098f879060c193d03252ce4d78802b5c8450feb4a31ff0bd9',
 2:'a5287169fada3ec92b0a96c692275d37e935787edffeb20138fee59377a47c64',
 3:'ccb77bd6ce07f3235cae2ee77ae65f8201db6d278b99a010a3ebd063150d27e7',
 4:'b1676c76f9dda922ffe857782462db4cab7b5578d14dfa650db375718ae14483'}
 assert audit['figure_sha256']=={str(i):v for i,v in figs.items()} and {q['no'] for q in bank['questions']}==set(range(114,126))-{125}
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==13
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==f'HT{n+21:04}' and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']==r['chapter']=='Kinetic Theory of Gases'
  expected=[['pdf-figures/physics-kinetic-theory-ex1-q123-opt'+str(i)+'.png'] for i in range(1,5)] if n==123 else [[],[],[],[]]
  assert q['optionImages']==r['ordered_option_figures']==expected and q['img']==r['stem_figures']==[]
  for i,refs in enumerate(q['optionImages'],1):
   for ref in refs:assert sha((R/'images'/ref).read_bytes())==figs[i]
 print('PASS Kinetic Theory I p.13: eleven gas-law cards, four ordered graph choices, Q125 held; production unverified')
if __name__=='__main__':main()
