#!/usr/bin/env python3
"""Guard Thermal Physics I p.10 source keys and four ordered Newton-cooling curves."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z08.json';REVIEW='pdf-thermal-physics-ex1-page10-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page10-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==10
 assert len(idx['files'])>=249 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Thermal Properties of Matter']>=83
 assert audit['transcription_digest']=='d5797c9e6e6e27cb4a348045a4081b5e2032eea05557b0ce334a9061c01f84cd'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 codes={81:'HT0103',82:'HT0111',83:'HT0113',84:'HT0114',85:'HT0117',86:'HT0118',87:'HT0077',88:'HT0075',89:'HT0084',90:'HT0094'}
 figs={1:'bb0148b20685c572e60fa81ecc6fc4357a851b0890e38954d58890d3eb2d9ed8',
       2:'f6446fb65e306d799526a42cfa88a777ce87c804f78cff73fa23310e1cb94998',
       3:'e234797ff757b561b4cb5ca19867f6190168a80d1790ce73dcaa031067c916da',
       4:'1941521aea634f8901823e182727fe296ce6cbfad2d8d260e1c3538bfbcdd6a9'}
 assert audit['figure_sha256']=={str(k):v for k,v in figs.items()} and {q['no'] for q in bank['questions']}==set(range(81,91))
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==10
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']=='Thermal Properties of Matter'
  expected=[['pdf-figures/physics-thermal-properties-ex1-q090-opt'+str(i)+'.png'] for i in range(1,5)] if n==90 else [[],[],[],[]]
  assert q['optionImages']==r['ordered_option_figures']==expected and q['img']==r['stem_figures']==[]
  for i,refs in enumerate(q['optionImages'],1):
   for ref in refs:assert sha((R/'images'/ref).read_bytes())==figs[i]
 print('PASS Thermal Physics I p.10: ten cards, Q90 four ordered cooling curves, keys and codes; production unverified')
if __name__=='__main__':main()
