#!/usr/bin/env python3
"""Stage, never publish: Kinematics I PDF p.6 Q46–58 with ordered printed choices."""
from pathlib import Path
import hashlib,json
import pymupdf
R=Path(__file__).resolve().parents[1];OUT=R/'.cache/new-physics-review/kinematics-ex1-page6-preview'
PDF='EXERCISE - KINEMATICS (1).pdf';NUMBERS=list(range(46,59));KEYS=[1,4,2,2,4,2,1,4,4,4,2,2,2]
CODES=[f'KN{n:04}' for n in range(42,53)]+['KN0228','KN0054']
FILE='physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z04.json'
CARDS={
46:('The velocity acquired by a body moving with uniform acceleration is 30 m/s in 2 seconds and 60 m/s in 4 seconds. The initial velocity is :',
 ['zero','2 m/s','4 m/s','10 m/s']),
47:('If a body starts from rest, the time in which it covers a particular displacement with uniform acceleration is :',
 ['inversely proportional to the square root of the displacement','inversely proportional to the displacement',
  'directly proportional to the displacement','directly proportional to the square root of the displacement']),
48:('A body at rest is imparted motion to move in a straight line. It is then obstructed by an opposite force, then:',
 ['the body may necessarily change direction','the body is sure to slow down',
  'the body will necessarily continue to move in the same direction at the same speed','none of the above.']),
49:('If a car at rest accelerates uniformly to a speed of 144 km/h in 20 seconds, it covers a distance of :',
 ['20 m','400 m','1440 m','2980 m']),
50:(r'A body starts from rest and with a uniform acceleration of $10\,\mathrm{ms^{-2}}$ for 5 seconds. During the next 10 seconds it moves with uniform velocity. The total distance travelled by the body is :–',
 ['100 m','125 m','500 m','625 m']),
51:(r'Initially a body is at rest. If its acceleration is $5\,\mathrm{ms^{-2}}$ then the distance travelled in the 18th second is:–',
 ['86.6 m','87.5 m','88 m','89 m']),
52:('If a body starts from rest and travels 120m in the 8th second, then acceleration is :',
 [r'$16\,\mathrm{m/s^2}$',r'$10\,\mathrm{m/s^2}$',r'$0.227\,\mathrm{m/s^2}$',r'$0.03\,\mathrm{m/s^2}$']),
53:('If a train travelling at 72 km/h is to be brought to rest in a distance of 200 m, then its retardation should be :',
 [r'$20\,\mathrm{m/s^2}$',r'$2\,\mathrm{m/s^2}$',r'$10\,\mathrm{m/s^2}$',r'$1\,\mathrm{m/s^2}$']),
54:('A car moving with a speed of 40 km/h can be stopped by applying brakes after at least 2m. If the same car is moving with a speed of 80 km/h., what is the minimum stopping distance ?',
 ['2 m','4 m','6 m','8 m']),
55:('A car moving with a velocity of 10 m/s can be stopped by the application of a constant force F in a distance of 20m. If the velocity of the car is 30 m/s. It can be stopped by this force in :',
 [r'$\dfrac{20}{3}$ m','20 m','60 m','180 m']),
56:('If a car at rest accelerates uniformly and attains a speed of 72 km/h in 10s, then it covers a distance of',
 ['50 m','100 m','200 m','400 m']),
57:(r'A stone falls freely under gravity. It covers distances $h_1$, $h_2$ and $h_3$ in the first 5 seconds, the next 5 seconds and the next 5 seconds respectively. The relation between $h_1$, $h_2$ and $h_3$ is :–',
 [r'$h_1=h_2=h_3$',r'$h_1=\dfrac{h_2}{3}=\dfrac{h_3}{5}$',r'$h_1=2h_2=3h_3$',r'$h_2=3h_1$ and $h_3=3h_2$']),
58:("A stone thrown upwards with a speed 'u' from the top of the tower reaches the ground with a velocity '3u'. The height of the tower is :",[
 r'$\dfrac{3u^2}{g}$',r'$\dfrac{4u^2}{g}$',r'$\dfrac{6u^2}{g}$',r'$\dfrac{9u^2}{g}$']),
}
PROOFS={
 '46':'30=u+2a and 60=u+4a give a=15, u=0.',
 '47':'From rest with uniform acceleration, displacement=at²/2; t∝√displacement.',
 '48':'Opposing force decelerates the body while it initially moves in its stated direction.',
 '49':'144 km/h=40 m/s; mean speed 20 m/s for 20 s gives 400 m.',
 '50':'First 5 seconds cover 125 m and reach 50 m/s; next 10 seconds cover 500 m; total 625 m.',
 '51':'Nth-second distance for a=5 from rest is (5/2)(2n−1), giving 87.5 m at n=18.',
 '52':'Distance in eighth second from rest is a(7.5); 120/7.5=16 m/s².',
 '53':'72 km/h=20 m/s; 0=20²−2a·200 gives a=1 m/s² retardation.',
 '54':'With the same braking limit, stopping distance scales as v²; doubling speed gives 8 m.',
 '55':'With the same constant force, stopping distance scales as v²: 20·(30/10)²=180 m.',
 '56':'72 km/h=20 m/s, from rest uniformly to 20 m/s in 10 s covers 100 m.',
 '57':'Consecutive equal 5 s free-fall intervals cover lengths proportional to 1:3:5.',
 '58':'Impact speed 3u; 9u²=u²+2gH gives H=4u²/g.',
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(s for s in json.loads((R/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 assert [sec['text_layer_key_candidate'][n-1] for n in NUMBERS]==KEYS
 idx=json.loads((R/'data/practice-bank-index.json').read_text());assert len(idx['files'])==231
 assert [idx['chapterCounts']['Physics|'+ch] for ch in ['Motion in a Plane','Motion in a Straight Line']]==[98,32]
 assert FILE not in idx['files'] and not (R/'data'/FILE).exists()
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[5].get_text()
 assert len(doc)==30 and all(f'{n}.' in page and code in page for n,code in zip(NUMBERS,CODES))
 assert all(sum(code in pg.get_text() for pg in doc)==1 for code in CODES)
 assert set(CARDS)==set(NUMBERS) and len(PROOFS)==len(CARDS)
 qs=[];reviews=[]
 for n,key,code in zip(NUMBERS,KEYS,CODES):
  stem,choices=CARDS[n];assert stem and len(choices)==len(set(choices))==4 and all(choices)
  ident=f'physics-kinematics-pdf-ex1-q{n:03}';ch='Motion in a Straight Line'
  qs.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
    'c':ch,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':6,
    'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
    'note':f'Exercise 1 · Q{n} · PDF p.6 · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':6,'publisher_code':code,'printed_key':key,'chapter':ch,
    'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(x.encode()) for x in choices],
    'stem_figures':[],'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True})
 data=OUT/'data';data.mkdir(parents=True,exist_ok=True)
 bank={'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Motion in a Straight Line','subject':'Physics',
  'sourcePdf':PDF,'questions':qs}
 (data/FILE).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[FILE]);idx['chapterCounts']['Physics|Motion in a Straight Line']=45
 (data/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 audit={'status':'UNPUBLISHED KINEMATICS I Q46–58 PREVIEW','source_pdf':PDF,'source_sha256':src['sha256'],
  'pdf_pages_question':[6],'pdf_page_printed_key':22,'printed_key_transcription':KEYS,
  'printed_codes_in_question_order':CODES,'chapter_assignments':{'Motion in a Straight Line':NUMBERS},
  'held_source_questions':{'ex1':[21,38,40,41]+list(range(59,208)),'ex2':list(range(1,36)),'ex3':list(range(1,26))},
  'bank_files':[FILE],'questions':reviews,'figures':[],'scientific_answer_checks':PROOFS,
  'all_scientific_answers_independently_verified':True,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Kinematics I Q46–58: thirteen straight-line cards, 52 ordered choices; Q21/Q38/Q40/Q41 held')
if __name__=='__main__':main()
