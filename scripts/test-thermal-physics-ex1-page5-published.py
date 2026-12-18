#!/usr/bin/env python3
"""Guard source-locked Thermal Physics I p.5 graph matching and four graph choices."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z04.json';REVIEW='pdf-thermal-physics-ex1-page5-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page5-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==8
 assert len(idx['files'])>=245 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Thermal Properties of Matter']>=35
 assert audit['transcription_digest']=='0ba850a514642eacbe264531a6aa99669edb90a8b177aff4e1bc535e4fc14da8'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 codes={29:'HT0032',30:'HT0033',31:'HT0034',32:'HT0036',33:'HT0311',34:'HT0038',35:'HT0039',36:'HT0040'}
 figs={'29':'f57f792e3381fbf499661e00ac3092c89e4a97a31c99b23dc4f5dcffa325fbf6',
 '33.1':'76cd2eda7b4b19c87a02fd1a8b750c5ba7a394a4c3fbb3770c5ddadf4736a65c',
 '33.2':'c99b30ae6eca2c79c4817f70ecc6ef4f314a62a9854277794a5fc50cd7c95648',
 '33.3':'2f4889535412c83d0d4a6db36e0c5d2b356b99b906e7029aaed5938d924d734b',
 '33.4':'bc5197acf4513d7de236e884e9e46165518ca83ee5333ddd3efb4a89c7ff5b9a'}
 assert audit['figure_sha256']==figs and {q['no'] for q in bank['questions']}==set(range(29,37))
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==5
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']=='Thermal Properties of Matter'
  assert q['img']==r['stem_figures']==(['pdf-figures/physics-thermal-properties-ex1-q029-diagram.png'] if n==29 else [])
  expected=[['pdf-figures/physics-thermal-properties-ex1-q033-opt'+str(i)+'.png'] for i in range(1,5)] if n==33 else [[],[],[],[]]
  assert q['optionImages']==r['ordered_option_figures']==expected
  for ref in q['img']+[x for group in q['optionImages'] for x in group]:
   k=('29' if n==29 else '33.'+ref.rsplit('opt',1)[1].split('.',1)[0]);assert sha((R/'images'/ref).read_bytes())==figs[k]
 print('PASS Thermal Physics I p.5: eight cards, graph/table, four ordered graph choices, Q33 HT0311; production unverified')
if __name__=='__main__':main()
