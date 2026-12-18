#!/usr/bin/env python3
"""Guard 16 canonical cards, 2 printed diagrams and 6 held source disputes."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex1z03.json';REVIEW='pdf-wave-optics-ex1-pages5-6-source-review.json'
MANIFEST='pdf-wave-optics-ex1-pages5-6-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==16
 assert len(idx['files'])>=238 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|Wave Optics']>=55
 assert audit['transcription_digest']=='cf608f55b808628774ab4268757775c729ffd1395db2185b3a682923d6e033b0'
 assert audit['production_verified'] is False and manifest['production_verified'] is False
 assert set(map(int,audit['held_source_questions']))=={44,47,50,53,59,64}
 assert set(q['no'] for q in bank['questions'])==set(range(43,65))-{44,47,50,53,59,64}
 assert manifest['bank_files']==[BANK]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 figures={60:'3233a453e80a451b09cfd12c93bc42a6e7884fcd1d9eebcac781e2c9944f14dd',
          62:'31579ed03f620d386ae3170dc6a31e8ea434bf046f2104543d237dd3bb1c3446'}
 assert audit['figure_sha256']=={str(n):digest for n,digest in figures.items()}
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==(5 if n<=53 else 6)
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==f'WO{n:04}' and r['scientific_answer_check'] and r['transcribed_from_rendered_print']
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']=='Wave Optics'
  assert q['optionImages']==[[],[],[],[]] and q['img']==r['stem_figures']==([f'pdf-figures/physics-wave-optics-ex1-q{n:03}-diagram.png'] if n in figures else [])
  for ref in q['img']:assert sha((R/'images'/ref).read_bytes())==figures[n]
 print('PASS Wave Optics I pp.5–6: 16 cards, 64 alternatives, 2 diagrams, 6 held cells; public production unverified')
if __name__=='__main__':main()
