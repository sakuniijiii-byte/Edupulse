#!/usr/bin/env python3
"""One-shot rendered-print review: Properties of Matter Exercise I PDF p.11 (Q107–108)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Mechanical Properties of Fluids'
PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'; PREFIX='physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z08'
BANK=PREFIX+'.json'; REVIEW='pdf-properties-ex1-page11-source-review.json'; MANIFEST='pdf-properties-ex1-page11-chapter-manifest.json'
KEY=[3,2]; CODES=['FL0109','FL0110']
BOXES={}
HELD={108:'A two-sided soap-film area increase under constant surface tension, with only new numerical area/tension, directly repeats published Q104’s ΔE=2TΔA calculation. Hold semantic duplicate.'}
CARDS={
107:('Soap bubble A has twice the excess pressure of soap bubble B. What is the ratio of their volumes VA:VB?',
 ['1:2','1:4','1:8','1:16'],
 'For equal soap solution, Δp=4T/r. Twice pressure means half radius; volume scales as r³, so VA/VB=(1/2)³=1/8.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][106:108]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==507 and idx['chapterCounts']['Physics|'+CH]==65
 assert set(CARDS)|set(HELD)==set(range(107,109)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[10];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-107];ident=f'physics-properties-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-properties','section':'ex1','sourcePdf':PDF,'sourcePage':11,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.11 · {CODES[n-107]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':11,'publisher_code':CODES[n-107],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-properties','sourceLabel':'ALLEN PDF · Properties of Matter and Fluid Mechanics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED PROPERTIES OF MATTER EXERCISE I PDF P.11; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[11],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':11,'publisher_code':CODES[n-107],'printed_key':KEY[n-107],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Properties of Matter Exercise I p.11: one reviewed soap-bubble card and one duplicate hold; production unverified')
if __name__=='__main__':main()
