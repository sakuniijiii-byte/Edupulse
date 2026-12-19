#!/usr/bin/env python3
"""Pinned Kinematics I PDF p.18 rendered diagrams, chapter split and printed-grid guard."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';STRAIGHT='Motion in a Straight Line';PLANE='Motion in a Plane'
BANKS={STRAIGHT:'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z12.json',PLANE:'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z09.json'}
REVIEW='pdf-kinematics-ex1-page18-source-review.json';MANIFEST='pdf-kinematics-ex1-page18-chapter-manifest.json'
KEY=[4,1,3,2,2,4,4,3,3];CODES=[f'KN{n:04}' for n in range(162,171)]
DIGEST='bff88293ada09f489397dc81bb598efceaa59ddb7819eed6bf71c8800a03e6ae'
FIGURES={'q171-velocity-sketch': '457405b923410a112e3dc3cc7e55506c89812fea216248096b5415c1d30028d9', 'q173-building-gaps': '5b0dd903b1e61c33124f762de13de85c746e0e188a37f4ef54b8348e16409556'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][167:176]==KEY and sec['printed_key_pdf_page']==22
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])>=535 and idx['chapterCounts']['Physics|'+STRAIGHT]>=127 and idx['chapterCounts']['Physics|'+PLANE]>=181
 audit=json.loads((D/REVIEW).read_text());mf=json.loads((D/MANIFEST).read_text());assert audit['source_sha256']==mf['source_sha256']==src['sha256']
 assert audit['source_question_pdf_pages']==[18] and audit['printed_key_pdf_page']==22 and audit['held_source_questions']=={}
 assert mf['bank_files']==list(BANKS.values()) and mf['chapter_bank_files']==BANKS and mf['new_questions']==9 and mf['new_ordered_choices']==36 and mf['held_questions']==[]
 qs=[]
 for ch,f in BANKS.items():
  assert idx['files'].count(f)==1;b=json.loads((D/f).read_text());assert b['chapter']==ch and b['exercise']=='ex1' and b['sourcePdf']==PDF and b['sourceId']=='allen-pdf-kinematics'
  qs.extend(b['questions'])
 qs.sort(key=lambda q:q['no']);rows=audit['questions'];assert [q['no'] for q in qs]==list(range(168,177)) and len(rows)==9
 assert audit['transcription_digest']==DIGEST==sha(json.dumps(qs,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 assert mf['figure_files']=={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in FIGURES} and audit['figure_sha256']==FIGURES
 for name,path in mf['figure_files'].items():assert sha((R/'images'/path).read_bytes())==FIGURES[name]
 for q,r in zip(qs,rows):
  n=q['no'];a=KEY[n-168];ch=STRAIGHT if n>=174 else PLANE
  assert q['id']==q['qKey']==r['id']==f'physics-kinematics-pdf-ex1-q{n:03}'
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1] and r['publisher_code']==CODES[n-168]
  assert q['sourcePage']==r['pdf_page']==18 and q['c']==r['chapter']==ch and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert len(q['o'])==len(set(q['o']))==4 and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(c.encode()) for c in q['o']]==r['ordered_choice_sha256']
  imgs=[mf['figure_files']['q171-velocity-sketch' if n in (171,172) else 'q173-building-gaps']] if n in (171,172,173) else []
  opts=[[],[],[],[]]
  assert q['img']==r['stem_figures']==imgs and q['optionImages']==r['ordered_option_figures']==opts
 assert audit['production_verified'] is mf['production_verified'] is False
 print('PASS Kinematics I p.18: nine source-reviewed cards, two chapters, two figures; production unverified')
if __name__=='__main__':main()
