#!/usr/bin/env python3
"""Guard Thermal Physics I p.20 six source diagrams, Q203 ordered graphs, keys and codes."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermodynamics-allen-pdf-thermal-ex1z03.json'
REVIEW='pdf-thermal-physics-ex1-page20-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page20-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def ref(name):return 'pdf-figures/physics-thermodynamics-ex1-'+name+'.png'
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==8
 assert len(idx['files'])>=261 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Thermodynamics']>=23
 assert audit['transcription_digest']=='69f1baab885aeab4479a767dea6041f186cda79a2e09e9c5ea05c45c06f10fb7'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 assert audit['held_source_questions']=={} and manifest['held_questions']==[]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 figs={'q200-cycles':'c18e95d79489db0546df7cb810a62b5200bef39b4501a4044f9eaef95d82f83b',
 'q201-pv':'621b03af6baeee60ec07f3eb7a6366f6a4beb36ce040a345ce58d42956c930f7',
 'q203-opt1':'a160f83836aa3e254837c5e3286c8babd17cc7d1d2bbc967c1dc6c21287dd78f',
 'q203-opt2':'588276ec7c52c52baf14d6fe1c094eb6b7c3a479d41fe1a6e127b07d53a3bc03',
 'q203-opt3':'926c9f0880afcd99306ed012b6bc29e728c1491ff800abb6b2b6020b05ef9ca3',
 'q203-opt4':'4ad1e760e5c99b39b50bd841811fc73bca98e051d75d919628661a97ef9b7059'}
 assert audit['figure_sha256']==figs and manifest['figure_files']=={k:ref(k) for k in figs}
 assert {q['no'] for q in bank['questions']}==set(range(200,208))
 codes={200:'HT0231',201:'HT0260',202:'HT0262',203:'HT0268',204:'HT0270',205:'HT0242',206:'HT0246',207:'HT0248'}
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==20
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']==r['chapter']=='Thermodynamics'
  expected=[ref(f'q{n}-cycles' if n==200 else f'q{n}-pv')] if n in (200,201) else []
  opts=[[ref(f'q203-opt{i}')] for i in range(1,5)] if n==203 else [[],[],[],[]]
  assert q['img']==r['stem_figures']==expected and q['optionImages']==r['ordered_option_figures']==opts
  for image in expected+[x for group in opts for x in group]:
   name=image.split('/')[-1].removeprefix('physics-thermodynamics-ex1-').removesuffix('.png')
   assert sha((R/'images'/image).read_bytes())==figs[name]
 print('PASS Thermodynamics I p.20: eight cards, six figures, Q203 ordered options, keys and codes; production unverified')
if __name__=='__main__':main()
