#!/usr/bin/env python3
"""Stage, never publish: source-reviewed Kinematics I PDF p.7 Q59–70."""
from pathlib import Path
import hashlib,json
import pymupdf
R=Path(__file__).resolve().parents[1];OUT=R/'.cache/new-physics-review/kinematics-ex1-page7-preview'
PDF='EXERCISE - KINEMATICS (1).pdf';NUMBERS=list(range(59,71));KEYS=[3,3,3,2,1,2,3,2,3,2,3,2]
CODES=[f'KN{n:04}' for n in range(55,67)]
FILE='physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z05.json'
CARDS={
59:(r'A stone falls from a balloon that is descending at a uniform rate of $12\,\mathrm{ms^{-1}}$. The displacement of the stone from the point of release after 10 seconds is : ($g=9.8\,\mathrm{m/s^2}$)',
 ['490 m','510 m','610 m','725 m']),
60:(r'A rocket is fired vertically from the ground. It moves upwards with a constant acceleration of $10\,\mathrm{m/s^2}$. After 30 seconds the fuel is finished. After what time from the instant of firing the rocket will it attain the maximum height ? $g=10\,\mathrm{m/s^2}$ :',
 ['30 s','45 s','60s','75 s']),
61:(r'A body is released from the top of a tower of height H metres. It takes t time to reach the ground. Where is the body $\dfrac{t}{2}$ time after the release :',
 [r'At $\dfrac{H}{2}$ metres from ground',r'At $\dfrac{H}{4}$ metres from ground',r'At $\dfrac{3H}{4}$ metres from the ground',r'At $\dfrac{H}{6}$ metres from the ground']),
62:('A body dropped from the top of a tower covers a distance 7x in the last second of its journey, where x is the distance covered in first second. How much time does it take to reach the ground?',
 ['3s','4s','5s','6s']),
63:(r"A body falling from height 'h' takes $t_1$ time to reach the ground. The time taken to cover the first half of the height is :",
 [r'$t_2=\dfrac{t_1}{\sqrt{2}}$',r'$t_1=\dfrac{t_2}{\sqrt{2}}$',r'$t_2=t_1$','None of these']),
64:(r'Two balls are dropped from different heights at different instants. Second ball is dropped 2 seconds after the first ball. If both balls reach the ground simultaneously after 5 seconds of dropping the first ball, then the difference between the initial heights of the two balls will be: ($g=9.8\,\mathrm{m/s^2}$)',
 ['58.8 m','78.4 m','98.0 m','117.6 m']),
65:('Drops of water fall from the roof of a building 18m high at regular intervals of time. When the first drop reaches the ground, at the same instant fourth drop begins to fall. What are the distances of the second and third drops from the roof ?',
 ['6 m and 2 m','6 m and 3 m','8 m and 2 m','4 m and 2 m']),
66:('If an iron ball and a wooden ball of same radii are released from a height h in vacuum then time taken by both of them to reach ground will be :',
 ['unequal','exactly equal','roughly equal','zero']),
67:('Water drops fall at regular intervals from a tap 5 m above the ground. The third drop is leaving the tap at the instant the first drop touches the ground. How far above the ground is the second drop at that instant ?',
 ['1.25 m','2.50 m','3.75 m','4.00 m']),
68:('If a ball is thrown vertically upwards with 40 m/s. its velocity after two seconds will be :',
 ['10 m/s','20 m/s','30 m/s','40 m/s']),
69:('A stone is dropped from a certain height which can reach the ground in 5 seconds. It is stopped after 3 seconds of its fall and is again released. The total time taken by the stone to reach the ground will be :',
 ['6 s','6.5 s','7 s','7.5 s']),
70:('With what speed should a body be thrown upwards so that the distances traversed in 5th second and 6th second are equal ?',
 ['58.4 m/s','49 m/s',r'$\sqrt{98}$ m/s','98 m/s']),
}
PROOFS={
 '59':'Balloon descends at 12 m/s; stone falls 12·10+9.8·10²/2=610 m below release.',
 '60':'Rocket has 300 m/s upward at 30 s; another 300/10=30 s to apex, total 60 s.',
 '61':'After t/2, fall distance H/4, remaining height 3H/4.',
 '62':'Last-second/first-second distance =2T−1=7 ⇒ T=4 s.',
 '63':'For free fall h=gt₁²/2 and h/2=gt₂²/2 ⇒ t₂=t₁/√2; t₂ is the half-height time introduced in choices.',
 '64':'First ball falls 5 s, second 3 s; height difference 9.8·(25−9)/2=78.4 m.',
 '65':'First drop takes 3 intervals; second 2, third 1 ⇒ distances from roof 18·4/9=8 m and 18/9=2 m.',
 '66':'In vacuum both balls have identical acceleration g, so times from equal h are exactly equal.',
 '67':'First drop takes 2 intervals, second 1 ⇒ second falls 5/4=1.25 m, remains 3.75 m above ground.',
 '68':'v=u−gt: for conventional g≈10 m/s², v=20 m/s (or 20.4 m/s at g=9.8, nearest option 20).',
 '69':'After 3 s stopped, first fall distance is 9g/2; remaining is (25−9)g/2 and takes 4 s from rest; total 7 s.',
 '70':'Equal fifth/sixth second distances about the apex require apex at t=5 s; u=5g=49 m/s for g=9.8.',
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(s for s in json.loads((R/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 assert [sec['text_layer_key_candidate'][n-1] for n in NUMBERS]==KEYS
 idx=json.loads((R/'data/practice-bank-index.json').read_text());assert len(idx['files'])==232
 assert [idx['chapterCounts']['Physics|'+ch] for ch in ['Motion in a Plane','Motion in a Straight Line']]==[98,45]
 assert FILE not in idx['files'] and not (R/'data'/FILE).exists()
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[6].get_text()
 assert len(doc)==30 and all(f'{n}.' in page and code in page for n,code in zip(NUMBERS,CODES))
 assert all(sum(code in pg.get_text() for pg in doc)==1 for code in CODES)
 assert set(CARDS)==set(NUMBERS) and len(PROOFS)==len(CARDS)
 qs=[];reviews=[]
 for n,key,code in zip(NUMBERS,KEYS,CODES):
  stem,choices=CARDS[n];assert stem and len(choices)==len(set(choices))==4 and all(choices)
  ident=f'physics-kinematics-pdf-ex1-q{n:03}';ch='Motion in a Straight Line'
  qs.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
    'c':ch,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':7,
    'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
    'note':f'Exercise 1 · Q{n} · PDF p.7 · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':7,'publisher_code':code,'printed_key':key,'chapter':ch,
    'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(x.encode()) for x in choices],
    'stem_figures':[],'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True})
 data=OUT/'data';data.mkdir(parents=True,exist_ok=True)
 bank={'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Motion in a Straight Line','subject':'Physics',
  'sourcePdf':PDF,'questions':qs}
 (data/FILE).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[FILE]);idx['chapterCounts']['Physics|Motion in a Straight Line']=57
 (data/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 audit={'status':'UNPUBLISHED KINEMATICS I Q59–70 PREVIEW','source_pdf':PDF,'source_sha256':src['sha256'],
  'pdf_pages_question':[7],'pdf_page_printed_key':22,'printed_key_transcription':KEYS,
  'printed_codes_in_question_order':CODES,'chapter_assignments':{'Motion in a Straight Line':NUMBERS},
  'held_source_questions':{'ex1':[21,38,40,41]+list(range(71,208)),'ex2':list(range(1,36)),'ex3':list(range(1,26))},
  'bank_files':[FILE],'questions':reviews,'figures':[],'scientific_answer_checks':PROOFS,
  'all_scientific_answers_independently_verified':True,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Kinematics I Q59–70: twelve straight-line cards, 48 ordered choices; Q21/Q38/Q40/Q41 held')
if __name__=='__main__':main()
