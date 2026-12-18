#!/usr/bin/env python3
"""Guard rendered Thermal Physics I p.16 degrees of freedom, energy and four scientific holds."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z05.json'
REVIEW='pdf-thermal-physics-ex1-page16-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page16-chapter-manifest.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());idx=json.loads((D/'practice-bank-index.json').read_text());manifest=json.loads((D/MANIFEST).read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==audit['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 assert len(bank['questions'])==len(audit['questions'])==manifest['new_questions']==8
 assert len(idx['files'])>=256 and idx['files'].count(BANK)==1
 assert idx['chapterCounts']['Physics|Kinetic Theory of Gases']>=50
 assert audit['transcription_digest']=='6ddbabec04bd8e212e23d8da323b72899eb4ffe39ec7e34edda7725c6ee514df'
 assert audit['production_verified'] is False and manifest['production_verified'] is False and manifest['bank_files']==[BANK]
 assert set(audit['held_source_questions'])=={'154','155','158','160'} and manifest['held_questions']==[154,155,158,160]
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 assert len(g.PRINTED_KEYS[PDF])==245
 assert {q['no'] for q in bank['questions']}==set(range(152,164))-{154,155,158,160}
 assert audit['figure_sha256']=={} and manifest['figure_files']=={}
 codes={152:'HT0179',153:'HT0180',154:'HT0185',155:'HT0195',156:'HT0202',157:'HT0203',158:'HT0211',159:'HT0210',160:'HT0181',161:'HT0183',162:'HT0184',163:'HT0186'}
 for n in (154,155,158,160):
  held=audit['held_source_questions'][str(n)]
  assert held['publisher_code']==codes[n] and held['printed_key']==g.PRINTED_KEYS[PDF][n-1] and held['pdf_page']==16 and held['reason']
 for q,r in zip(bank['questions'],audit['questions']):
  n=q['no'];assert n==r['printed_number'] and q['sourcePage']==r['pdf_page']==16
  assert q['a']==r['printed_key']==g.PRINTED_KEYS[PDF][n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True and q['c']==r['chapter']=='Kinetic Theory of Gases'
  assert q['img']==r['stem_figures']==[] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Kinetic Theory I p.16: eight energy cards, printed keys and codes, four held; production unverified')
if __name__=='__main__':main()
