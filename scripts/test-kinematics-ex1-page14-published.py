#!/usr/bin/env python3
"""Pinned Kinematics I p.14 printed grid and contradictory Q123 source crop."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Plane'
BANK='physics-motion-in-a-plane-allen-pdf-kinematics-ex1z05.json';REVIEW='pdf-kinematics-ex1-page14-source-review.json';MANIFEST='pdf-kinematics-ex1-page14-chapter-manifest.json'
KEY=[2,3,1,1,4,4,3,2,4,3,4,3];CODES=['KN0115','KN0116','KN0117','KN0118','KN0119','KN0120','KN0121','KN0122','KN0229','KN0123','KN0124','KN0223']
DIGEST='4532858b6c14c8cf8b5ced9dec694181f8dd731a0d0122b78f05de562b6020ad'
FIGURES={'q123-held-trajectories':'c6045e90d76af71392add855700b9124ff6d357ef612c947caa985426bdfd6fb','q126-trajectory':'395bbcbd31ba2810bf5a08855b7c9e4ec66ac836b067c8d80669930d26d29803'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][117:129]==KEY and sec['printed_key_pdf_page']==22
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])>=530 and idx['chapterCounts']['Physics|'+CH]>=137 and idx['files'].count(BANK)==1
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());mf=json.loads((D/MANIFEST).read_text());qs=bank['questions'];rows=audit['questions']
 assert bank['chapter']==CH and bank['exercise']=='ex1' and bank['sourcePdf']==PDF and bank['sourceId']=='allen-pdf-kinematics'
 assert audit['source_sha256']==mf['source_sha256']==src['sha256'] and audit['printed_key_pdf_page']==22 and audit['source_question_pdf_pages']==[14]
 assert mf['bank_files']==[BANK] and mf['new_questions']==11 and mf['new_ordered_choices']==44 and mf['held_questions']==[123]
 held=audit['held_source_questions']['123'];assert held['printed_key']==4 and held['publisher_code']=='KN0120' and 'all of the above' in held['reason'].lower()
 assert held['source_figure']=='pdf-figures/physics-kinematics-ex1-q123-held-trajectories.png'
 assert [q['no'] for q in qs]==sorted(set(range(118,130))-{123}) and len(rows)==11
 assert audit['transcription_digest']==DIGEST==sha(json.dumps(qs,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 assert mf['figure_files']=={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in FIGURES} and audit['figure_sha256']==FIGURES
 for name,path in mf['figure_files'].items():assert sha((R/'images'/path).read_bytes())==FIGURES[name]
 for q,r in zip(qs,rows):
  n=q['no'];a=KEY[n-118]
  assert q['id']==q['qKey']==r['id']==f'physics-kinematics-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==14 and r['publisher_code']==CODES[n-118]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1] and q['c']==r['chapter']==CH
  assert q['lockOrder'] is True and q['pdfReviewComplete'] is False and len(q['o'])==len(set(q['o']))==4
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  imgs=[mf['figure_files']['q126-trajectory']] if n==126 else []
  assert q['img']==r['stem_figures']==imgs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 assert audit['production_verified'] is mf['production_verified'] is False
 print('PASS Kinematics I p.14: eleven plane cards, contradictory Q123 held, two source figures; production unverified')
if __name__=='__main__':main()
