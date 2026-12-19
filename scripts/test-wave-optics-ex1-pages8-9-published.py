#!/usr/bin/env python3
"""Protect Wave Optics I Q75–100 transcriptions, codes, math and three holds."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex1z05.json';REVIEW='pdf-wave-optics-ex1-pages8-9-source-review.json';MANIFEST='pdf-wave-optics-ex1-pages8-9-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==23
 assert len(idx['files'])>=240 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|Wave Optics']>=88
 assert audit['transcription_digest']=='618a53ca0f116dc0b993e42621f65c8a476d085bf17e3fce8ff2e9f84d0c01f4'
 assert audit['production_verified'] is False and manifest['production_verified'] is False
 assert set(map(int,audit['held_source_questions']))=={81,82,85}
 assert set(q['no'] for q in bank['questions'])==set(range(75,101))-{81,82,85}
 assert manifest['bank_files']==[BANK]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==(8 if n<=87 else 9)
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==f'WO{n+1:04}' and r['scientific_answer_check'] and r['transcribed_from_rendered_print']
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']=='Wave Optics'
  assert q['img']==[] and q['optionImages']==[[],[],[],[]]
 print('PASS Wave Optics I pp.8–9: 23 cards, 92 ordered choices, three held disputes; production unverified')
if __name__=='__main__':main()
