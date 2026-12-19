#!/usr/bin/env python3
"""Stage only: Kinematics I PDF p.8 Q71–81, assigned by physical topic."""
from pathlib import Path
import hashlib,json
import pymupdf
R=Path(__file__).resolve().parents[1];OUT=R/'.cache/new-physics-review/kinematics-ex1-page8-preview'
PDF='EXERCISE - KINEMATICS (1).pdf';NUMBERS=list(range(71,82));KEYS=[2,1,3,2,3,3,2,2,1,2,1]
CODES=[f'KN{n:04}' for n in range(67,78)]
PLANE={71,76};STRAIGHT=set(NUMBERS)-PLANE
FILES={'Motion in a Plane':'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z03.json',
       'Motion in a Straight Line':'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z06.json'}
CARDS={
71:('Which of the following four statements is false?',
 ['A body can have zero velocity and still be accelerated',
  'A body can have a constant velocity and still have a varying speed',
  'A body can have a constant speed and still have a varying velocity',
  'The direction of the velocity of a body can change when its acceleration is constant.']),
72:('A body dropped from a tower reaches the ground in 4s. The height of the tower is about :',
 ['80 m','20 m','160 m','40 m']),
73:('A particle is dropped from a certain height. The time taken by it to fall through successive distances of 1 km each will be :',
 [r'all equal, being equal to $\sqrt{\dfrac{2}{g}}$ second.',
  r'in the ratio of the square roots of the integers $1:\sqrt{2}:\sqrt{3}$',
  r'in the ratio of the difference in the square roots of the integers, i.e., $\sqrt{1},(\sqrt{2}-\sqrt{1}),(\sqrt{3}-\sqrt{2}),(\sqrt{4}-\sqrt{3})\ldots$',
  r'in the ratio of the reciprocals of the square roots of the integers, ie., $\dfrac{1}{\sqrt{1}},\dfrac{1}{\sqrt{2}},\dfrac{1}{\sqrt{3}}\ldots$']),
74:('A ball is thrown upward with a velocity of 100 m/s. It will reach the ground after :–',
 ['10 s','20 s','5 s','40 s']),
75:(r'A particle is thrown vertically upward. Its velocity at half of the maximum height is 10m/s. The maximum height attained by it is ($g=10\,\mathrm{ms^{-2}}$) :–',
 ['8m','20m','10m','16m']),
76:(r"Three different objects of masses $m_1$, $m_2$ and $m_3$ are allowed to fall from rest and from the same point 'O' along three different frictionless paths. The speeds of the three objects on reaching the ground, will be in the ratio of :–",
 [r'$m_1:m_2:m_3$',r'$m_1:2m_2:3m_3$','1 : 1 : 1',r'$\dfrac{1}{m_1}:\dfrac{1}{m_2}:\dfrac{1}{m_3}$']),
77:(r"If a ball is thrown vertically upwards with speed u, the distance covered during the last ‘t’ seconds of its ascent is :–",
 [r'$ut$',r'$\dfrac{1}{2}gt^2$',r'$ut-\dfrac{1}{2}gt^2$',r'$(u+gt)t$']),
78:('A stone falls freely such that the distance covered by it in the last second of its motion is equal to the distance covered by it in the first 5 seconds. It remained in air for :–',
 ['12 s','13 s','25 s','26 s']),
79:(r"When a ball is thrown vertically up with velocity $v_0$, it reaches a maximum height 'h'. If one wishes to triple the maximum height then the ball should be thrown with velocity –",
 [r'$\sqrt{3}\,v_0$',r'$3v_0$',r'$9v_0$',r'$3/2v_0$']),
80:('An object is dropped vertically down on earth. The change in its speed after falling through a distance d from its highest point is',
 ['mgd',r'$\sqrt{2gd}$',r'$2\sqrt{g/d}$',r'$2\sqrt{mg/d}$']),
81:('The ratio of the distances traversed, in successive intervals of time by a body falling from rest, are',
 ['1 : 3 : 5 : 7 : 9 : ................','2 : 4 : 6 : 8 : 10 : ................','1 : 4 : 7 : 10 : 13 : ................','None of these']),
}
PROOFS={
 '71':'Constant vector velocity has fixed magnitude, so varying speed is impossible. Options 3–4 exemplify planar/circular or projectile motion.',
 '72':'Free fall from rest for 4 seconds: h≈g·16/2≈80 m.',
 '73':'Time to reach displacement nk is proportional to √n; consecutive equal-distance durations ∝√n−√(n−1).',
 '74':'For the ordinary same-height return with g≈10, T=2u/g=20 s.',
 '75':'At h/2 remaining rise h/2, v²=2g·h/2=gh ⇒ h=10 m.',
 '76':'For the same start and end heights, frictionless path-independent energy gives v=√(2gh) independent of mass/path: 1:1:1.',
 '77':'In the final t seconds before apex, speed at interval start is gt and decreases to 0; distance gt²/2.',
 '78':'First 5 s distance=25g/2; last second distance=g(T−1/2); T=13 s.',
 '79':'Maximum height v₀²/(2g); tripling height requires √3 v₀, not 3v₀.',
 '80':'Dropped from rest, v²=2gd so speed change is √(2gd). Preserve all four source radical expressions.',
 '81':'Successive equal-duration intervals from rest cover distances proportional to odd numbers 1:3:5:7:9.',
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(s for s in json.loads((R/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 assert [sec['text_layer_key_candidate'][n-1] for n in NUMBERS]==KEYS
 idx=json.loads((R/'data/practice-bank-index.json').read_text());assert len(idx['files'])==233
 assert [idx['chapterCounts']['Physics|'+ch] for ch in FILES]==[98,57]
 assert all(name not in idx['files'] and not (R/'data'/name).exists() for name in FILES.values())
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[7].get_text()
 assert len(doc)==30 and all(f'{n}.' in page and code in page for n,code in zip(NUMBERS,CODES))
 assert all(sum(code in pg.get_text() for pg in doc)==1 for code in CODES)
 assert set(CARDS)==set(NUMBERS)==PLANE|STRAIGHT and not PLANE&STRAIGHT and len(PROOFS)==len(CARDS)
 qs=[];reviews=[]
 for n,key,code in zip(NUMBERS,KEYS,CODES):
  stem,choices=CARDS[n];assert stem and len(choices)==len(set(choices))==4 and all(choices)
  ch='Motion in a Plane' if n in PLANE else 'Motion in a Straight Line'
  ident=f'physics-kinematics-pdf-ex1-q{n:03}'
  qs.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
    'c':ch,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':8,
    'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
    'note':f'Exercise 1 · Q{n} · PDF p.8 · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':8,'publisher_code':code,'printed_key':key,'chapter':ch,
    'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(x.encode()) for x in choices],
    'stem_figures':[],'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True})
 data=OUT/'data';data.mkdir(parents=True,exist_ok=True)
 for ch,nums in [('Motion in a Plane',PLANE),('Motion in a Straight Line',STRAIGHT)]:
  bank={'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':ch,'subject':'Physics','sourcePdf':PDF,
   'questions':[q for q in qs if q['no'] in nums]}
  (data/FILES[ch]).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+list(FILES.values()))
 idx['chapterCounts']['Physics|Motion in a Plane']=100;idx['chapterCounts']['Physics|Motion in a Straight Line']=66
 (data/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 audit={'status':'UNPUBLISHED KINEMATICS I PDF P.8 Q71–81 PREVIEW','source_pdf':PDF,
  'source_sha256':src['sha256'],'pdf_pages_question':[8],'pdf_page_printed_key':22,
  'printed_key_transcription':KEYS,'printed_codes_in_question_order':CODES,
  'chapter_assignments':{'Motion in a Plane':sorted(PLANE),'Motion in a Straight Line':sorted(STRAIGHT)},
  'held_source_questions':{'ex1':[21,38,40,41]+list(range(82,208)),'ex2':list(range(1,36)),'ex3':list(range(1,26))},
  'bank_files':FILES,'questions':reviews,'figures':[],'scientific_answer_checks':PROOFS,
  'all_scientific_answers_independently_verified':True,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Kinematics I p.8: 2 planar + 9 straight-line cards; Q21/Q38/Q40/Q41 held')
if __name__=='__main__':main()
