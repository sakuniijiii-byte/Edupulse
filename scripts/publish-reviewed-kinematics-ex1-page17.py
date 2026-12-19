#!/usr/bin/env python3
"""One-shot rendered-print publisher: Kinematics Exercise I PDF p.17 Q155–167."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Plane'
BANK='physics-motion-in-a-plane-allen-pdf-kinematics-ex1z08.json';REVIEW='pdf-kinematics-ex1-page17-source-review.json';MANIFEST='pdf-kinematics-ex1-page17-chapter-manifest.json'
KEY=[2,1,4,4,3,1,4,1,3,3,3,3,2];CODES=[f'KN{n:04}' for n in range(150,157)]+['KN0205']+[f'KN{n:04}' for n in range(157,162)]
CARDS={
155:('At the top of ideal projectile flight, what angle separates its instantaneous velocity and acceleration?',['180°','90°','60°','45°'],'Velocity is horizontal at the apex and acceleration g is vertically downward; perpendicular vectors make 90°.'),
156:('A 3 kg particle starts at rest under force F=(6t²î+4tĵ) N. What is its velocity at t=3 s?',['18î+6ĵ m/s','18î+12ĵ m/s','12î+6ĵ m/s','none of these'],'a=F/3=2t²î+(4t/3)ĵ; integrate 0→3 s: v=(2/3)27î+(2/3)9ĵ=18î+6ĵ m/s. Source clearly prints 4tĵ, not 4ĵ.'),
157:('Bullets with initial speed u are fired in all directions from one point over level ground. What is the greatest ground area they can reach?',['π(2u²/g)²','3π(u/g)²','5π(u/2g)²','π(u²/g)²'],'Maximum range is u²/g in every azimuth; disk area πRmax²=π(u²/g)².'),
158:('At fixed launch angle, how does a projectile’s level-ground range change if launch speed doubles?',['halves','becomes one quarter','doubles','becomes four times'],'R=u²sin2θ/g, so R scales with u² and quadruples.'),
159:('A ball is launched for maximum level-ground range. If its peak height on that trajectory is H, what is its range?',['H','2H','4H','H/2'],'At θ=45°, R=u²/g and H=u²/(4g); R=4H.'),
160:('Two projectiles launched at equal speeds at 60° and 30° from the same point land at the same elevation. Which statement is true?',['Their horizontal ranges are equal','Their maximum heights are equal','Their landing velocity vectors are equal','Their flight times are equal'],'Complementary angles give sin120°=sin60° so equal range; heights, times and direction components differ.'),
161:('A ball is launched vertically upward; another equal-mass ball has the same speed but is launched at 60° to the vertical. What is their potential-energy gain ratio at the peaks?',['1:1','2:1','3:2','4:1'],'Second vertical component u cos60°=u/2; height ratio u²:(u/2)²=4:1.'),
162:('What is the ratio of projectile ranges at angles (45°−θ) and (45°+θ), with equal speed and level endpoints?',['1:1','2:3','1:2','2:1'],'The two angles are complementary; sin(90°−2θ)=sin(90°+2θ)=cos2θ, so ranges match.'),
163:('A body leaves a height h horizontally at speed √(2gh). How far from the foot of the tower does it land?',['h','h/2','2h','3h/4'],'Fall time √(2h/g); x=√(2gh)√(2h/g)=2h.'),
164:('A body is launched horizontally at speed u. What is the magnitude of its velocity after time t with no air resistance?',['gt','½gt²','√(u²+g²t²)','√(u²−g²t²)'],'Horizontal component u remains constant and vertical magnitude is gt; Pythagoras gives √(u²+g²t²).'),
165:('A ball leaves the top of a 70 m tower at 50 m/s and 30° above horizontal. Taking g=10 m/s², when does it hit the ground?',['2 s','5 s','7 s','9 s'],'Vertical coordinate y=70+25t−5t²; positive root t=7 s.'),
166:('A plane at 180 km/h releases a package from height 490 m. With g=9.8 m/s², how far horizontally does it fly?',['180 m','980 m','500 m','670 m'],'Horizontal speed=50 m/s; fall time √(2×490/9.8)=10 s; range=500 m.'),
167:('A plane flies horizontally at 98 m/s and releases an object that lands after 10 s (g=9.8 m/s²). What angle does impact velocity make with the horizontal?',['55°','45°','60°','75°'],'At impact vhorizontal=98, vvertical=gt=98 m/s, so tanφ=1 and φ=45°.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][154:167]==KEY and sec['candidate_key_cells']==207 and sec['printed_key_pdf_page']==22
 assert set(CARDS)==set(range(155,168))
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==532 and idx['chapterCounts']['Physics|'+CH]==162
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[16];assert all(page.get_text().count(code)==1 for code in CODES)
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions=[];rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  a=KEY[n-155];ident=f'physics-kinematics-pdf-ex1-q{n:03}';assert len(choices)==len(set(choices))==4 and reason
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':CH,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':17,'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],'note':f'Exercise 1 · Q{n} · PDF p.17 · {CODES[n-155]}','pdfReviewComplete':False}
  questions.append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':17,'publisher_code':CODES[n-155],'printed_key':a,'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':[],'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE I PDF P.17; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[17],'printed_key_pdf_page':22,'questions':rows,'held_source_questions':{},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{},'production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},'new_questions':13,'new_ordered_choices':52,'held_questions':[],'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 (D/BANK).write_text(json.dumps({'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics Exercise I (partial)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions},ensure_ascii=False,indent=2)+'\n')
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=13;(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics I p.17: 13 plane cards; production unverified')
if __name__=='__main__':main()
