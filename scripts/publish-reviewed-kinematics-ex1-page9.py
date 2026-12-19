#!/usr/bin/env python3
"""One-shot rendered-print publisher: Kinematics Exercise I PDF p.9 Q82–90."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Straight Line'
BANK='physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z07.json';REVIEW='pdf-kinematics-ex1-page9-source-review.json';MANIFEST='pdf-kinematics-ex1-page9-chapter-manifest.json'
KEY=[1,3,2,4,3,4,2,4,4];CODES=['KN0078','KN0079','KN0080','KN0081','KN0082','KN0084','KN0085','KN0086','KN0087']
BOXES={'q88-plot':(386,122,502,204),'q89-opt1':(323,370,410,439),'q89-opt2':(440,370,526,439),'q89-opt3':(323,440,410,506),'q89-opt4':(440,440,526,506),'q90-plot':(344,589,515,703)}
HELD={82:'Source says only that the body starts from rest; the keyed fourth/third-second distance ratio 7/5 assumes constant acceleration, which is unstated. Hold missing physical condition.'}
CARDS={
83:('A particle thrown straight up in air takes t₁ to rise and t₂>t₁ to fall to the launch point. How does its launch speed v₁ compare to return speed v₂?',['v₁=v₂','v₁<v₂','v₁>v₂','data insufficient'],'Air drag dissipates mechanical energy; at the same height the return speed is smaller than the launch speed.'),
84:('A ball is thrown vertically upwards with constant, considerable air resistance. How do its ascent and descent times compare?',['ascent time ≥ descent time','ascent time < descent time','ascent time > descent time','ascent time = descent time'],'Drag adds to weight on ascent and opposes it on descent; for the same height ascent is shorter. Choice 1 prints ≥, not >.'),
85:('One body is launched vertically upward at 98 m/s at t=0; another is launched from the same point at 98 m/s at t=4 s. When do they meet, measured from the first launch?',['6 s','8 s','10 s','12 s'],'Equate 98t−½gt²=98(t−4)−½g(t−4)² with g=9.8 m/s² to get t=12 s.'),
86:('A body falls freely from rest and another is released from the same height one second later. What is their separation two seconds after the second release (g=9.8 m/s²)?',['9.8 m','49 m','24.5 m','19.6 m'],'At that instant elapsed falls are three and two seconds: Δy=½g(3²−2²)=24.5 m.'),
87:('For vertical upward projection in a uniform gravitational field, what shape is the velocity–time curve?',['parabola','ellipse','hyperbola','straight line'],'v=v₀−gt is linear in t; uniform gravity and no air drag are the standard idealization.'),
88:('In the source position–time plot, which labelled intervals have zero acceleration? Labels: (a) AB, (b) BC, (c) CD, (d) DE.',['a, b','a, c','b, d','c, d'],'Zero acceleration requires a straight-line segment of constant slope. AB and CD are straight; BC and DE are curved.'),
89:('A car starts from rest, accelerates uniformly for four seconds, then moves at constant velocity. Which ordered source position–time graph shows that motion?',['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],'x∝t² initially (increasing slope from zero); later x rises linearly with constant positive slope. Only source graph (4) shows both.'),
90:('The source v²–distance plot falls from 4600 (km/h)² at s=0 to 900 (km/h)² at s=0.6 km. What is constant acceleration in km/h²?',['2250','3084','−2250','−3084'],'v²=u²+2as: a=(900−4600)/(2×0.6)=−3083⅓ km/h², approximately −3084.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][81:90]==KEY and sec['candidate_key_cells']==207 and sec['printed_key_pdf_page']==22
 assert set(CARDS)|set(HELD)==set(range(82,91))
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==523 and idx['chapterCounts']['Physics|'+CH]==94
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[8];assert all(page.get_text().count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in BOXES}
 raw={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions=[];rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  a=KEY[n-82];ident=f'physics-kinematics-pdf-ex1-q{n:03}';assert len(choices)==len(set(choices))==4 and reason
  images=[figs[f'q{n}-plot']] if f'q{n}-plot' in figs else []
  options=[[figs[f'q89-opt{i}']] for i in range(1,5)] if n==89 else [[],[],[],[]]
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':CH,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':9,'lockOrder':True,'img':images,'optionImages':options,'note':f'Exercise 1 · Q{n} · PDF p.9 · {CODES[n-82]}','pdfReviewComplete':False}
  questions.append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':9,'publisher_code':CODES[n-82],'printed_key':a,'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':images,'ordered_option_figures':options,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE I PDF P.9; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[9],'printed_key_pdf_page':22,'questions':rows,'held_source_questions':{'82':{'pdf_page':9,'publisher_code':CODES[0],'printed_key':KEY[0],'chapter':CH,'reason':HELD[82]}},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{name:sha(b) for name,b in raw.items()},'production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},'new_questions':8,'new_ordered_choices':32,'held_questions':[82],'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 for name,b in raw.items():
  path=R/'images'/figs[name];assert not path.exists();path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b)
 (D/BANK).write_text(json.dumps({'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics Exercise I (partial)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions},ensure_ascii=False,indent=2)+'\n')
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=8;(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics I p.9: 8 straight-line cards, Q82 held, 6 source figures; production unverified')
if __name__=='__main__':main()
