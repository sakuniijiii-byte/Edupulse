#!/usr/bin/env python3
"""One-shot rendered-print publisher: Kinematics Exercise I PDF p.16 Q142–154."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Plane'
BANK='physics-motion-in-a-plane-allen-pdf-kinematics-ex1z07.json';REVIEW='pdf-kinematics-ex1-page16-source-review.json';MANIFEST='pdf-kinematics-ex1-page16-chapter-manifest.json'
KEY=[2,2,4,1,4,3,2,4,2,3,4,2,3];CODES=[f'KN{n:04}' for n in range(137,150)]
CARDS={
142:('A projectile has level-ground range R and flight time T such that R=5T² numerically (g=10 m/s²). At what launch angle?',['30°','45°','60°','90°'],'R/T²=(g/2)cotθ=5cotθ; 5cotθ=5 gives θ=45°.'),
143:('A projectile has initial velocity 6î+8ĵ m/s; take g=10 m/s². What is its horizontal range at launch height?',['4.8 m','9.6 m','19.2 m','14.0 m'],'R=ux(2uy/g)=6×16/10=9.6 m.'),
144:('A gun launches a projectile at speed v, giving level-ground range R. Which printed expression gives a launch angle θ that produces R?',['cos⁻¹(v²/Rg)','cos⁻¹(Rg/v²)','½sin⁻¹(v²/Rg)','½sin⁻¹(Rg/v²)'],'R=(v²/g)sin2θ; 2θ=sin⁻¹(Rg/v²) for the lower-angle branch, so θ=½sin⁻¹(Rg/v²).'),
145:('At a fixed launch speed a projectile has maximum range 1000 m. What maximum height does it reach on that maximum-range trajectory?',['250 m','500 m','1000 m','2000 m'],'Maximum range θ=45°; H=u²/(4g)=Rmax/4=250 m.'),
146:('A projectile starts at speed v and launch angle θ. What is its velocity direction angle relative to the positive horizontal after time t?',['θ','tan⁻¹(θ/t)','tan⁻¹[v cosθ/(v sinθ−gt)]','tan⁻¹[(v sinθ−gt)/(v cosθ)]'],'Horizontal velocity v cosθ, vertical velocity v sinθ−gt, so tanφ=vy/vx.'),
147:('A projectile launched at 45° from ground passes just over a wall 8 m away, then lands 4 m beyond the wall at the same elevation. What is wall height?',['2/3 m','4/3 m','8/3 m','3/4 m'],'Total range 12 m. y=x tan45°(1−x/R)=8(1−8/12)=8/3 m at wall.'),
148:('A gun’s greatest horizontal range is 16 km. At g=10 m/s², what is its launch speed?',['1600 m/s','400 m/s','200√2 m/s','160√10 m/s'],'Rmax=u²/g, so u=√(16000×10)=400 m/s.'),
149:('A body is launched at 9.8 m/s and 30° above horizontal, returning to its launch height. How long does flight take (g=9.8 m/s²)?',['3 s','2 s','1.5 s','1 s'],'T=2u sin30°/g=1 s.'),
150:('Three projectiles at equal speed are launched at 30°, 45° and 60°. Which statement about their level-ground ranges is correct?',['All three unequal','30° and 60° equal and less than 45°','30° and 60° equal and greater than 45°','All three equal'],'R∝sin2θ: sin60°=sin120°<sin90°.'),
151:('A ball of kinetic energy E is launched at 45° to horizontal. What is its kinetic energy at the highest point (no drag)?',['E','E/√2','E/2','zero'],'At apex horizontal speed=u cos45°=u/√2; kinetic energy scales as speed² and equals E/2.'),
152:('A projectile is fired at an angle where horizontal range is three times maximum height. What is the angle approximately?',['25°','33°','42°','53°'],'R/H=4cotθ=3, so tanθ=4/3 and θ≈53°.'),
153:('At fixed launch speed, two distinct complementary angles give the same level-ground range R. If their flight times are t₁ and t₂, how does t₁t₂ depend on R?',['proportional to R²','proportional to R','proportional to 1/R','proportional to 1/R²'],'t₁t₂=(2u sinθ/g)(2u cosθ/g)=2u²sin2θ/g²=2R/g.'),
154:('A fixed-speed projectile launched at 60° rises to 90 m. What height would it reach if launched at 30°?',['90 m','45 m','30 m','15 m'],'Peak height∝sin²θ; H30/H60=(1/4)/(3/4)=1/3; H30=30 m.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][141:154]==KEY and sec['candidate_key_cells']==207 and sec['printed_key_pdf_page']==22
 assert set(CARDS)==set(range(142,155))
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==531 and idx['chapterCounts']['Physics|'+CH]==149
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[15];assert all(page.get_text().count(code)==1 for code in CODES)
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions=[];rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  a=KEY[n-142];ident=f'physics-kinematics-pdf-ex1-q{n:03}';assert len(choices)==len(set(choices))==4 and reason
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':CH,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':16,'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],'note':f'Exercise 1 · Q{n} · PDF p.16 · {CODES[n-142]}','pdfReviewComplete':False}
  questions.append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':16,'publisher_code':CODES[n-142],'printed_key':a,'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':[],'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE I PDF P.16; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[16],'printed_key_pdf_page':22,'questions':rows,'held_source_questions':{},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{},'production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},'new_questions':13,'new_ordered_choices':52,'held_questions':[],'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 (D/BANK).write_text(json.dumps({'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics Exercise I (partial)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions},ensure_ascii=False,indent=2)+'\n')
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=13;(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics I p.16: 13 plane cards; production unverified')
if __name__=='__main__':main()
