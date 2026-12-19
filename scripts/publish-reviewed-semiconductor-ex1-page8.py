#!/usr/bin/env python3
"""One-shot source-reviewed Semiconductor Exercise I PDF p.8 (printed p.214)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'
PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex1z07.json'
REVIEW='pdf-semiconductor-ex1-page8-source-review.json'
MANIFEST='pdf-semiconductor-ex1-page8-chapter-manifest.json'
CH='Semiconductor Electronics'
KEY=[2,4,3,1,1,3,3,1,1,4,3,4]
CODES=['SC0089','SC0090','SC0091','SC0092','SC0093','SC0094','SC0095','SC0096','SC0097','SC0098','SC0099','SC0100']
# Crop rectangles in PDF points, checked against the rendered p.5 artwork.
BOXES={
 'q69-or-and':(166,377,282,420),
 'q73-nor-pair':(356,92,488,131),
 'q75-bubbled-gates':(329,357,495,404),
 'q77-xor-network':(332,625,515,704),
}
HELD={
67:'The printed key 4 claims that OR followed by either a NOR gate or a NAND gate works as an inverter as well as OR followed by NOT. This requires both input pins of the second two-input gate to be tied to the OR output; the stem does not specify that connection. Without it the NOR/NAND choices have an unconstrained second input.',
71:'The rendered OR(A,B) feeding AND with C yields Y=(A+B)·C. Printed key 3 selects 110, for which C=0 and Y=0. Choice 1 (101) actually yields 1. Hold printed-key/diagram contradiction.',
72:'Two-input equality output is XNOR, already published in Exercise I Q64 with its source truth table. Hold semantic duplicate.',
74:'NAND followed by a one-input inverter (the source calls it single-input NOR) gives AND, already published as Exercise I Q66 NAND followed by NOT. Hold semantic duplicate.',
76:'The pictured first tied NAND yields ¬A, the second tied NAND driven by ¬B yields B, the middle NAND yields ¬(¬A·B), and the final tied NOR inverts this to ¬A·B. This is not the printed keyed NOR(A,B) gate; hold diagram/key mismatch.'
}
CARDS={
66:('Which logic gate results when a NAND gate is followed by a NOT gate?',
 ['OR','AND','NOR','XOR'], 'NOT reverses the NAND output: ¬[¬(A·B)]=A·B, the AND function.'),
68:('Under what input condition does a two-input NOR gate output 1?',
 ['either input is 0','either input is 1','both inputs are 0','both inputs are 1'], 'NOR produces ¬(A+B), which is 1 only when A=B=0.'),
69:('What is the output Y of the pictured OR-AND network with A and complemented B as inputs?',
 ['A','¬A','A+B','A·B'], 'The original drawing sends A to one AND input and (A+¬B) from the OR to the other. Absorption gives Y=A·(A+¬B)=A.'),
70:('For Y=A·¬B+A·B, what is the output when A=1 and B=0?',
 ['1','0','both 1 and 0','none of these'], 'With A=1 and B=0, the first term A·¬B=1 and the second A·B=0, so Y=1. The source has a complement bar on B only in its first product.'),
73:('What function does the pictured NOR gate followed by a tied-input NOR gate perform?',
 ['OR','AND','NOT','NAND'], 'The first gate produces ¬(A+B). The tied inputs of the second NOR invert this result, giving A+B: OR.'),
75:('What gates are implemented by the two original symbols (a) OR with input bubbles and (b) AND with input bubbles?',
 ['(a) AND, (b) OR','(a) NOR, (b) NAND','(a) OR, (b) AND','(a) NAND, (b) NOR'], 'By De Morgan, (a) ¬A+¬B=¬(A·B) is NAND; (b) ¬A·¬B=¬(A+B) is NOR. The exact original bubble placements are attached.'),
77:('What standard logic function is implemented by the pictured two-inverter, two-AND, one-OR network?',
 ['AND','NAND','NOR','XOR'], 'The crossed lines in the original drawing do not join. Its product terms are ¬A·B and A·¬B, and their OR is A⊕B (XOR).'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][65:77]==KEY and sec['candidate_key_cells']==87 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==452 and idx['chapterCounts']['Physics|'+CH]==57
 assert set(CARDS)|set(HELD)==set(range(66,78)) and not (set(CARDS)&set(HELD)) and len(KEY)==len(CODES)==12
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[7];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-66];ident=f'physics-semiconductor-electronics-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n}-') and '-option' not in name]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex1','sourcePdf':PDF,'sourcePage':8,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.8 · {CODES[n-66]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':8,'publisher_code':CODES[n-66],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE I PDF P.8; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[8],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':8,'publisher_code':CODES[n-66],'printed_key':KEY[n-66],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise I p.8: seven reviewed cards, five holds, four circuit diagrams; production unverified')
if __name__=='__main__':main()
