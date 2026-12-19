#!/usr/bin/env python3
"""Lock page-four Wave Optics source codes, 15 answers and canonical TeX alternatives."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex1z02.json';REVIEW='pdf-wave-optics-ex1-page4-source-review.json'
MANIFEST='pdf-wave-optics-ex1-page4-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==15
 assert len(idx['files'])>=237 and idx['files'].count(BANK)==1 and idx['chapterCounts']['Physics|Wave Optics']>=39
 assert audit['transcription_digest']=='30eecf564ff8d2de3925ab7dc59ee1253a848b08d8dcfb7e974999c87760968c'
 assert audit['production_verified'] is False and manifest['production_verified'] is False
 assert audit['publisher_code_exceptions']=={'35':'WO0206','38':'WO0207','40':'WO0208'}
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 assert [q['no'] for q in bank['questions']]==list(range(28,43))
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert q['id']==r['id'] and n==r['printed_number'] and q['sourcePage']==r['pdf_page']==4
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==audit['publisher_code_exceptions'].get(str(n),f'WO{n:04}')
  assert r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['c']=='Wave Optics' and q['lockOrder'] is True
  assert q['img']==[] and q['optionImages']==[[],[],[],[]]
 print('PASS Wave Optics I p.4 Q28–42: 15 cards, 60 ordered choices, three anomalous publisher codes; production unverified')
if __name__=='__main__':main()
