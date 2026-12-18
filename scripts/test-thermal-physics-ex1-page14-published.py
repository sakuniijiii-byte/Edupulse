#!/usr/bin/env python3
"""Guard Kinetic Theory Exercise I p.14 root-mean-square speeds, Q132 diagram and full printed key grid."""
from pathlib import Path
import hashlib,json,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z03.json';REVIEW='pdf-thermal-physics-ex1-page14-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page14-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==12
 assert len(idx['files'])>=254 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Kinetic Theory of Gases']>=29 and idx['chapterCounts']['Physics|Thermal Properties of Matter']>=98
 assert audit['transcription_digest']=='b7d08bffc21ce5870bd1064670157180739cbfc7aaf53fe1264718f01bc79e93'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 assert audit['held_source_questions']=={} and manifest['held_questions']==[]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 assert len(g.PRINTED_KEYS[PDF])==245 and audit['figure_sha256']=={'132':'af167115a5a1c63c78ba6141bb5e4b79c738f4e40210062e959b258e5d774e7e'}
 assert {q['no'] for q in bank['questions']}==set(range(126,138))
 codes={**{n:f'HT{n+21:04}' for n in range(126,132)},132:'HT0154',133:'HT0157',134:'HT0158',135:'HT0160',136:'HT0161',137:'HT0162'}
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==14
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']==r['chapter']=='Kinetic Theory of Gases'
  expected=['pdf-figures/physics-kinetic-theory-ex1-q132-pv.png'] if n==132 else []
  assert q['optionImages']==r['ordered_option_figures']==[[],[],[],[]] and q['img']==r['stem_figures']==expected
  for ref in expected:assert sha((R/'images'/ref).read_bytes())==audit['figure_sha256']['132']
 print('PASS Kinetic Theory I p.14: twelve KTG cards, source P–V diagram, full printed key grid; production unverified')
if __name__=='__main__':main()
