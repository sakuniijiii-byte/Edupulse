#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise II PDF p.16 (Q34–36)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex2z05'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex2-page16-source-review.json'; MANIFEST='pdf-rotational-ex2-page16-chapter-manifest.json'
KEY=[1,4,1]; CODES=[f'RT{n:04}' for n in range(189,192)]
BOXES={}
HELD={
35:'For a solid sphere and thin hollow spherical shell of equal mass and radius, gyration radii about their diameters are √(2/5)R and √(2/3)R; their ratio is √(3/5):1≈0.775:1. The keyed fourth option 3:5=0.6:1 is not equal. None of the four printed ratios matches; hold wrong printed key/options.'
}
CARDS={
34:('An additional 484 J of energy raises a flywheel from 60 rpm to 360 rpm. What is its moment of inertia?',
 ['0.7 kg·m²','3.22 kg·m²','30.8 kg·m²','0.07 kg·m²'],
 'Initial and final speeds are 2π and 12π rad/s. ΔK=(I/2)(144π²−4π²)=70π² I=484 J, so I=484/(70π²)≈0.70 kg·m².'),
36:('A constant 100 N·m torque acts on a wheel of inertia 300 kg·m² initially at rest. What angular speed does it reach after 3 s?',
 ['1 rad/s','5 rad/s','10 rad/s','15 rad/s'],
 'α=τ/I=100/300=1/3 rad/s² and ω=αt=(1/3)(3)=1 rad/s.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][33:36]==KEY and sec['candidate_key_cells']==36 and sec['printed_key_pdf_page']==16
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==480 and idx['chapterCounts']['Physics|'+CH]==134
 assert set(CARDS)|set(HELD)==set(range(34,37)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[15];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex2-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-34];ident=f'physics-rotational-motion-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex2','sourcePdf':PDF,'sourcePage':16,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.16 · {CODES[n-34]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':16,'publisher_code':CODES[n-34],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE II PDF P.16; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[16],'printed_key_pdf_page':16,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':16,'publisher_code':CODES[n-34],'printed_key':KEY[n-34],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise II p.16: two reviewed final cards and one wrong-key hold; production unverified')
if __name__=='__main__':main()
