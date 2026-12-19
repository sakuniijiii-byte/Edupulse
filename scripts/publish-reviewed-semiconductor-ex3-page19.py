#!/usr/bin/env python3
"""One-shot source-reviewed Semiconductor Exercise III PDF p.19 (printed p.225)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'
PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex3z04.json'
REVIEW='pdf-semiconductor-ex3-page19-source-review.json'
MANIFEST='pdf-semiconductor-ex3-page19-chapter-manifest.json'
CH='Semiconductor Electronics'
KEY=[1,4,4,3,1,3]
CODES=['SC0232','SC0233','SC0234','SC0235','SC0236','SC0144']
# Crop rectangles in PDF points, checked against the rendered p.5 artwork.
BOXES={
 'q27-network':(92,271,251,329),
 'q29-and-absorption':(348,89,510,141),
 'q30-timed-waveforms':(345,284,506,358),
}
HELD={
25:'NOR output is low whenever at least one input is high, the complement of the NOR high-for-00 condition already published as Exercise I Q68. Hold semantic duplicate.',
26:'NAND output is low if and only if all inputs are high, already captured by the reviewed NAND truth table published on Exercise III Q20. Hold semantic duplicate.',
28:'The pictured OR(A,B) AND ¬(A·B) gives XOR, already published with other equivalent gate networks in Exercise I Q77 and Exercise II Q12 held as duplicate. Hold semantic/circuit duplicate.'
}
CARDS={
27:('What Boolean expression represents the pictured two OR gates, each receiving W, feeding an AND gate?',
 ['W·(X+Y)','X·(X·Y)','W+(X+Y)','W+(X·Y)'],
 'The diagram produces (W+X)(W+Y). By distribution and absorption this equals W+XY, the fourth printed expression. The source network is attached.'),
29:('What standard gate function is implemented by the pictured inverter/OR/AND circuit?',
 ['AND','OR','NAND','NOR'],
 'The direct upper path carries A; the lower path forms ¬A+B. The final AND gives A(¬A+B)=A¬A+AB=AB, an AND gate.'),
30:('For the original labeled A/B input and C output voltage waveforms, which two-input gate produces C?',
 ['AND','NAND','OR','NOR'],
 'C is high on every interval in which either A or B is high: from t₁ through t₄ and again t₅ through t₆, otherwise low. Thus C=A+B (OR). The original timed traces remain attached.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][24:30]==KEY and sec['candidate_key_cells']==30 and sec['printed_key_pdf_page']==19
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==463 and idx['chapterCounts']['Physics|'+CH]==116
 assert set(CARDS)|set(HELD)==set(range(25,31)) and not (set(CARDS)&set(HELD)) and len(KEY)==len(CODES)==6
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[18];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex3-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-25];ident=f'physics-semiconductor-electronics-pdf-ex3-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-') and '-option' not in name]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex3','sourcePdf':PDF,'sourcePage':19,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.19 · {CODES[n-25]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':19,'publisher_code':CODES[n-25],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise III partial)','exercise':'ex3',
  'exerciseLabel':'Exercise 3 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE III PDF P.19; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[19],'printed_key_pdf_page':19,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':19,'publisher_code':CODES[n-25],'printed_key':KEY[n-25],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise III p.19: three reviewed cards, three duplicate holds and three source figures; production unverified')
if __name__=='__main__':main()
