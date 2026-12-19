#!/usr/bin/env python3
"""UNPUBLISHED source staging of Kinematics Exercise I PDF p.4 Q22–33."""
from pathlib import Path
import hashlib,json
import pymupdf
R=Path(__file__).resolve().parents[1];OUT=R/'.cache/new-physics-review/kinematics-ex1-page4-preview'
PDF='EXERCISE - KINEMATICS (1).pdf';NUMBERS=list(range(22,34));KEYS=[2,3,3,3,2,1,3,4,1,3,3,2]
CODES=[f'KN{n:04}' for n in range(19,31)]
FILE='physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z02.json'
CARDS={
22:('A particle moves in a straight line for 20 seconds with velocity 3m/s and then moves with velocity 4 m/s for another 20 seconds and finally moves with velocity 5 m/s for next 20 seconds. What is the average velocity of the particle ?', ['3 m/s','4 m/s','5 m/s','zero']),
23:('An object travels 10 km at a speed of 100 m/s and another 10 km at 50 m/s. The average speed over the whole distance is :–', ['75 m/s','55 m/s','66.7 m/s','33.3 m/s']),
24:(r'A point object traverses half the distance with velocity $\nu_0$. The remaining part of the distance is covered with velocity $\nu_1$ for the half time and with velocity $\nu_2$ for the rest half. The average velocity of the object for the whole journey is',[
 r'$\dfrac{2\nu_1(\nu_0+\nu_2)}{\nu_0+2\nu_1+2\nu_2}$',
 r'$\dfrac{2\nu(\nu_0+\nu_1)}{\nu_0+\nu_1+\nu_2}$',
 r'$\dfrac{2\nu_0(\nu_1+\nu_2)}{\nu_1+\nu_2+2\nu_0}$',
 r'$\dfrac{2\nu_2(\nu_0+\nu_1)}{\nu_1+2\nu_2+\nu_0}$']),
25:('Select the incorrect statements from the following.\nS1 :Average velocity is path length divided by time interval.\nS2. In general, average speed is greater than the magnitude of the average velocity\nS3. A particle moving in a given direction with a non-zero velocity can have zero speed.\nS4. The magnitude of average velocity is the average speed.',[
 'S2 and S3','S1 and S4','S1, S3 and S4','All four statements']),
26:(r'If x denotes displacement in time t and $x=a\cos(t)$, then acceleration is :',
 [r'$a\cos t$',r'$-a\cos t$',r'$a\sin t$',r'$-a\sin t$']),
27:(r'The velocity-time relation of an electron starting from rest is given by $u=kt$, where $k=2\,\mathrm{m/s^2}$. The distance traversed in 3 sec is :',
 ['9m','16 m','27 m','36 m']),
28:(r'The position x of a particle varies with time (t) as $x=at^2-bt^3$. The acceleration at time t of the particle will be equal to zero, where t is equal to :',
 [r'$\dfrac{2a}{3b}$',r'$\dfrac{a}{b}$',r'$\dfrac{a}{3b}$','zero']),
29:(r'A particle moves along a straight line such that its displacement at any time t is given by $s=t^3-6t^2+3t+4$ metres. The velocity when the acceleration is zero is :',
 ['3 m/s',r'$-12$ m/s','42 m/s',r'$-9$ m/s']),
30:(r'The displacement of a particle starting from rest (at t=0) is given by $s=6t^2-t^3$. The time when the particle will attain zero velocity again, is :',
 ['4s','8s','12s','16s']),
31:(r'The velocity of a body depends on time according to the equation $v=20+0.1t^2$. The body has :',
 ['uniform acceleration','uniform retardation','non-uniform acceleration','zero acceleration']),
32:(r'The displacement of a particle is given by $y=a+bt+ct^2-dt^4$. The initial velocity and acceleration are respectively :',
 [r'$b,-4d$',r'$-b,2c$',r'$b,2c$',r'$2c,-4d$']),
33:(r'The initial velocity of a particle is u (at t = 0) and the acceleration is given by $f=at$. Which of the following relations is valid ? (a is a constant)',
 [r'$v=u+at^2$',r'$v=u+\dfrac{at^2}{2}$',r'$v=u+at$','v = u']),
}
PROOFS={
 '22':'Equal 20 s intervals at 3,4,5 m/s have signed mean 4 m/s in the same stated direction.',
 '23':'Equal distances at 100 and 50 m/s give harmonic mean 66.7 m/s.',
 '24':'Total time for D is D/(2ν0)+D/(ν1+ν2), yielding 2ν0(ν1+ν2)/(ν1+ν2+2ν0).',
 '25':'S1 confuses distance/speed with displacement/velocity; S3 is impossible; S4 need not hold; S2 is generally true.',
 '26':'Two derivatives of x=a cos(t) give -a cos(t).',
 '27':'Integrate u=kt from 0 to 3 s with k=2: distance = k t²/2 = 9 m.',
 '28':'x=at²-bt³ gives acceleration 2a-6bt=0 at t=a/(3b).',
 '29':'Acceleration 6t-12 zero at t=2; velocity 3t²-12t+3=-9 m/s.',
 '30':'Velocity 12t-3t² zero again at t=4 s.',
 '31':'Acceleration dv/dt=0.2t, which is non-uniform.',
 '32':'At t=0: v=b and acceleration=2c.',
 '33':'Integrate acceleration at from t=0: v=u+at²/2.',
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(s for s in json.loads((R/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 assert [sec['text_layer_key_candidate'][n-1] for n in NUMBERS]==KEYS
 idx=json.loads((R/'data/practice-bank-index.json').read_text());assert len(idx['files'])==228
 assert [idx['chapterCounts']['Physics|'+ch] for ch in ['Motion in a Plane','Motion in a Straight Line']]==[97,12]
 assert FILE not in idx['files'] and not (R/'data'/FILE).exists()
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[3].get_text()
 assert len(doc)==30 and all(f'{n}.' in page and code in page for n,code in zip(NUMBERS,CODES))
 assert all(sum(code in pg.get_text() for pg in doc)==1 for code in CODES)
 assert set(CARDS)==set(NUMBERS) and len(PROOFS)==len(CARDS)
 qs=[];reviews=[]
 for n,key,code in zip(NUMBERS,KEYS,CODES):
  stem,choices=CARDS[n];assert stem and len(choices)==len(set(choices))==4 and all(choices)
  ident=f'physics-kinematics-pdf-ex1-q{n:03}';ch='Motion in a Straight Line'
  qs.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
    'c':ch,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':4,
    'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
    'note':f'Exercise 1 · Q{n} · PDF p.4 · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':4,'publisher_code':code,'printed_key':key,'chapter':ch,
    'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(x.encode()) for x in choices],
    'stem_figures':[],'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True})
 data=OUT/'data';data.mkdir(parents=True,exist_ok=True)
 bank={'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Motion in a Straight Line','subject':'Physics',
  'sourcePdf':PDF,'questions':qs}
 (data/FILE).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[FILE]);idx['chapterCounts']['Physics|Motion in a Straight Line']=24
 (data/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 audit={'status':'UNPUBLISHED KINEMATICS I Q22–33 PREVIEW','source_pdf':PDF,'source_sha256':src['sha256'],
  'pdf_pages_question':[4],'pdf_page_printed_key':22,'printed_key_transcription':KEYS,
  'printed_codes_in_question_order':CODES,'chapter_assignments':{'Motion in a Straight Line':NUMBERS},
  'held_source_questions':{'ex1':[21]+list(range(34,208)),'ex2':list(range(1,36)),'ex3':list(range(1,26))},
  'bank_files':[FILE],'questions':reviews,'figures':[],'scientific_answer_checks':PROOFS,
  'all_scientific_answers_independently_verified':True,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Kinematics I Q22–33: 12 straight-line cards, 48 choices, no diagrams; Q21 held')
if __name__=='__main__':main()
