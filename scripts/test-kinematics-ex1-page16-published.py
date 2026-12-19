#!/usr/bin/env python3
"""Pinned Kinematics I p.16 printed grid and contradictory Q123 source crop."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Plane'
BANK='physics-motion-in-a-plane-allen-pdf-kinematics-ex1z07.json';REVIEW='pdf-kinematics-ex1-page16-source-review.json';MANIFEST='pdf-kinematics-ex1-page16-chapter-manifest.json'
KEY=[2,2,4,1,4,3,2,4,2,3,4,2,3];CODES=[f'KN{n:04}' for n in range(137,150)]
DIGEST='11584f316be3cffaee13dafea3dd511fba3e6d036caf5e659bb5777d4d582544'
FIGURES={}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][141:154]==KEY and sec['printed_key_pdf_page']==22
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])>=532 and idx['chapterCounts']['Physics|'+CH]>=162 and idx['files'].count(BANK)==1
 bank=json.loads((D/BANK).read_text());audit=json.loads((D/REVIEW).read_text());mf=json.loads((D/MANIFEST).read_text());qs=bank['questions'];rows=audit['questions']
 assert bank['chapter']==CH and bank['exercise']=='ex1' and bank['sourcePdf']==PDF and bank['sourceId']=='allen-pdf-kinematics'
 assert audit['source_sha256']==mf['source_sha256']==src['sha256'] and audit['printed_key_pdf_page']==22 and audit['source_question_pdf_pages']==[16]
 assert mf['bank_files']==[BANK] and mf['new_questions']==13 and mf['new_ordered_choices']==52 and mf['held_questions']==[]
 assert audit['held_source_questions']=={}
 assert [q['no'] for q in qs]==list(range(142,155)) and len(rows)==13
 assert audit['transcription_digest']==DIGEST==sha(json.dumps(qs,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 assert mf['figure_files']=={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in FIGURES} and audit['figure_sha256']==FIGURES
 for name,path in mf['figure_files'].items():assert sha((R/'images'/path).read_bytes())==FIGURES[name]
 for q,r in zip(qs,rows):
  n=q['no'];a=KEY[n-142]
  assert q['id']==q['qKey']==r['id']==f'physics-kinematics-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==16 and r['publisher_code']==CODES[n-142]
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1] and q['c']==r['chapter']==CH
  assert q['lockOrder'] is True and q['pdfReviewComplete'] is False and len(q['o'])==len(set(q['o']))==4
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choice_sha256']
  assert r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  imgs=[]
  assert q['img']==r['stem_figures']==imgs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 assert audit['production_verified'] is mf['production_verified'] is False
 print('PASS Kinematics I p.16: thirteen plane cards, source-reviewed equations; production unverified')
if __name__=='__main__':main()
