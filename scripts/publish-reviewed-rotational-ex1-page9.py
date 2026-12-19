#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise I PDF p.9 (Q85–95)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex1z08'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex1-page9-source-review.json'; MANIFEST='pdf-rotational-ex1-page9-chapter-manifest.json'
KEY=[3,1,3,4,1,2,2,3,1,3,1]; CODES=[f'RT{n:04}' for n in range(83,94)]
BOXES={}
HELD={}
CARDS={
85:('A uniform thin rod of mass m and length L rotates about one end at n turns per second. What is its rotational kinetic energy?',
 ['2mL²π²n²','(1/2)mL²π²n²','(2/3)mL²π²n²','(1/6)mL²π²n²'],
 'For an end axis I=mL²/3 and ω=2πn. Thus K=(1/2)Iω²=(2/3)mL²π²n².'),
86:('A rotor initially has rotational kinetic energy E. With zero external torque, its mass is halved and radius of gyration doubled. What is its new rotational energy?',
 ['0.5E','0.25E','E','2E'],
 'I=Mk² changes by (1/2)×(2²)=2. Angular momentum L stays fixed, so K=L²/(2I) is halved.'),
87:('A particle of mass m moves uniformly in a circle of radius r with angular momentum L about the central axis. What is its kinetic energy?',
 ['L²/(mr²)','mr²L','L²/(2mr²)','L²r²/m'],
 'The point mass has I=mr² and K=L²/(2I)=L²/(2mr²).'),
88:('For circular motion, frequency doubles while kinetic energy halves. What is the new angular momentum in terms of initial L?',
 ['2L','4L','L/2','L/4'],
 'For circular motion K=Lω/2, so L=2K/ω. With K′=K/2 and ω′=2ω, L′=2(K/2)/(2ω)=L/4.'),
89:('A flywheel of inertia 400 kg·m² turns at 3000/π revolutions per minute. What is its rotational kinetic energy?',
 ['2×10⁶ J','3×10³ J','500π² J','12×10³ J'],
 'Frequency (3000/π)/60=50/π rps, so ω=100 rad/s. K=(1/2)(400)(100)²=2×10⁶ J.'),
90:('A thin ring rolls without slipping and has translational kinetic energy E. What is its total kinetic energy?',
 ['E','2E','3E','4E'],
 'For a thin ring I=MR² and v=Rω, so Krot=Iω²/2=Mv²/2=E; total is 2E.'),
91:('A thin hollow cylinder first slides without rotation, then rolls without slipping at the same centre-of-mass speed. What is the ratio of its sliding to rolling kinetic energies?',
 ['1:1','1:2','2:1','1:4'],
 'For a thin hollow cylinder I=MR², pure rolling adds rotational energy equal to translational energy. Hence energies Mv²/2 : Mv² =1:2.'),
92:('A uniform solid sphere rolls on a horizontal surface without slipping. What fraction of its total kinetic energy is rotational?',
 ['1/2','3/7','2/7','2/10'],
 'For I=2MR²/5 and v=Rω, Krot/Ktotal=(2/5)/(1+2/5)=2/7.'),
93:('For a uniform solid disc rolling without slipping, what fraction of its total kinetic energy is rotational?',
 ['1:3','1:2','2:7','2:5'],
 'With I=MR²/2, Krot/Ktotal=(1/2)/(1+1/2)=1/3, printed as 1:3.'),
94:('A wheel rolls without slipping with centre speed 2 m/s. What speed does either point at the ends of its horizontal diameter have relative to the ground?',
 ['2√10 m/s','2√3 m/s','2√2 m/s','2 m/s'],
 'At side points the rotational rim speed v is perpendicular to the centre velocity v. The resultant has magnitude √(v²+v²)=2√2 m/s.'),
95:('For which listed body rolling without slipping does rotational energy equal 50% of its total kinetic energy?',
 ['thin ring','uniform solid cylinder','thin hollow sphere','uniform solid sphere'],
 'Equality of rolling rotational and translational kinetic energy requires I=MR². Of the listed bodies only a thin ring has that central inertia.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][84:95]==KEY and sec['candidate_key_cells']==112 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==471 and idx['chapterCounts']['Physics|'+CH]==73
 assert set(CARDS)|set(HELD)==set(range(85,96)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[8];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-85];ident=f'physics-rotational-motion-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex1','sourcePdf':PDF,'sourcePage':9,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.9 · {CODES[n-85]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':9,'publisher_code':CODES[n-85],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE I PDF P.9; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[9],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':9,'publisher_code':CODES[n-85],'printed_key':KEY[n-85],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise I p.9: eleven reviewed rolling-energy cards, no holds; production unverified')
if __name__=='__main__':main()
