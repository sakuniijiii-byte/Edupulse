#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise III PDF p.18 (Q8–9)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex3z02'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex3-page18-source-review.json'; MANIFEST='pdf-rotational-ex3-page18-chapter-manifest.json'
KEY=[4,1]; CODES=['RT0121','RT0123']
BOXES={}
HELD={
9:'The man’s speed is explicitly 1 m/s relative to the ground, so a ground-frame circuit of the radius-2 m platform takes 4π s, absent from the options. Conservation of angular momentum makes the counter-rotating platform have angular speed 0.5 rad/s and gives 2π s only for one revolution relative to the platform. The question does not specify the reference frame for “one revolution,” so the keyed 2π s requires adding a frame assumption. Hold.'
}
CARDS={
8:('A uniform solid cylinder of mass 3 kg rolls without slipping at 4 m/s into a horizontal spring with constant 200 N/m. Assuming it remains in pure rolling contact until stopped, what is maximum compression?',
 ['0.7 m','0.2 m','0.5 m','0.6 m'],
 'Initial kinetic energy is (3/4)Mv²=(3/4)(3)(4²)=36 J. At maximum compression the no-slip cylinder is momentarily at rest and all 36 J is spring energy (1/2)kx²=100x², so x=0.6 m.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][7:9]==KEY and sec['candidate_key_cells']==9 and sec['printed_key_pdf_page']==18
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==475 and idx['chapterCounts']['Physics|'+CH]==105
 assert set(CARDS)|set(HELD)==set(range(8,10)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[17];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex3-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-8];ident=f'physics-rotational-motion-pdf-ex3-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex3','sourcePdf':PDF,'sourcePage':18,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.18 · {CODES[n-8]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':18,'publisher_code':CODES[n-8],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise III partial)','exercise':'ex3',
  'exerciseLabel':'Exercise 3 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE III PDF P.18; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[18],'printed_key_pdf_page':18,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':18,'publisher_code':CODES[n-8],'printed_key':KEY[n-8],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise III p.18: one reviewed analytical card and one frame ambiguity held; production unverified')
if __name__=='__main__':main()
