#!/usr/bin/env python3
"""Guard Wave Optics I Q101–120 transcription, all printed key cells and holds."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex1z06.json';REVIEW='pdf-wave-optics-ex1-pages10-11-source-review.json';MANIFEST='pdf-wave-optics-ex1-pages10-11-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==17
 assert len(idx['files'])>=241 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|Wave Optics']==1041+14*int((D/'physics-wave-optics-allen-pdf-wave-optics-ex3.json').exists())+9*int((D/'physics-wave-optics-allen-pdf-wave-optics-ex2z01.json').exists())+9*int((D/'physics-wave-optics-allen-pdf-wave-optics-ex2z02.json').exists())+12*int((D/'physics-wave-optics-allen-pdf-wave-optics-ex2z03.json').exists())
 assert audit['transcription_digest']=='9bd4e5c644c0069ed24e86c34016d679ec5b980b5c9bd382f0046326ec277e04'
 assert audit['production_verified'] is False and manifest['production_verified'] is False
 assert set(map(int,audit['held_source_questions']))=={105,116,119}
 assert set(q['no'] for q in bank['questions'])==set(range(101,121))-{105,116,119}
 assert manifest['bank_files']==[BANK]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 assert len(g.PRINTED_KEYS[PDF])==120 and audit['printed_key_q106_to_q120']==g.PRINTED_KEYS[PDF][105:]
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==(10 if n<=113 else 11)
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==f'WO{n+1:04}' and r['scientific_answer_check'] and r['transcribed_from_rendered_print']
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']=='Wave Optics'
  assert q['img']==[] and q['optionImages']==[[],[],[],[]]
 print('PASS Wave Optics I pp.10–11: 17 cards, 68 choices, full 120-cell printed grid, Q105/Q116/Q119 held; production unverified')
if __name__=='__main__':main()
