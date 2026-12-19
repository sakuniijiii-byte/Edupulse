#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise I PDF p.2 (Q1–12)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex1z01'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex1-page2-source-review.json'; MANIFEST='pdf-rotational-ex1-page2-chapter-manifest.json'
KEY=[4,2,1,4,4,1,2,4,2,2,1,3]; CODES=[f'RT{n:04}' for n in range(1,13)]
BOXES={'q09-four-rim-masses':(394,368,461,425)}
HELD={}
CARDS={
1:('Which printed quantity–unit pair is incorrectly matched for rotation?',
 ['rotational power — joule per second','torque — newton metre','angular displacement — radian','angular acceleration — radian per second'],
 'Angular acceleration is the time derivative of angular velocity; its unit is rad/s², not rad/s. The other three pairs have the stated units.'),
2:('For every particle of a rigid rotating body to trace a nonzero-radius circular path, where must the fixed rotation axis lie?',
 ['through any point in the body','outside the body','anywhere','through its centre of mass'],
 'When the axis lies outside the body no particle lies on the axis, so every particle follows a circle of nonzero radius. An axis through the body can leave on-axis particles stationary.'),
3:('Because Earth rotates about its axis, which statement about velocities at its surface is correct?',
 ['linear speed at the equator exceeds that at other latitudes','angular speed at the equator exceeds that at the poles','linear speed is the same everywhere but angular speed differs','both angular and linear speeds are the same everywhere'],
 'Every latitude shares Earth’s angular speed, but v=ωr⊥; the distance to the axis is greatest at the equator.'),
4:('Which printed quantity is not used as a separate direct rotational-motion variable?',
 ['moment of inertia','torque','angular velocity','mass'],
 'The rotational equations use moment of inertia, torque and angular velocity. Mass contributes to moment of inertia but is not a separate rotational analogue of these variables; this is the printed fourth choice.'),
5:('What does the moment of inertia about a fixed axis depend on?',
 ['mass distribution','distances of particles from the axis','shape of the body','all of the above'],
 'I=∑mᵢrᵢ²: the mass distribution, axis distances and shape all matter.'),
6:('Why is most of a flywheel’s mass concentrated at its rim?',
 ['to increase its moment of inertia','to decrease its moment of inertia','to increase its speed directly','to increase its power directly'],
 'Since I=∫r² dm, placing more mass farther from the axis increases rotational inertia and energy storage at a given angular speed.'),
7:('A uniform solid cylinder has equal moments of inertia about its own symmetry axis and a transverse axis through its centre. What is its length L in terms of radius R?',
 ['√2 R','√3 R','3R','R'],
 'Iaxial=MR²/2 and Itransverse=M(3R²+L²)/12. Equating them gives L²=3R², hence L=√3 R.'),
8:('Why are vehicle wheels hollow near their centres and thicker near their rims, according to the printed choices?',
 ['to minimize tyre moment of inertia','because the shape is strong','to increase speed directly','to increase tyre moment of inertia'],
 'Moving tyre mass farther from the wheel axis increases ∫r² dm. This addresses the printed inertia choice, not a claim of improved vehicle performance.'),
9:('Four point masses m lie on the rim of a uniform disc of mass M and radius R. What is the total moment of inertia about the normal central axis shown?',
 ['MR²+4mR²','(1/2)MR²+4mR²','MR²+(8/5)mR²','none of these'],
 'A uniform solid disc contributes MR²/2, and the four rim masses add 4mR². The original four-mass source diagram is attached.'),
10:('For a planar body in the X–Z plane, which perpendicular-axes identity holds?',
 ['Iₓ−Iᵧ=I𝓏','Iₓ+I𝓏=Iᵧ','Iₓ+Iᵧ=I𝓏','Iᵧ+I𝓏=Iₓ'],
 'For a planar lamina the normal y-axis has Iᵧ=Iₓ+I𝓏. The theorem requires a planar body and three concurrent perpendicular axes.'),
11:('For which listed body cannot the perpendicular-axes theorem determine the moment of inertia about a diameter?',
 ['sphere','disc','ring','blade'],
 'A sphere is three-dimensional rather than a plane lamina; the perpendicular-axes theorem in its usual form does not apply. The other listed planar bodies can use it.'),
12:('A disc has Iₓ=30 kg·m² for an in-plane axis and Iᵧ=40 kg·m² for a normal axis. What is I𝓏 for the other perpendicular in-plane axis?',
 ['70 kg·m²','50 kg·m²','10 kg·m²','0 kg·m²'],
 'For the planar disc Iᵧ=Iₓ+I𝓏, so I𝓏=40−30=10 kg·m².'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][:12]==KEY and sec['candidate_key_cells']==112 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==464 and idx['chapterCounts']['Physics|'+CH]==0
 assert set(CARDS)|set(HELD)==set(range(1,13)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[1];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-1];ident=f'physics-rotational-motion-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex1','sourcePdf':PDF,'sourcePage':2,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.2 · {CODES[n-1]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':2,'publisher_code':CODES[n-1],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE I PDF P.2; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[2],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':2,'publisher_code':CODES[n-1],'printed_key':KEY[n-1],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise I p.2: twelve reviewed cards and one original diagram; production unverified')
if __name__=='__main__':main()
