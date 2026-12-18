#!/usr/bin/env python3
"""Stage (do not publish) printed Kinematics I Q12–20; hold Q21."""
from pathlib import Path
import hashlib,json
import pymupdf
R=Path(__file__).resolve().parents[1];OUT=R/'.cache/new-physics-review/kinematics-ex1-page3-preview'
PDF='EXERCISE - KINEMATICS (1).pdf';NUMBERS=list(range(12,21));KEYS=[1,2,2,3,2,2,2,4,3]
CODES=[f'KN{n:04}' for n in range(11,14)]+['KN0222','KN0014','KN0015','KN0206','KN0016','KN0017']
PLANE={20};STRAIGHT=set(NUMBERS)-PLANE
FILES={'Motion in a Plane':'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z01.json',
       'Motion in a Straight Line':'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z01.json'}
CARDS={
12:('A particle moving in a straight line covers half the distance with speed of 12 m/s. The other half of the distance is covered in two equal time intervals with speed of 4.5 m/s and 7.5 m/s respectively. The average speed of the particle during this motion is :',
 ['8.0 m/s','12.0 m/s','10.0 m/s','9.8 m/s']),
13:('The magnitude of average velocity is equal to the average speed when a particle moves :',
 ['on a curved path','in the same direction','with constant acceleration','with constant retardation']),
14:(r'A body covers one-third of the distance with a velocity $v_1$ the second one-third of the distance with a velocity $v_2$, and the last one-third of the distance with a velocity $v_3$. The average velocity is :',
 [r'$\dfrac{v_1+v_2+v_3}{3}$',r'$\dfrac{3v_1v_2v_3}{v_1v_2+v_2v_3+v_3v_1}$',r'$\dfrac{v_1v_2+v_2v_3+v_3v_1}{3}$',r'$\dfrac{v_1v_2v_3}{3}$']),
15:(r'A particle covers half of its total distance with speed $v_1$ and the rest half distance with speed $v_2$. Its average speed during the complete journey is:-',
 [r'$\dfrac{v_1+v_2}{2}$',r'$\dfrac{v_1v_2}{v_1+v_2}$',r'$\dfrac{2v_1v_2}{v_1+v_2}$',r'$\dfrac{v_1^2v_2^2}{v_1^2+v_2^2}$']),
16:('A car travels a distance d on a straight road in two hours and then returns to the starting point in next three hours. Its average speed is :',
 [r'$\dfrac{d}{5}$',r'$\dfrac{2d}{5}$',r'$\dfrac{d}{2}+\dfrac{d}{3}$','none of these']),
17:('A train covers the first half of the distance between two stations with a speed of 40 km/h and the other half with 60 km/h. Then its average speed is :',
 ['50 km/h','48 km/h','52 km/h','100 km/h']),
18:(r'A car moves from X to Y with a uniform speed $v_u$ and returns to X with a uniform speed $v_d$. The average speed for this round trip is :-',
 [r'$\dfrac{v_u+v_d}{2}$',r'$\dfrac{2v_dv_u}{v_d+v_u}$',r'$\sqrt{v_uv_d}$',r'$\dfrac{v_dv_u}{v_d+v_u}$']),
19:('A car moving on a straight road covers one third of a certain distance with 20 km/h and the rest with 60km/h. The average speed is :',
 ['40 km/h','80 km/h',r'$46\dfrac{2}{3}$ km/h','36 km/h']),
20:('A particle moves in the east direction with 15 m/sec for 2 sec then northwards with 5 m/s for 8 sec. Average speed of the particle is :–',
 ['1 m/s','5 m/s','7 m/s','10 m/s']),
}
PROOFS={
 '12':'Second half equal time at 4.5/7.5 m/s gives 6 m/s; equal-distance mean of 12 and 6 is 8.',
 '13':'Magnitude of net displacement equals path length for travel in the same direction.',
 '14':'Three equal distances have harmonic mean 3v1v2v3/(v1v2+v2v3+v3v1), assuming the stated velocities are collinear.',
 '15':'Equal distances at v1/v2 yield 2v1v2/(v1+v2).',
 '16':'Total path length 2d in 5 hours gives 2d/5.',
 '17':'Equal-distance harmonic mean of 40 and 60 km/h is 48 km/h.',
 '18':'Out-and-back with equal distances has mean speed 2vu vd/(vu+vd).',
 '19':'Times (d/3)/20 + (2d/3)/60 = d/36, so mean 36 km/h.',
 '20':'Total path length 15·2 + 5·8 = 70 m in 10 s, so speed 7 m/s.',
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(s for s in json.loads((R/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 assert [sec['text_layer_key_candidate'][n-1] for n in NUMBERS]==KEYS
 idx=json.loads((R/'data/practice-bank-index.json').read_text())
 assert len(idx['files'])==226 and [idx['chapterCounts']['Physics|'+ch] for ch in FILES]==[96,4]
 assert all(name not in idx['files'] and not (R/'data'/name).exists() for name in FILES.values())
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[2].get_text()
 assert len(doc)==30 and all(f'{n}.' in page and code in page for n,code in zip(NUMBERS,CODES))
 assert all(sum(code in p.get_text() for p in doc)==1 for code in CODES)
 assert set(CARDS)==set(NUMBERS)==PLANE|STRAIGHT and not PLANE&STRAIGHT
 questions=[];reviews=[]
 for n,key,code in zip(NUMBERS,KEYS,CODES):
  stem,choices=CARDS[n];assert stem and len(choices)==len(set(choices))==4 and all(choices)
  ch='Motion in a Plane' if n in PLANE else 'Motion in a Straight Line'
  ident=f'physics-kinematics-pdf-ex1-q{n:03}'
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
   'c':ch,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':3,
   'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.3 · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':3,'publisher_code':code,'printed_key':key,'chapter':ch,
   'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in choices],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True})
 data=OUT/'data';data.mkdir(parents=True,exist_ok=True)
 for ch,nums in [('Motion in a Plane',PLANE),('Motion in a Straight Line',STRAIGHT)]:
  bank={'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':ch,'subject':'Physics','sourcePdf':PDF,
   'questions':[q for q in questions if q['no'] in nums]}
  (data/FILES[ch]).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+list(FILES.values()))
 idx['chapterCounts']['Physics|Motion in a Plane']=97
 idx['chapterCounts']['Physics|Motion in a Straight Line']=12
 (data/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 audit={'status':'UNPUBLISHED KINEMATICS I Q12–20 PREVIEW','source_pdf':PDF,'source_sha256':src['sha256'],
  'pdf_pages_question':[3],'pdf_page_printed_key':22,'printed_key_transcription':KEYS,
  'printed_codes_in_question_order':CODES,'chapter_assignments':{'Motion in a Plane':[20],
    'Motion in a Straight Line':sorted(STRAIGHT)},
  'held_source_questions':{'ex1':list(range(21,208)),'ex2':list(range(1,36)),'ex3':list(range(1,26))},
  'bank_files':FILES,'questions':reviews,'figures':[],'scientific_answer_checks':PROOFS,
  'all_scientific_answers_independently_verified':True,
  'scientific_hold_pending':[21],
  'hold_reason':'Q21 says always, but displacement/distance is 0/0 and undefined at zero distance; resolve before release.',
  'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Kinematics I Q12–20: 1 planar + 8 straight-line cards; Q21 held; 36 ordered choices; no diagrams')
if __name__=='__main__':main()
