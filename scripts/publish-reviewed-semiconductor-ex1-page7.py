#!/usr/bin/env python3
"""One-shot source-reviewed Semiconductor Exercise I PDF p.7 (printed p.213)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'
PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex1z06.json'
REVIEW='pdf-semiconductor-ex1-page7-source-review.json'
MANIFEST='pdf-semiconductor-ex1-page7-chapter-manifest.json'
CH='Semiconductor Electronics'
KEY=[2,4,1,2,2,4,2,4,4,4,1,1]
CODES=['SC0051','SC0052','SC0053','SC0055','SC0057','SC0082','SC0083','SC0084','SC0085','SC0086','SC0087','SC0088']
# Crop rectangles in PDF points, checked against the rendered p.5 artwork.
BOXES={
 'q54-rectifier-waveform':(115,130,237,273),
 'q59-three-input-gate':(445,138,539,173),
 'q61-option1':(330,327,437,349),
 'q61-option2':(444,327,550,349),
 'q61-option3':(330,349,437,371),
 'q61-option4':(444,349,550,371),
 'q62-option1':(330,420,438,441),
 'q62-option2':(442,415,550,441),
 'q62-option3':(330,439,438,465),
 'q62-option4':(442,439,550,465),
 'q64-xnor-truth-table':(458,584,518,649),
}
HELD={57:'The question asks for the solar-cell electromotive force (open-circuit voltage) to be proportional to light intensity; the keyed second choice conflates open-circuit voltage with photocurrent. Photocurrent is approximately proportional to intensity, whereas open-circuit voltage varies roughly logarithmically with intensity and also depends on temperature and diode parameters. No printed choice reliably states the requested direct proportionality.'}
CARDS={
54:('For the pictured center-tapped two-diode full-wave rectifier, which labeled output humps are produced by diode D₂?',
 ['A and C','B and D','B and C','A and D'], 'D₂ conducts on the alternating input half cycles during which its transformer end is positive; in the source waveform those output humps are labeled B and D. The original circuit and labeled waveforms are retained.'),
55:('A full-wave rectifier runs from 50 Hz AC mains. What is its fundamental output ripple frequency?',
 ['25 Hz','50 Hz','70.7 Hz','100 Hz'], 'Both AC half cycles yield a positive output pulse. Thus ripple repeats twice per 50 Hz period: 2×50=100 Hz.'),
56:('What circuit smooths the pulsating DC output of a rectifier?',
 ['filter','oscillator','logic gate','amplifier'], 'A smoothing filter, usually including a reservoir capacitor, reduces output ripple after rectification.'),
58:('What is a Zener diode commonly used for?',
 ['rectification','voltage stabilization','amplification','generation of oscillator signals'], 'In reverse breakdown a Zener maintains an approximately fixed voltage, making it useful as a reference or shunt regulator.'),
59:('For the depicted three-input logic gate, which input values make output Y equal to 1?',
 ['A=1, B=0, C=1','A=1, B=1, C=0','A=B=C=0','A=B=C=1'], 'The pictured flat-left, round-right three-input gate is AND; its output is high only if all three inputs are high.'),
60:('When does a two-input XOR gate produce a high output?',
 ['when inputs are the same','when inputs differ','when both are low','when both are high'], 'Exclusive OR is 1 for 01 or 10 and 0 for 00 or 11.'),
61:('Which of the four original printed Boolean identities is incorrect? Inspect the attached choices for the exact complement bars.',
 ['¬(¬A·¬B)=A+B','¬(¬A+¬B)=A·B','¬¬(A·B)=A·B','¬1+¬1=1'], 'De Morgan’s laws validate positions 1 and 2, and double negation validates position 3. At position 4, ¬1+¬1=0+0=0, not 1. The four source expressions are attached in print order to preserve complement bars.'),
62:('Which of the four original printed Boolean expressions is not identically zero? Inspect the attached choices for the exact complement bars.',
 ['A·¬A','A·0','¬(A+¬A)','¬(¬A·0)'], 'The first three simplify to 0. The fourth, the complement of a product containing 0, is ¬0=1. Four cropped source expressions preserve the original bars and ordering.'),
63:('Which single kind of gate can be used repeatedly to construct arbitrary digital circuits?',
 ['OR gate','AND gate','NOT gate','NAND gate'], 'NAND is universal: it can implement NOT by tying inputs together and can be combined to form AND, OR and other functions.'),
64:('Which logic gate matches the pictured two-input truth table (output 1 for 00 and 11, 0 for 01 and 10)?',
 ['XNOR','AND','XOR','NOR'], 'The output is high precisely when the two inputs match, the equivalence or XNOR truth table.'),
65:('What gate results when all inputs of a NAND gate are tied to the same signal A?',
 ['NOT gate','AND gate','OR gate','NOR gate'], 'With both inputs tied, NAND gives ¬(A·A)=¬A, the NOT operation.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][53:65]==KEY and sec['candidate_key_cells']==87 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==451 and idx['chapterCounts']['Physics|'+CH]==46
 assert set(CARDS)|set(HELD)==set(range(54,66)) and not (set(CARDS)&set(HELD)) and len(KEY)==len(CODES)==12
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[6];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-54];ident=f'physics-semiconductor-electronics-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n}-') and '-option' not in name]
  optfigs=[[figs[f'q{n}-option{i}']] for i in range(1,5)] if n in (61,62) else [[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex1','sourcePdf':PDF,'sourcePage':7,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.7 · {CODES[n-54]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':7,'publisher_code':CODES[n-54],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE I PDF P.7; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[7],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':7,'publisher_code':CODES[n-54],'printed_key':KEY[n-54],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise I p.7: eleven reviewed cards, one solar-cell hold, eleven source figures; production unverified')
if __name__=='__main__':main()
