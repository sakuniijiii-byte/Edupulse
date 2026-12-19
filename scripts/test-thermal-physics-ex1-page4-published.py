#!/usr/bin/env python3
"""Guard Thermal Physics I PDF p.4 keys, code gaps, graphs and calorimetry."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z03.json';REVIEW='pdf-thermal-physics-ex1-page4-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page4-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==10
 assert len(idx['files'])>=244 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Thermal Properties of Matter']>=27
 assert audit['transcription_digest']=='8443e5a13c8b94dbb832fd7aa6a1b6557ebf0669689fe6ccd82a3ec157d188b0'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 codes={19:'HT0021',20:'HT0022',21:'HT0023',22:'HT0025',23:'HT0026',24:'HT0027',25:'HT0028',26:'HT0029',27:'HT0030',28:'HT0031'}
 figs={25:'fe5e68a82f1dd0ea33c41f89b9acda10b7dbae3245ce17c87ab1df4b2c4a8739',
       26:'90f673d53cd04914474477e7dfdf1b9221b4f03df3ab6d34cbb2465ea84aacb4'}
 assert audit['figure_sha256']=={str(n):v for n,v in figs.items()}
 assert {q['no'] for q in bank['questions']}==set(range(19,29))
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==4
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']=='Thermal Properties of Matter'
  assert q['optionImages']==[[],[],[],[]] and q['img']==r['stem_figures']==([f'pdf-figures/physics-thermal-properties-ex1-q{n:03}-diagram.png'] if n in figs else [])
  for ref in q['img']:assert sha((R/'images'/ref).read_bytes())==figs[n]
 print('PASS Thermal Physics I p.4: ten cards, two graphs, printed codes and keys; production unverified')
if __name__=='__main__':main()
