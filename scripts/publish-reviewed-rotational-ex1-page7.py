#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise I PDF p.7 (Q63–75)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex1z06'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex1-page7-source-review.json'; MANIFEST='pdf-rotational-ex1-page7-chapter-manifest.json'
KEY=[3,4,3,3,1,3,4,1,1,1,2,1,2]; CODES=[f'RT{n:04}' for n in range(61,74)]
BOXES={}
HELD={
64:'Angular momentum of planar orbital motion perpendicular to the orbital plane duplicates published Q57 on PDF p.6 (and held Q59). Hold semantic duplicate.',
70:'For a finite-radius stick, tension follows the winding string and is not directed through the stick axis, so angular momentum about the stick axis is not conserved; tension is normal to the involute motion and kinetic energy can be conserved instead (choice 3). For a zero-radius idealized stick, both quantities could be conserved. The keyed angular-momentum choice 1 is not uniquely supported by the stated geometry.',
72:'Melting ice at a pole does not alone specify where the meltwater flows. The keyed increase of Earth moment of inertia requires redistribution to lower latitudes, absent in the source. Hold the missing transport assumption.',
73:'The Earth losing its atmosphere does not specify what angular momentum escapes with the atmosphere, nor the resulting mass distribution. The keyed shorter day assumes that Earth retains total angular momentum despite mass loss. Hold unsupported conservation assumption.',
75:'An object suddenly sticking to a rotating rim raises moment of inertia, but its initial angular momentum is not specified. A co-rotating or fast incoming object can produce a different post-collision angular speed; the keyed decrease requires the object initially have negligible angular momentum about the axle. Hold missing initial-state assumption.'
}
CARDS={
63:('A particle moves at constant velocity parallel to the X axis. What happens to its angular momentum about the origin?',
 ['increases with time','decreases with time','remains constant','cannot be determined'],
 'With no net force the torque is zero, so dL/dt=0. Equivalently r×mv is constant since the change of r is parallel to v.'),
65:('Two rotors have moments of inertia I and 2I and equal rotational kinetic energies. What is their angular-momentum ratio, first to second?',
 ['1:2','√2:1','1:√2','2:1'],
 'From K=L²/(2I), equal K implies L∝√I. Therefore L₁:L₂=√I:√(2I)=1:√2.'),
66:('A body has rotational kinetic energy Krot and moment of inertia I about a specified axis. What is the magnitude of angular momentum along the axis?',
 ['I Krot','2√(I Krot)','√(2I Krot)','2I Krot'],
 'Krot=L²/(2I); solving for L gives √(2I Krot).'),
67:('A 10 kg point body at radius 0.1 m rotates at 10 rad/s. What is its angular momentum about the rotation axis?',
 ['1 kg·m²/s','0.1 kg·m²/s','100 kg·m²/s','10 kg·m²/s'],
 'L=mr²ω=10×(0.1)²×10=1 kg·m²/s.'),
68:('A 1 kg particle moves around a circle of diameter 2.0 m, completing ten turns in 31.4 s. What is its angular momentum about the centre?',
 ['1.0 kg·m²/s','1.5 kg·m²/s','2.0 kg·m²/s','4.0 kg·m²/s'],
 'Radius is 1 m. Angular speed =20π/31.4≈2 rad/s, hence L=mr²ω≈2 kg·m²/s.'),
69:('A mass m moves around a circle of radius r with angular momentum magnitude L about the centre. What is its centripetal-force magnitude?',
 ['L²/(mr)','mL²/r','L²/(mr²)','L²/(mr³)'],
 'L=mvr so v=L/(mr); then F=mv²/r=L²/(mr³).'),
71:('A table with moment of inertia 100 kg·m² turns once in 10 s. A stationary-in-radius 50 kg person at its centre moves 2 m from the centre. Assuming negligible external axle torque, what is the final angular speed?',
 ['2π/30 rad/s','20π/30 rad/s','2π/3 rad/s','2π rad/s'],
 'Initial ω=2π/10=π/5 and I=100. Final I=100+50×(2²)=300, so ω=(100/300)(π/5)=π/15=2π/30 rad/s.'),
74:('A rotating wheel has an object stick to its rim. What happens to the moment of inertia of the combined system about its axis?',
 ['increases','decreases','remains unchanged','cannot be determined'],
 'The extra object adds mr²>0 to the combined moment of inertia about that axis, independent of its initial motion.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][62:75]==KEY and sec['candidate_key_cells']==112 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==469 and idx['chapterCounts']['Physics|'+CH]==59
 assert set(CARDS)|set(HELD)==set(range(63,76)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[6];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-63];ident=f'physics-rotational-motion-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex1','sourcePdf':PDF,'sourcePage':7,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.7 · {CODES[n-63]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':7,'publisher_code':CODES[n-63],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE I PDF P.7; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[7],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':7,'publisher_code':CODES[n-63],'printed_key':KEY[n-63],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise I p.7: eight reviewed cards and five documented holds; production unverified')
if __name__=='__main__':main()
