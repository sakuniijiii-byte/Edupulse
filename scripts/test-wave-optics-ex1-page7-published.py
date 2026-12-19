#!/usr/bin/env python3
"""Guard source-reviewed Wave Optics p.7 content and printed codes."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex1z04.json';REVIEW='pdf-wave-optics-ex1-page7-source-review.json';MANIFEST='pdf-wave-optics-ex1-page7-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==10
 assert len(idx['files'])>=239 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|Wave Optics']>=65
 assert audit['transcription_digest']=='a5e97d5081833e8ac6471d0a5f03ff9b43c22894b990595683bb8b8bb69c951a'
 assert audit['production_verified'] is False and manifest['production_verified'] is False
 assert audit['publisher_code_exceptions']=={'72':'WO0073','73':'WO0074','74':'WO0075'}
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 assert [q['no'] for q in bank['questions']]==list(range(65,75))
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert q['id']==r['id'] and n==r['printed_number'] and q['sourcePage']==r['pdf_page']==7
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==audit['publisher_code_exceptions'].get(str(n),f'WO{n:04}')
  assert r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['c']=='Wave Optics' and q['lockOrder'] is True
  assert q['img']==[] and q['optionImages']==[[],[],[],[]]
 print('PASS Wave Optics I p.7 Q65–74: 10 cards, 40 choices, three unusual publisher codes; production unverified')
if __name__=='__main__':main()
