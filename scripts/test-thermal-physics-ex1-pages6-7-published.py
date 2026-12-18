#!/usr/bin/env python3
"""Guard Thermal Physics I pp.6–7 figure mapping, nonsequential codes and 21 printed keys."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z05.json';REVIEW='pdf-thermal-physics-ex1-pages6-7-source-review.json';MANIFEST='pdf-thermal-physics-ex1-pages6-7-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==17
 assert len(idx['files'])>=246 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Thermal Properties of Matter']>=52
 assert audit['transcription_digest']=='6b61ef1c76bdeecfc12fff2edd7ce28b15e278be597f53f2d98a2d68fce2de0a'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 codes={37:'HT0041',38:'HT0043',39:'HT0044',40:'HT0046',41:'HT0047',42:'HT0048',43:'HT0049',44:'HT0050',45:'HT0051',46:'HT0052',47:'HT0053',48:'HT0054',49:'HT0055',50:'HT0056',51:'HT0057',52:'HT0058',53:'HT0059',54:'HT0060',55:'HT0061',56:'HT0063',57:'HT0064'}
 figs={37:'49953a786a14dee0a64585228504ad2236e75ff459aaba678f24de0897c8ba54',
       38:'fc66621d95a069049da50052ad526f98735579817382c12553a399bb6e5fb6a8',
       39:'5b30f78e8a029cfcfe08e576912c133172404fb07782fd992cb4dc35f4b4fee6'}
 assert audit['figure_sha256']=={str(n):v for n,v in figs.items()}
 assert {q['no'] for q in bank['questions']}==set(range(37,58))-{41,42,43,48}
 assert set(map(int,audit['held_source_questions']))=={41,42,43,48} and manifest['held_questions']==[41,42,43,48]
 for n,item in audit['held_source_questions'].items():
  assert item['printed_key']==g.PRINTED_KEYS[PDF][int(n)-1] and item['reason'] and item['publisher_code']==codes[int(n)]
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==(6 if n<=46 else 7)
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']=='Thermal Properties of Matter'
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
  assert q['img']==r['stem_figures']==([f'pdf-figures/physics-thermal-properties-ex1-q{n:03}-diagram.png'] if n in figs else [])
  for ref in q['img']:assert sha((R/'images'/ref).read_bytes())==figs[n]
 print('PASS Thermal Physics I pp.6–7: 17 cards, four held cells, three diagrams, formulas, source codes and keys; production unverified')
if __name__=='__main__':main()
