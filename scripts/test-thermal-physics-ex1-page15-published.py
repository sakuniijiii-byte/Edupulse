#!/usr/bin/env python3
"""Guard rendered Thermal Physics I p.15 speeds, notation, order and lunar hold."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z04.json'
REVIEW='pdf-thermal-physics-ex1-page15-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page15-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==13
 assert len(idx['files'])>=255 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Kinetic Theory of Gases']>=42
 assert audit['transcription_digest']=='36ca8387076e15b2d0f0ec0d0abbd35e72d3c75d5533f3df908d0d5c009e9d4b'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 assert set(audit['held_source_questions'])=={'141'} and manifest['held_questions']==[141]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 assert len(g.PRINTED_KEYS[PDF])==245 and audit['held_source_questions']['141']['printed_key']==g.PRINTED_KEYS[PDF][140]==1
 assert audit['held_source_questions']['141']['publisher_code']=='HT0167' and 'escape' in audit['held_source_questions']['141']['reason']
 assert {q['no'] for q in bank['questions']}==set(range(138,152))-{141}
 assert audit['figure_sha256']=={} and manifest['figure_files']=={}
 codes={138:'HT0163',139:'HT0165',140:'HT0166',141:'HT0167',142:'HT0168',143:'HT0169',144:'HT0170',145:'HT0171',146:'HT0172',147:'HT0173',148:'HT0174',149:'HT0175',150:'HT0176',151:'HT0177'}
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==15
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']==r['chapter']=='Kinetic Theory of Gases'
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Kinetic Theory I p.15: 13 speed cards, printed keys and codes, Q141 held; production unverified')
if __name__=='__main__':main()
