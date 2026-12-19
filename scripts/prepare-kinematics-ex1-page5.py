#!/usr/bin/env python3
"""Stage, never publish: Kinematics I PDF p.5 Q34–37/Q39/Q42–45; Q38/Q40/Q41 held."""
from pathlib import Path
import hashlib,json
import pymupdf
R=Path(__file__).resolve().parents[1];OUT=R/'.cache/new-physics-review/kinematics-ex1-page5-preview'
PDF='EXERCISE - KINEMATICS (1).pdf';NUMBERS=[34,35,36,37,39,42,43,44,45];KEYS=[1,4,3,2,2,3,3,2,3]
CODES=['KN0031','KN0032','KN0033','KN0034','KN0036','KN0039','KN0040','KN0041','KN0217']
FILE='physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z03.json'
PLANE={45};STRAIGHT=set(NUMBERS)-PLANE
FILES={'Motion in a Plane':'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z02.json',
       'Motion in a Straight Line':FILE}
CARDS={
34:(r"A particle located at x = 0 at time t = 0, starts moving along the positive x–direction with a velocity 'v' which varies as $v=\alpha\sqrt{x}$, then velocity of particle varies with time as : ($\alpha$ is a constant)",
 [r'$v\propto t$',r'$v\propto t^2$',r'$v\propto\sqrt{t}$','v = constant']),
35:(r'The relation $t=\sqrt{x}+3$ describes the position of a particle where x is in meters and t is in seconds. The position, when velocity is zero, is :–',
 ['2 m','4 m','5 m','zero']),
36:(r'The displacement of a particle is represented by the following equation : $s=3t^3+7t^2+5t+8$ where s is in metres and t in seconds. The acceleration of the particle at t = 1s is :–',
 [r'$14\,\mathrm{m/s^2}$',r'$18\,\mathrm{m/s^2}$',r'$32\,\mathrm{m/s^2}$','zero']),
37:(r'If for a particle position $x\propto t^2$ then :–',
 ['velocity is constant','acceleration is constant','acceleration is variable','None of these']),
39:(r'The motion of a particle is described by the equation $x=a+bt^2$ where a = 15 cm and b = 3 cm/sec². Its instantaneous velocity at time 3 sec will be :–',
 ['36 cm/sec','18 cm/sec','16 cm/sec','32 cm/sec']),
42:(r'Which of the following relations representing displacement x of a particle describes motion with constant acceleration ?',
 [r'$x=6-7t^{-2}$',r'$x=3t^2+5t^3+7$',r'$x=9t^2+8$',r'$x=4t^{-2}+3t^{-1}$']),
43:(r'Equation of a particle moving along the x axis is $x=u(t-2)+a(t-2)^2$',
 ['the initial velocity of the particle is u','the acceleration of the particle is a','the acceleration of the particle is 2a','at t = 2 particle is not at origin']),
44:(r'The velocity of a particle moving with constant acceleration at an instant $t_0$ is 10 m/s. After 5 seconds of that instant the velocity of the particle is 20m/s. The velocity at 3 second before $t_0$ is :',
 ['8 m/s','4 m/s','6 m/s','7 m/s']),
45:(r'A particle has initial velocity $(3\hat i+4\hat j)$ and has acceleration $(0.4\hat i+0.3\hat j)$. Its speed after 10s is :–',
 ['10 units','7 units',r'$7\sqrt{2}$ units','8.5 units']),
}
PROOFS={
 '34':'dx/dt=α√x gives x=α²t²/4 for the moving solution, so v∝t.',
 '35':'The printed radical covers x only: t=√x+3 ⇒ x=(t−3)², v=0 at t=3, x=0.',
 '36':'Second derivative of 3t³+7t²+5t+8 at t=1 is 18+14=32 m/s².',
 '37':'x∝t² yields constant acceleration.',
 '39':'Derivative of x=a+bt² at 3 s is 2·3·3=18 cm/s.',
 '42':'Only x=9t²+8 has constant second derivative (18).',
 '43':'x=u(t−2)+a(t−2)² ⇒ acceleration 2a.',
 '44':'Acceleration (20−10)/5=2 m/s², so 3 seconds before t0 velocity is 4 m/s.',
 '45':'After 10s the velocity is (7i+7j), with magnitude 7√2.',
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(s for s in json.loads((R/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 assert [sec['text_layer_key_candidate'][n-1] for n in NUMBERS]==KEYS
 idx=json.loads((R/'data/practice-bank-index.json').read_text());assert len(idx['files'])==229
 assert [idx['chapterCounts']['Physics|'+ch] for ch in FILES]==[97,24]
 assert all(name not in idx['files'] and not (R/'data'/name).exists() for name in FILES.values())
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[4].get_text()
 assert len(doc)==30 and all(f'{n}.' in page and code in page for n,code in zip(NUMBERS,CODES))
 assert all(sum(code in pg.get_text() for pg in doc)==1 for code in CODES)
 assert set(CARDS)==set(NUMBERS)==PLANE|STRAIGHT and not PLANE&STRAIGHT
 qs=[];reviews=[]
 for n,key,code in zip(NUMBERS,KEYS,CODES):
  stem,choices=CARDS[n];assert stem and len(choices)==len(set(choices))==4 and all(choices)
  ch='Motion in a Plane' if n in PLANE else 'Motion in a Straight Line'
  ident=f'physics-kinematics-pdf-ex1-q{n:03}'
  qs.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
    'c':ch,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':5,
    'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
    'note':f'Exercise 1 · Q{n} · PDF p.5 · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':5,'publisher_code':code,'printed_key':key,'chapter':ch,
    'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(x.encode()) for x in choices],
    'stem_figures':[],'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True})
 data=OUT/'data';data.mkdir(parents=True,exist_ok=True)
 for ch,nums in [('Motion in a Plane',PLANE),('Motion in a Straight Line',STRAIGHT)]:
  bank={'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':ch,'subject':'Physics','sourcePdf':PDF,
   'questions':[q for q in qs if q['no'] in nums]}
  (data/FILES[ch]).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+list(FILES.values()))
 idx['chapterCounts']['Physics|Motion in a Plane']=98;idx['chapterCounts']['Physics|Motion in a Straight Line']=32
 (data/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 audit={'status':'UNPUBLISHED KINEMATICS I PDF P.5 Q34–37/Q39/Q42–45 PREVIEW','source_pdf':PDF,
  'source_sha256':src['sha256'],'pdf_pages_question':[5],'pdf_page_printed_key':22,
  'printed_key_transcription':KEYS,'printed_codes_in_question_order':CODES,
  'chapter_assignments':{'Motion in a Plane':[45],'Motion in a Straight Line':sorted(STRAIGHT)},
  'held_source_questions':{'ex1':[21,38,40,41]+list(range(46,208)),'ex2':list(range(1,36)),'ex3':list(range(1,26))},
  'special_hold':{'38':'Printed instantaneous speed omits absolute value of signed dx/dt.',
   '40':'Integral of printed a=2(t−1) from rest gives 15 m/s, while key 3 says 5 m/s.',
   '41':'Printed arbitrary r permits r=−1 in the quadratic option; key 3 needs a restriction.'},
  'bank_files':FILES,'questions':reviews,'figures':[],'scientific_answer_checks':PROOFS,
  'all_scientific_answers_independently_verified':True,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Kinematics I p.5: 1 planar + 8 straight-line cards; Q21/Q38/Q40/Q41 held')
if __name__=='__main__':main()
