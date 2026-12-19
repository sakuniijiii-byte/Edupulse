#!/usr/bin/env python3
"""Pinned Kinematics I PDF p.20 one- and two-dimensional relative motion."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';STRAIGHT='Motion in a Straight Line';PLANE='Motion in a Plane'
BANKS={STRAIGHT:'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z14.json',PLANE:'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z11.json'}
REVIEW='pdf-kinematics-ex1-page20-source-review.json';MANIFEST='pdf-kinematics-ex1-page20-chapter-manifest.json'
KEY=[1,4,2,2,1,2,1,1,3];CODES=[f'KN{n:04}' for n in range(181,190)]
DIGEST='79f266d06497c1ddea0983d15633d0ab864d312dbf42c5939bf327d6467ea959'
FIGURES={}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][186:195]==KEY and sec['printed_key_pdf_page']==22
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])>=539 and idx['chapterCounts']['Physics|'+STRAIGHT]>=140 and idx['chapterCounts']['Physics|'+PLANE]>=186
 audit=json.loads((D/REVIEW).read_text());mf=json.loads((D/MANIFEST).read_text());assert audit['source_sha256']==mf['source_sha256']==src['sha256']
 assert audit['source_question_pdf_pages']==[20] and audit['printed_key_pdf_page']==22 and audit['held_source_questions']=={}
 assert mf['bank_files']==list(BANKS.values()) and mf['chapter_bank_files']==BANKS and mf['new_questions']==9 and mf['new_ordered_choices']==36 and mf['held_questions']==[]
 qs=[]
 for ch,f in BANKS.items():
  assert idx['files'].count(f)==1;b=json.loads((D/f).read_text());assert b['chapter']==ch and b['exercise']=='ex1' and b['sourcePdf']==PDF and b['sourceId']=='allen-pdf-kinematics'
  qs.extend(b['questions'])
 qs.sort(key=lambda q:q['no']);rows=audit['questions'];assert [q['no'] for q in qs]==list(range(187,196)) and len(rows)==9
 assert audit['transcription_digest']==DIGEST==sha(json.dumps(qs,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 assert mf['figure_files']=={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in FIGURES} and audit['figure_sha256']==FIGURES
 for name,path in mf['figure_files'].items():assert sha((R/'images'/path).read_bytes())==FIGURES[name]
 for q,r in zip(qs,rows):
  n=q['no'];a=KEY[n-187];ch=STRAIGHT if n<=192 else PLANE
  assert q['id']==q['qKey']==r['id']==f'physics-kinematics-pdf-ex1-q{n:03}'
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1] and r['publisher_code']==CODES[n-187]
  assert q['sourcePage']==r['pdf_page']==20 and q['c']==r['chapter']==ch and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert len(q['o'])==len(set(q['o']))==4 and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(c.encode()) for c in q['o']]==r['ordered_choice_sha256']
  imgs=[]
  opts=[[],[],[],[]]
  assert q['img']==r['stem_figures']==imgs and q['optionImages']==r['ordered_option_figures']==opts
 assert audit['production_verified'] is mf['production_verified'] is False
 print('PASS Kinematics I p.20: nine reviewed cards, two chapters, no holds or figures; production unverified')
if __name__=='__main__':main()
