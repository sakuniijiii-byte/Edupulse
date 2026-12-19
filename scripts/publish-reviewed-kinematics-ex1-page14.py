#!/usr/bin/env python3
"""One-shot rendered-print publisher: Kinematics Exercise I PDF p.14 Q118–129."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Plane'
BANK='physics-motion-in-a-plane-allen-pdf-kinematics-ex1z05.json';REVIEW='pdf-kinematics-ex1-page14-source-review.json';MANIFEST='pdf-kinematics-ex1-page14-chapter-manifest.json'
KEY=[2,3,1,1,4,4,3,2,4,3,4,3];CODES=['KN0115','KN0116','KN0117','KN0118','KN0119','KN0120','KN0121','KN0122','KN0229','KN0123','KN0124','KN0223']
BOXES={'q123-held-trajectories':(130,615,210,681),'q126-trajectory':(439,284,520,371)}
HELD={123:'The printed diagram shows all three projectile apexes on the same horizontal line. Therefore all have the same vertical launch component and flight time (choice 1 true); C has the largest range, horizontal component and launch speed (choices 3 and 2 true), so choice 4 “all of the above” is also true. Printed key 4 is not unique; hold contradictory multiple-answer cell.'}
CARDS={
118:('A projectile has range 0.5 km at 75° to horizontal. What is its range at 45° with unchanged speed and landing elevation?',['0.5 km','1.0 km','1.5 km','2.0 km'],'Range∝sin2θ; sin150°=1/2, sin90°=1, so range doubles to 1.0 km.'),
119:('A projectile starts at speed u at angle θ. At a later instant its velocity is perpendicular to its launch velocity. What is its speed then?',['u cosθ','u tanθ','u cotθ','u secθ'],'Horizontal velocity u cosθ; perpendicularity gives vertical component −u cos²θ/sinθ; speed =u cotθ.'),
120:('At the apex a projectile has speed √3/2 times its launch speed u. What is its range on a level plane?',['√3u²/(2g)','u²/(2g)','3u²/(2g)','3u²/g'],'Apex speed=u cosθ=√3u/2, so θ=30° and R=u²sin60°/g=√3u²/(2g).'),
121:('A projectile launched at θ attains the maximum range on level ground. What is tanθ?',['1','√3','1/√3','2'],'Range u²sin2θ/g peaks at θ=45°, whose tangent is 1.'),
122:('A student can throw a ball straight up to a maximum height of 40 m. With the same maximum launch speed, what is its greatest range on level ground?',['40√2 m','20√2 m','20 m','80 m'],'u²/(2g)=40 m; maximum range u²/g=80 m.'),
124:('A projectile starts with horizontal velocity component a and vertical component b. If its level-ground range is twice its maximum height, which relation holds?',['a=2b','b=a','b=2a','b=4a'],'Range=2ab/g and H=b²/(2g). Setting R=2H gives 2ab=b², hence b=2a for b>0.'),
125:('A projectile trajectory has equation y=√3x−gx²/2. What is its launch angle to the horizontal?',['30°','60°','45°','none of the above'],'Coefficient of x is tanθ=√3, so θ=60°.'),
126:('At point A the source projectile has velocity 2î+3ĵ m/s. What is its velocity at point B at the same elevation, while descending?',['2î+3ĵ','−2î−3ĵ','−2î+3ĵ','2î−3ĵ'],'Horizontal velocity remains +2; vertical component reverses from +3 to −3 at the same height.'),
127:('For a level-ground projectile y=16x−x²/4 (metres), what is its horizontal range?',['16 m','8 m','64 m','12.8 m'],'Set y=0; nonzero root x=64 m.'),
128:('A projectile is launched at angle θ from the vertical with speed u. What is maximum height above launch?',['u²cosθ/(2g)','u²sin²θ/(2g)','u²sin²θ/g','u²cos²θ/(2g)'],'Vertical component u cosθ gives H=(u cosθ)²/(2g).'),
129:('At the apex of a level-ground projectile launched at 45°, what is the elevation angle seen from its launch point?',['45°','60°','tan⁻¹(1/2)','tan⁻¹(√3/2)'],'Apex horizontal distance R/2=u²/(2g), height u²/(4g), hence tanα=H/(R/2)=1/2.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][117:129]==KEY and sec['candidate_key_cells']==207 and sec['printed_key_pdf_page']==22
 assert set(CARDS)|set(HELD)==set(range(118,130))
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==529 and idx['chapterCounts']['Physics|'+CH]==126
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[13];assert all(page.get_text().count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in BOXES}
 raw={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions=[];rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  a=KEY[n-118];ident=f'physics-kinematics-pdf-ex1-q{n:03}';assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs['q126-trajectory']] if n==126 else [];opts=[[],[],[],[]]
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':CH,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':14,'lockOrder':True,'img':imgs,'optionImages':opts,'note':f'Exercise 1 · Q{n} · PDF p.14 · {CODES[n-118]}','pdfReviewComplete':False}
  questions.append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':14,'publisher_code':CODES[n-118],'printed_key':a,'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':imgs,'ordered_option_figures':opts,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE I PDF P.14; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[14],'printed_key_pdf_page':22,'questions':rows,'held_source_questions':{'123':{'pdf_page':14,'publisher_code':CODES[5],'printed_key':KEY[5],'chapter':CH,'reason':HELD[123],'source_figure':figs['q123-held-trajectories']}},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{name:sha(b) for name,b in raw.items()},'production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},'new_questions':11,'new_ordered_choices':44,'held_questions':[123],'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 for name,b in raw.items():
  path=R/'images'/figs[name];assert not path.exists();path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b)
 (D/BANK).write_text(json.dumps({'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics Exercise I (partial)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions},ensure_ascii=False,indent=2)+'\n')
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=11;(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics I p.14: 11 plane cards, Q123 held, 2 source figures; production unverified')
if __name__=='__main__':main()
