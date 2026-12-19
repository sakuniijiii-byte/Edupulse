#!/usr/bin/env python3
"""One-shot source-reviewed Semiconductor Exercise II PDF p.11 (printed p.217)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'
PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex2z02.json'
REVIEW='pdf-semiconductor-ex2-page11-source-review.json'
MANIFEST='pdf-semiconductor-ex2-page11-chapter-manifest.json'
CH='Semiconductor Electronics'
KEY=[3,1,2,4,2,4,3,2]
CODES=['SC0169','SC0170','SC0178','SC0179','SC0183','SC0185','SC0265','SC0266']
# Crop rectangles in PDF points, checked against the rendered p.5 artwork.
BOXES={
 'q08-two-diodes':(75,127,279,221),
 'q09-and-nand':(87,320,239,355),
 'q10-nor-network':(88,444,244,476),
 'q11-option1':(88,627,211,655),
 'q11-option2':(88,657,211,685),
 'q11-option3':(88,686,211,714),
 'q11-option4':(88,716,211,745),
 'q14-led-switches':(323,394,524,521),
}
HELD={12:'The rendered two-inverter, two-AND, one-OR network computes A·¬B+¬A·B, exactly the XOR construction already published as Exercise I Q77. Hold semantic/circuit duplicate despite a different answer format.'}
CARDS={
8:('In the pictured 10 V circuit with ideal diodes D₁/D₂, what current passes through the 2 Ω resistor R₁?',
 ['1.43 A','3.13 A','2.5 A','10.0 A'], 'The 10 V source makes the top node positive. D₁ blocks downward current while D₂ conducts into the 2 Ω R₃ branch. R₁=2 Ω and R₃=2 Ω are in series, so I=10/(2+2)=2.5 A.'),
9:('In the pictured AND gate P followed by NAND gate Q with input C, what are outputs Y when A,B,C are all 0 and then all 1?',
 ['1,0','1,1','0,1','0,0'], 'P=A·B and Q=¬(P·C). For 000, P=0 and Y=1; for 111, P=1 and Y=0.'),
10:('What function is implemented by the pictured NOR, tied-input NOR, and final inverter network?',
 ['OR','NOR','NOT','AND'], 'The first NOR produces ¬(A+B). The tied-input NOR inverts it to A+B; the final inverter restores ¬(A+B), NOR.'),
11:('Which original voltage-and-diode diagram forward biases the depicted left-to-right diode?',
 ['option 1: −4 V anode, −3 V cathode','option 2: −2 V anode, +2 V cathode','option 3: +3 V anode, +5 V cathode','option 4: 0 V anode, −2 V cathode'], 'Only the fourth diagram has anode at a higher potential than cathode: 0 V > −2 V. In options 1–3 the left anode is lower than the right cathode. Four original ordered circuit figures are retained.'),
13:('How does heating a p–n junction diode affect its electrical behavior?',
 ['only reverse resistance','only forward resistance','neither forward nor reverse resistance','the overall V–I characteristic'], 'Temperature changes carrier generation, minority reverse leakage and the forward diode response, so the overall V–I curve changes.'),
14:('Which Boolean function does the original two-switch resistor–LED circuit implement at output Y?',
 ['AND','OR','NAND','NOR'], 'The 1 positions connect both switch ends to the LED nodes; only when A=B=1 is the LED shunted off. If either switch is at 0, that shunt is open and the LED is on, giving Y=¬(A·B), NAND.'),
15:('For a p-type semiconductor, which pairing of majority carriers and dopant valence is correct?',
 ['electrons and trivalent atoms','holes and trivalent atoms','holes and pentavalent atoms','electrons and pentavalent atoms'], 'Group-III trivalent acceptor dopants produce majority holes in a p-type semiconductor; electrons are the minority carriers.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][7:15]==KEY and sec['candidate_key_cells']==40 and sec['printed_key_pdf_page']==15
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==455 and idx['chapterCounts']['Physics|'+CH]==78
 assert set(CARDS)|set(HELD)==set(range(8,16)) and not (set(CARDS)&set(HELD)) and len(KEY)==len(CODES)==8
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[10];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex2-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-8];ident=f'physics-semiconductor-electronics-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-') and '-option' not in name]
  optfigs=[[figs[f'q11-option{i}']] for i in range(1,5)] if n==11 else [[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex2','sourcePdf':PDF,'sourcePage':11,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.11 · {CODES[n-8]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':11,'publisher_code':CODES[n-8],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE II PDF P.11; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[11],'printed_key_pdf_page':15,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':11,'publisher_code':CODES[n-8],'printed_key':KEY[n-8],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise II p.11: seven reviewed cards, Q12 duplicate held and eight figures; production unverified')
if __name__=='__main__':main()
