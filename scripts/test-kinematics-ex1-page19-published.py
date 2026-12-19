#!/usr/bin/env python3
"""Pinned Kinematics I PDF p.19 pursuit diagrams, relative motion and Q180 source ambiguity."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';STRAIGHT='Motion in a Straight Line';PLANE='Motion in a Plane'
BANKS={STRAIGHT:'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z13.json',PLANE:'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z10.json'}
REVIEW='pdf-kinematics-ex1-page19-source-review.json';MANIFEST='pdf-kinematics-ex1-page19-chapter-manifest.json'
KEY=[1,3,4,3,4,2,1,4,1,2];CODES=[f'KN{n:04}' for n in range(171,181)]
DIGEST='f7d593248e44c576caf1885b4b715b1b45218c5c5ee44753105975badcb75b24'
FIGURES={'q177-square-pursuit': '104c33681b5d8fe125f8b3ed5b3e1a18331e5d24a20eab7334ed7613174ff1ce', 'q178-hexagon-pursuit': 'cdfee370313e9671e1af4f65ab3b2671b3ce410abe6e1e1521c352634f17d0bb'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][176:186]==KEY and sec['printed_key_pdf_page']==22
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])>=537 and idx['chapterCounts']['Physics|'+STRAIGHT]>=134 and idx['chapterCounts']['Physics|'+PLANE]>=183
 audit=json.loads((D/REVIEW).read_text());mf=json.loads((D/MANIFEST).read_text());assert audit['source_sha256']==mf['source_sha256']==src['sha256']
 assert audit['source_question_pdf_pages']==[19] and audit['printed_key_pdf_page']==22 and sorted(map(int,audit['held_source_questions']))==[180]
 assert mf['bank_files']==list(BANKS.values()) and mf['chapter_bank_files']==BANKS and mf['new_questions']==9 and mf['new_ordered_choices']==36 and mf['held_questions']==[180]
 qs=[]
 for ch,f in BANKS.items():
  assert idx['files'].count(f)==1;b=json.loads((D/f).read_text());assert b['chapter']==ch and b['exercise']=='ex1' and b['sourcePdf']==PDF and b['sourceId']=='allen-pdf-kinematics'
  qs.extend(b['questions'])
 qs.sort(key=lambda q:q['no']);rows=audit['questions'];assert [q['no'] for q in qs]==list(sorted(set(range(177,187))-{180})) and len(rows)==9
 assert audit['transcription_digest']==DIGEST==sha(json.dumps(qs,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
 assert mf['figure_files']=={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in FIGURES} and audit['figure_sha256']==FIGURES
 for name,path in mf['figure_files'].items():assert sha((R/'images'/path).read_bytes())==FIGURES[name]
 for q,r in zip(qs,rows):
  n=q['no'];a=KEY[n-177];ch=STRAIGHT if n>=179 else PLANE
  assert q['id']==q['qKey']==r['id']==f'physics-kinematics-pdf-ex1-q{n:03}'
  assert q['a']==r['printed_key']==a and q['acceptedCorrect']==[a-1] and r['publisher_code']==CODES[n-177]
  assert q['sourcePage']==r['pdf_page']==19 and q['c']==r['chapter']==ch and q['lockOrder'] is True and q['pdfReviewComplete'] is False
  assert len(q['o'])==len(set(q['o']))==4 and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(c.encode()) for c in q['o']]==r['ordered_choice_sha256']
  imgs=[mf['figure_files']['q177-square-pursuit' if n==177 else 'q178-hexagon-pursuit']] if n in (177,178) else []
  opts=[[],[],[],[]]
  assert q['img']==r['stem_figures']==imgs and q['optionImages']==r['ordered_option_figures']==opts
 held=audit['held_source_questions']['180'];assert held['publisher_code']=='KN0174' and held['printed_key']==3 and held['chapter']==STRAIGHT and 'direction' in held['reason']
 assert audit['production_verified'] is mf['production_verified'] is False
 print('PASS Kinematics I p.19: nine reviewed cards, Q180 held, two chapters and figures; production unverified')
if __name__=='__main__':main()
