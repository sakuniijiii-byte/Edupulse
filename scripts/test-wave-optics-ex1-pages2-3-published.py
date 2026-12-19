#!/usr/bin/env python3
"""Protect 24 locally published Wave Optics cards, math, holds and source lineage."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data'
PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex1z01.json'
REVIEW='pdf-wave-optics-ex1-pages2-3-source-review.json'
MANIFEST='pdf-wave-optics-ex1-pages2-3-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());review=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 source=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 assert source['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==source['sha256']
 assert len(bank['questions'])==len(review['questions'])==manifest['new_questions']==24
 assert len(idx['files'])>=236 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|Wave Optics']>=24
 assert review['transcription_digest']=='95dd56034f22a7babfab915519d54731236f99982d7496ad17cc2d7aa8624a64'
 assert review['production_verified'] is False and manifest['production_verified'] is False
 assert set(map(int,review['held_source_questions']))=={5,11,23}
 assert set(q['no'] for q in bank['questions'])==set(range(1,28))-{5,11,23}
 spec2=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py')
 grid=importlib.util.module_from_spec(spec2);spec2.loader.exec_module(grid)
 for q,r in zip(bank['questions'],review['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page'] and q['c']=='Wave Optics'
  assert q['a']==r['printed_key']==grid.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
  assert sha(q['q'].encode())==r['stem_sha256']
  assert [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==4 and len(set(q['o']))==4 and r['scientific_answer_check']
 print('PASS 24 source-reviewed Wave Optics Q1–27 (Q5/Q11/Q23 held), canonical content digest pinned; production unverified')
if __name__=='__main__':main()
