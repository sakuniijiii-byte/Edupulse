#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise I PDF p.10 (Q96–106)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex1z09'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex1-page10-source-review.json'; MANIFEST='pdf-rotational-ex1-page10-chapter-manifest.json'
KEY=[3,2,4,4,1,4,1,2,2,3,4]; CODES=[f'RT{n:04}' for n in range(94,105)]
BOXES={}
HELD={
98:'The question states only “a sphere” rolling, without distinguishing uniform solid from hollow spherical shell. The keyed rotational-energy share 2:7 assumes a solid sphere and duplicates published Q92; a hollow shell gives 2:5. Hold both missing construction and semantic duplicate.',
101:'General rotational energy K=L²/(2I) is already the formula used and solved in published Q66 on PDF p.7 (and in specific form Q87). Hold semantic duplicate.'
}
CARDS={
96:('A ball of radius R rolls without slipping and has radius of gyration K about its centre. What fraction of its total kinetic energy is rotational?',
 ['(K²+R²)/R²','K²/R²','K²/(K²+R²)','R²/(K²+R²)'],
 'Using I=MK² and v=Rω, the rotational fraction is (MK²ω²)/(Mv²+MK²ω²)=K²/(R²+K²).'),
97:('If a rotor’s angular speed doubles while its moment of inertia is halved, by what factor does its rotational kinetic energy change?',
 ['4','2','1','1/2'],
 'K=(1/2)Iω², so K′/K=(1/2)(2²)=2.'),
99:('A person spinning on a freely rotating stool brings outstretched arms to the sides. What happens to the system’s kinetic energy K and angular momentum L?',
 ['both K and L increase','both unchanged','K unchanged and L increases','K increases while L stays constant'],
 'Internal arm motion decreases I with no external axle torque; L remains constant while K=L²/(2I) increases. The person performs internal work.'),
100:('A thin uniform ring of mass 0.4 kg rolls without slipping at 10 cm/s. What is its total kinetic energy?',
 ['4×10⁻³ J','4×10⁻² J','2×10⁻³ J','2×10⁻² J'],
 'A thin ring has equal translational and rotational energies, so total K=Mv²=(0.4)(0.10)²=4×10⁻³ J.'),
102:('A uniform solid disc rolls without slipping down an incline of length L at angle θ to the horizontal. What is its bottom speed?',
 ['√(4gL sinθ/3)','√(2gL sinθ/3)','√(10gL sinθ/7)','√(4gL sinθ)'],
 'For I/(MR²)=1/2, energy conservation gives v²=2g(Lsinθ)/(1+1/2)=4gLsinθ/3.'),
103:('A thin spherical shell and uniform solid cylinder of equal radius roll without slipping down the same incline. What is the ratio of their accelerations, shell to cylinder?',
 ['15:14','9:10','2:3','3:5'],
 'a=g sinθ/(1+I/MR²). Shell has 2/3 and cylinder 1/2, so accelerations 3g sinθ/5 and 2g sinθ/3; ratio 9:10.'),
104:('A thin ring moves down an incline of length L first by frictionless sliding and then by pure rolling from rest. What is the ratio of sliding time t₁ to rolling time t₂?',
 ['√2:1','1:√2','1:2','2:1'],
 'Sliding has a=g sinθ while rolling ring has a=g sinθ/2; for fixed distance t∝1/√a, so tslide:troll=1:√2.'),
105:('A solid sphere rolls without slipping down an incline while a rectangular block slides without friction down a similar incline from rest. Which arrives first?',
 ['simultaneously','sphere','block','depends on density'],
 'For the sphere a=5g sinθ/7, less than the frictionless block’s a=g sinθ. Starting from the same distance, the block arrives first.'),
106:('A uniform solid sphere and uniform solid disc of the same mass and diameter roll the same distance down an incline. What is the ratio of their travel times, sphere to disc?',
 ['15:14','√15:√14','15²:14²','√14:√15'],
 'Their accelerations are 5g sinθ/7 and 2g sinθ/3. Times scale as 1/√a, so ts:td=√((2/3)/(5/7))=√14:√15.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][95:106]==KEY and sec['candidate_key_cells']==112 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==472 and idx['chapterCounts']['Physics|'+CH]==84
 assert set(CARDS)|set(HELD)==set(range(96,107)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[9];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-96];ident=f'physics-rotational-motion-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex1','sourcePdf':PDF,'sourcePage':10,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.10 · {CODES[n-96]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':10,'publisher_code':CODES[n-96],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE I PDF P.10; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[10],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':10,'publisher_code':CODES[n-96],'printed_key':KEY[n-96],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise I p.10: nine reviewed rolling cards and two duplicate/underspecified holds; production unverified')
if __name__=='__main__':main()
