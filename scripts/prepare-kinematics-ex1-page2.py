#!/usr/bin/env python3
"""Stage printed Kinematics I Q1–11 in their two Practice chapters; no publication."""
from pathlib import Path
import hashlib,json
import pymupdf
R=Path(__file__).resolve().parents[1];OUT=R/'.cache/new-physics-review/kinematics-ex1-page2-preview'
PDF='EXERCISE - KINEMATICS (1).pdf';NUMBERS=list(range(1,12));KEYS=[1,3,3,2,1,1,1,4,1,1,2]
CODES=[f'KN{n:04}' for n in range(1,9)]+['KN0212','KN0009','KN0010']
PLANE={1,2,3,7,8,9,11};STRAIGHT={4,5,6,10}
CHAPTERS={'Motion in a Plane':PLANE,'Motion in a Straight Line':STRAIGHT}
FILES={'Motion in a Plane':'physics-motion-in-a-plane-allen-pdf-kinematics-ex1z00.json',
       'Motion in a Straight Line':'physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z00.json'}
FIGURES={3:('physics-kinematics-ex1-q003-path.png',[122,437,207,512]),
         9:('physics-kinematics-ex1-q009-projectile.png',[335,437,504,507])}
CARDS={
1:(r'A man walks 30 m towards north, then 20 m towards east and in the last $30\sqrt{2}$ m towards south - west. The displacement from origin is :',[
 '10 m towards west','10 m towards east',r'$60\sqrt{2}$ m towards north west',r'$60\sqrt{2}$ m towards east north']),
2:('A body moves along the curved path of a quarter circle. Calculate the ratio of distance to displacement:',[
 '11 : 7','7 : 11',r'$11:\sqrt{2}\times7$',r'$7:11\sqrt{2}$']),
3:('Three particles P, Q and R are situated at point A on the circular path of radius 10 m. All three particles move along different paths and reach point B as shown in figure. Then the ratio of distance traversed by particles P and Q is :',[
 r'$\frac{3}{4}$',r'$\frac{1}{3}$',r'$\frac{3\pi}{4}$',r'$\frac{\pi}{3}$']),
4:('If displacement of a particle is zero, the distance covered :',['must be zero','may or may not be zero','cannot be zero','depends upon the particle']),
5:('If the distance covered is zero, the displacement :',['must be zero','may or may not be zero','cannot be zero','depends upon the particle']),
6:('The location of a particle is changed. What can we say about the displacement and distance covered by the particle :',[
 'Both cannot be zero','One of the two may be zero','Both must be zero','If one is positive, the other is negative and vice-versa']),
7:('An athlete completes one round of a circular track of radius R in 20 seconds. What will be his displacement at the end of 2 minutes 20 seconds?',[
 'Zero','2R',r'$2\pi R$',r'$7\pi R$']),
8:("A man walks for some time 't' with velocity (v) due east. Then he walks for same time 't' with velocity (v) due north. The average velocity of the man is :",[
 '2v',r'$\sqrt{2}v$','v',r'$\frac{v}{\sqrt{2}}$']),
9:('A particle of mass m is projected with velocity v making an angle of 45° with the horizontal. When the particle lands on the ground level, the magnitude of the change in its velocity will be:-',[
 r'$v\sqrt{2}$','zero','2v',r'$v/\sqrt{2}$']),
10:('A drunkard is walking along a straight road. He takes 5 steps forward and 3 steps backward, followed by 5 steps forward and 3 steps backward and so on. Each step is one meter long and takes one second. There is a pit on the road 11 meters away from the starting point. The drunkard will fall into the pit after :',[
 '29 s','21 s','37s','31 s']),
11:('A car runs at constant speed on a circular track of radius 10 m taking 6.28s on each lap (i.e. round). The average speed and average velocity for each complete lap is :',[
 'Velocity 10 m/s, speed 10 m/s','Velocity zero, speed 10 m/s','Velocity zero, speed zero','Velocity 10 m/s speed zero']),
}
PROOFS={
'1':'North 30/east 20 plus southwest 30sqrt(2) cancels north and leaves 10 m west.',
'2':'Quarter arc/chord=(πR/2)/(sqrt(2)R)=π/(2sqrt(2))≈11/(7sqrt(2)).',
'3':'P follows three-quarter circumference, 3πR/2; Q follows two radii, 2R; ratio 3π/4.',
'4':'A closed trip has zero displacement and may have positive distance; remaining at rest has both zero.',
'5':'Zero distance implies no change of position and hence zero displacement.',
'6':'Changed final position implies nonzero net displacement and nonzero traversed distance.',
'7':'140 s is seven complete 20 s laps; net displacement is zero.',
'8':'Two perpendicular equal-time velocities have mean vector (v/2,v/2), magnitude v/sqrt(2).',
'9':'Initial and final vertical velocity components differ by sqrt(2)v at equal landing height.',
'10':'Three eight-step cycles leave position 6 m at t=24 s; five steps forward reach 11 m at t=29 s.',
'11':'One lap covers 2π(10) m in 6.28 s, giving about 10 m/s speed and zero mean velocity.',
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(s for s in json.loads((R/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 assert sec['candidate_key_cells']==207 and sec['printed_key_pdf_page']==22
 assert [sec['text_layer_key_candidate'][n-1] for n in NUMBERS]==KEYS
 assert set(CARDS)==set(NUMBERS)==PLANE|STRAIGHT and not PLANE&STRAIGHT
 idx=json.loads((R/'data/practice-bank-index.json').read_text())
 assert idx['chapterCounts']['Physics|Motion in a Plane']==89 and idx['chapterCounts']['Physics|Motion in a Straight Line']==0
 assert all(f not in idx['files'] and not (R/'data'/f).exists() for f in FILES.values())
 doc=pymupdf.open(R/'source-pdfs'/PDF);assert len(doc)==30
 page=doc[1].get_text();keypage=doc[21].get_text()
 assert all(f'{n}.' in page and code in page for n,code in zip(NUMBERS,CODES))
 assert 'EXERCISE-I (Conceptual Questions)' in keypage
 imgs=OUT/'images/pdf-figures';imgs.mkdir(parents=True,exist_ok=True);figures=[]
 for n,(name,clip) in FIGURES.items():
  dest=imgs/name;doc[1].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(*clip),alpha=False).save(dest)
  raw=dest.read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and len(raw)>5000
  figures.append({'ref':'pdf-figures/'+name,'pdf_page':2,'printed_number':n,'slot':'stem','clip_points':clip,
   'sha256':sha(raw),'visually_compared_with_print':True,'excludes_neighbouring_questions':True})
 questions=[];reviews=[]
 for n,key,code in zip(NUMBERS,KEYS,CODES):
  stem,choices=CARDS[n];assert stem and len(choices)==4 and all(choices)
  chapter=next(ch for ch,nums in CHAPTERS.items() if n in nums)
  fig=['pdf-figures/'+FIGURES[n][0]] if n in FIGURES else []
  ident=f'physics-kinematics-pdf-ex1-q{n:03}'
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
   'c':chapter,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':2,
   'lockOrder':True,'img':fig,'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.2 · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':2,'publisher_code':code,'printed_key':key,'chapter':chapter,
   'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in choices],
   'stem_figures':fig,'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True})
 data=OUT/'data';data.mkdir(parents=True,exist_ok=True)
 for chapter,nums in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,'subject':'Physics','sourcePdf':PDF,
   'questions':[q for q in questions if q['no'] in nums]}
  (data/FILES[chapter]).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+list(FILES.values()));idx['chapterCounts']['Physics|Motion in a Plane']=96
 idx['chapterCounts']['Physics|Motion in a Straight Line']=4
 (data/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 audit={'status':'UNPUBLISHED KINEMATICS I Q1–11 PREVIEW','source_pdf':PDF,'source_sha256':src['sha256'],
  'pdf_pages_question':[2],'pdf_page_printed_key':22,'printed_key_transcription':KEYS,
  'printed_codes_in_question_order':CODES,'chapter_assignments':{ch:sorted(nums) for ch,nums in CHAPTERS.items()},
  'held_source_questions':{'ex1':list(range(12,208)),'ex2':list(range(1,36)),'ex3':list(range(1,26))},
  'bank_files':FILES,'questions':reviews,'figures':figures,'scientific_answer_checks':PROOFS,
  'all_scientific_answers_independently_verified':True,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Kinematics I Q1–11: 7 planar + 4 straight-line cards, 2 source figures')
if __name__=='__main__':main()
