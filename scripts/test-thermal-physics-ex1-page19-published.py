#!/usr/bin/env python3
"""Guard Thermal Physics I p.19 PV paths, five source diagrams and ordered keys."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermodynamics-allen-pdf-thermal-ex1z02.json'
REVIEW='pdf-thermal-physics-ex1-page19-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page19-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==9
 assert len(idx['files'])>=260 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Thermodynamics']>=15
 assert audit['transcription_digest']=='69068170ff7e4893dcc09fe78b47d5d212be4f9db6dbb9af103840769883e82b'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 assert audit['held_source_questions']=={} and manifest['held_questions']==[]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 figs={193:'7f7332395ea10706659a2c7c6dfaca89ea09a8e9f0a81987dbf5824e23e34662',
 196:'6b631d4e7bd6afad335f93ee60c367cc85ea0886ef9760648a70aad14323656f',
 197:'02b01dda0b373ed8b2ec878f0d4bd9f26b3dcebc5160b68e08e9a51c12cefa50',
 198:'9c59cde08606c11559705e5de94b708936350987fb81b9732fe966725e95eab1',
 199:'0bc336c2db9e0c7b476bcca1344e81d0ae6500f49b87a7635d50fe6af230b4c9'}
 assert audit['figure_sha256']=={str(n):d for n,d in figs.items()} and {q['no'] for q in bank['questions']}==set(range(191,200))
 codes={191:'HT0225',192:'HT0224',193:'HT0313',194:'HT0232',195:'HT0251',196:'HT0221',197:'HT0222',198:'HT0223',199:'HT0229'}
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==19
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']==r['chapter']=='Thermodynamics'
  refs=[f'pdf-figures/physics-thermodynamics-ex1-q{n}-pv.png'] if n in figs else []
  assert q['img']==r['stem_figures']==refs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  for ref in refs:assert sha((R/'images'/ref).read_bytes())==figs[n]
 assert manifest['figure_files']=={str(n):f'pdf-figures/physics-thermodynamics-ex1-q{n}-pv.png' for n in figs}
 print('PASS Thermodynamics I p.19: nine cards, five source P–V paths, keys and codes; production unverified')
if __name__=='__main__':main()
