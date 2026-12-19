#!/usr/bin/env python3
"""One-shot rendered-print publisher: Kinematics Exercise I PDF p.15 Q130–141."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Plane'
BANK='physics-motion-in-a-plane-allen-pdf-kinematics-ex1z06.json';REVIEW='pdf-kinematics-ex1-page15-source-review.json';MANIFEST='pdf-kinematics-ex1-page15-chapter-manifest.json'
KEY=[4,4,4,2,3,4,2,3,1,3,3,2];CODES=[f'KN{n:04}' for n in range(125,137)]
CARDS={
130:('A projectile has maximum level-ground range R at its launch speed. What peak height does it reach on that maximum-range (45°) trajectory?',['R','2R','R/2','R/4'],'At θ=45°, R=u²/g and H=u²sin²45°/(2g)=u²/(4g)=R/4.'),
131:('Two projectiles launched at the same speed at different angles have equal range. One is launched at π/3 with peak height y₁. What is the other peak height?',['3y₁','2y₁','y₁/2','y₁/3'],'Distinct angles for equal range sum to π/2; the other angle is π/6. Heights ratio sin²(π/6)/sin²(π/3)=1/3.'),
132:('A projectile has initial horizontal velocity 9.8 m/s and vertical velocity 19.6 m/s. What is its level-ground horizontal range (g=9.8 m/s²)?',['4.9 m','9.8 m','19.6 m','39.2 m'],'Flight time=2uy/g=4 s; range ux×t=9.8×4=39.2 m.'),
133:('A projectile has greatest possible horizontal range 400 m at its fixed launch speed. Taking launch as origin, at which point is its speed minimum?',['(400, 100) m','(200, 100) m','(400, 200) m','(200, 200) m'],'Maximum range means θ=45°. Speed is smallest at apex; x=R/2=200 m and H=R/4=100 m.'),
134:('A projectile is launched at speed u at angle θ above horizontal. What is the magnitude of its change in velocity vector between launch and apex?',['u cosθ','u','u sinθ','u cosθ−u'],'Horizontal component stays fixed; vertical component changes from u sinθ to zero, so |Δv|=u sinθ.'),
135:('For that projectile launched at speed u at angle θ, what is the signed change in speed (apex speed minus launch speed)?',['u cosθ','u','u sinθ','u cosθ−u'],'Apex speed=u cosθ, initial speed=u; final minus initial=u cosθ−u. Source says “change in speed” without specifying magnitude, and prints the negative difference.'),
136:('An arrow has range 200 m and flight time 5 s. What is its initial horizontal velocity component?',['25 m/s','40 m/s','31.25 m/s','12.5 m/s'],'Horizontal speed is constant, ux=R/t=200/5=40 m/s.'),
137:('For that arrow with flight time 5 s and g=10 m/s², what is maximum height above launch?',['25 m','40 m','31.25 m','12.5 m'],'uy=gt/2=25 m/s; H=uy²/(2g)=625/20=31.25 m. Source references Q130, but the arrow is described in Q136.'),
138:('For that arrow with flight time 5 s and g=10 m/s², what is its initial vertical velocity component?',['25 m/s','40 m/s','12.5 m/s','31.25 m/s'],'uy=gt/2=10×5/2=25 m/s. The printed “in Q.130” cross-reference means the preceding arrow question Q136.'),
139:('For that arrow with 200 m range in 5 s and g=10 m/s², what is tan of its launch angle?',['4/5','5/4','5/8','8/5'],'ux=40 m/s and uy=25 m/s, so tanθ=uy/ux=5/8. Printed Q130 cross-reference is a source typo for Q136.'),
140:('Two equal-speed projectiles fired at different angles have the same level-ground range. If their peak heights are y₁ and y₂, what is y₁+y₂?',['u²/g','2u²/g','u²/(2g)','u²/(4g)'],'Complementary launch angles θ and π/2−θ have Hsum=u²[sin²θ+cos²θ]/(2g)=u²/(2g).'),
141:('Two balls are thrown at speeds u and u/2 and cover the same level-ground range. The slower one is fired at 15° to horizontal. What is the faster one’s angle among the printed choices?',['sin⁻¹(1/8)','½sin⁻¹(1/8)','⅓sin⁻¹(1/8)','¼sin⁻¹(1/8)'],'Equal range: u²sin(2θ)/g=(u/2)²sin30°/g=u²/(8g), so θ=½arcsin(1/8).')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][129:141]==KEY and sec['candidate_key_cells']==207 and sec['printed_key_pdf_page']==22
 assert set(CARDS)==set(range(130,142))
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==530 and idx['chapterCounts']['Physics|'+CH]==137
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[14];assert all(page.get_text().count(code)==1 for code in CODES)
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions=[];rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  a=KEY[n-130];ident=f'physics-kinematics-pdf-ex1-q{n:03}';assert len(choices)==len(set(choices))==4 and reason
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':CH,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':15,'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],'note':f'Exercise 1 · Q{n} · PDF p.15 · {CODES[n-130]}','pdfReviewComplete':False}
  questions.append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':15,'publisher_code':CODES[n-130],'printed_key':a,'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':[],'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE I PDF P.15; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[15],'printed_key_pdf_page':22,'questions':rows,'held_source_questions':{},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{},'production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},'new_questions':12,'new_ordered_choices':48,'held_questions':[],'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 (D/BANK).write_text(json.dumps({'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics Exercise I (partial)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions},ensure_ascii=False,indent=2)+'\n')
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=12;(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics I p.15: 12 plane cards; production unverified')
if __name__=='__main__':main()
