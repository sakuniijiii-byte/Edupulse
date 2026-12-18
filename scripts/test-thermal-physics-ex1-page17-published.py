#!/usr/bin/env python3
"""Guard rendered Thermal Physics I p.17 mixture energy, heat capacity and three scientific holds."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z06.json'
REVIEW='pdf-thermal-physics-ex1-page17-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page17-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==11
 assert len(idx['files'])>=257 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Kinetic Theory of Gases']>=61
 assert audit['transcription_digest']=='07d9a4ffa18536b1ad269d8b7682569ac50df0e619103a424f1152ef118be636'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 assert set(audit['held_source_questions'])=={'166','174','175'} and manifest['held_questions']==[166,174,175]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 assert len(g.PRINTED_KEYS[PDF])==245
 assert {q['no'] for q in bank['questions']}==set(range(164,178))-{166,174,175}
 assert audit['figure_sha256']=={} and manifest['figure_files']=={}
 codes={164:'HT0190',165:'HT0191',166:'HT0193',167:'HT0197',168:'HT0198',169:'HT0199',170:'HT0200',171:'HT0204',172:'HT0209',173:'HT0189',174:'HT0205',175:'HT0206',176:'HT0192',177:'HT0196'}
 for n in (166,174,175):
  held=audit['held_source_questions'][str(n)]
  assert held['publisher_code']==codes[n] and held['printed_key']==g.PRINTED_KEYS[PDF][n-1] and held['pdf_page']==17 and held['reason']
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==17
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']==r['chapter']=='Kinetic Theory of Gases'
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Kinetic Theory I p.17: eleven energy cards, printed keys and codes, three held; production unverified')
if __name__=='__main__':main()
