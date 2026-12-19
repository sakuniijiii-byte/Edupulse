#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise III PDF p.17 (Q28–29)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex3z04'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex3-page17-source-review.json'; MANIFEST='pdf-modern1-ex3-page17-chapter-manifest.json'
KEY=[4,3]; CODES=['MP0087','MP0088']
BOXES={}
HELD={28:'Alpha-particle rigidity qBr and de Broglie wavelength 0.01 Å are numerically the same as published Exercise III Q14’s proton rigidity result after charge, radius and field are substituted. Hold direct computation duplicate.'}
CARDS={
29:('A stationary hydrogen atom emits a photon when its electron falls from n=5 to n=1. If R is Rydberg constant, h Planck’s constant and m atom mass, what recoil speed does it acquire?',
 ['25m/(24hR)','24m/(25hR)','24hR/(25m)','25hR/(24m)'],
 'Photon wavenumber is R(1−1/25)=24R/25, so photon momentum=h·24R/25 and opposite atomic recoil speed=24hR/(25m).'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][27:29]==KEY and sec['candidate_key_cells']==29 and sec['printed_key_pdf_page']==17
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==496 and idx['chapterCounts']['Physics|'+CH]==115
 assert set(CARDS)|set(HELD)==set(range(28,30)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[16];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex3-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-28];ident=f'physics-dual-nature-pdf-ex3-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex3','sourcePdf':PDF,'sourcePage':17,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.17 · {CODES[n-28]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':17,'publisher_code':CODES[n-28],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise III partial)','exercise':'ex3',
  'exerciseLabel':'Exercise 3 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE III PDF P.17; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[17],'printed_key_pdf_page':17,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':17,'publisher_code':CODES[n-28],'printed_key':KEY[n-28],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise III p.17: one reviewed recoil card and one numerical-duplicate hold; production unverified')
if __name__=='__main__':main()
