#!/usr/bin/env python3
"""One-shot source-reviewed Semiconductor Exercise II PDF p.14 (printed p.220)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'
PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex2z05.json'
REVIEW='pdf-semiconductor-ex2-page14-source-review.json'
MANIFEST='pdf-semiconductor-ex2-page14-chapter-manifest.json'
CH='Semiconductor Electronics'
KEY=[2,2,4,4,3,1]
CODES=['SC0284','SC0285','SC0287','SC0288','SC0289','SC0290']
# Crop rectangles in PDF points, checked against the rendered p.5 artwork.
BOXES={
 'q31-nand-network':(73,157,274,230),
 'q31-option1':(87,244,135,315),
 'q31-option2':(204,244,253,315),
 'q31-option3':(87,320,135,394),
 'q31-option4':(204,320,253,394),
 'q33-bridge-switch':(75,550,283,627),
 'q33-option1':(92,675,280,747),
 'q33-option2':(331,74,543,142),
 'q33-option3':(331,144,543,219),
 'q33-option4':(331,220,543,300),
 'q35-led-or':(327,464,514,608),
}
HELD={32:'The pictured NOR(A,B) followed by tied-input NOR gives OR, the same reviewed NOR-plus-inverter circuit already published as Exercise I Q73. Hold semantic/circuit duplicate.'}
CARDS={
30:('For a half-wave rectifier driven by 60 Hz AC, what is the output-pulse repetition frequency?',
 ['30 Hz','60 Hz','120 Hz','zero'],
 'A half-wave rectifier passes one pulse per input cycle, so the rectified output repeats at the original 60 Hz frequency. This contrasts with the doubled frequency of a full-wave rectifier.'),
31:('Which of the four original truth tables matches the pictured inverter, two NAND gates and final AND gate?',
 ['C for 00,01,10,11: 1,0,0,1','C for 00,01,10,11: 1,0,1,0','C for 00,01,10,11: 0,1,0,1','C for 00,01,10,11: 0,1,1,0'],
 'The crossed wire is not joined. The upper NAND is ¬(AB), lower NAND is ¬(¬A·B). Their AND gives ¬(AB)·¬(¬A·B)=¬B. Therefore the output sequence is 1,0,1,0 in print row order: option 2. Four source tables attached by position.'),
33:('When switch S closes in the pictured transformer-fed bridge/diode network, what original output-voltage pattern appears across the load?',
 ['alternating positive and negative lobes','positive ripple with nonzero valleys','positive lobes on every half cycle','positive lobes on alternating half cycles with zero between'],
 'With S open the four-diode bridge gives full-wave rectification; closing S adds the side diode path and suppresses one half cycle of load conduction, leaving half-wave positive pulses separated by zero intervals. The fourth source trace matches.'),
34:('Which statement is incorrect about a Zener diode?',
 ['breakdown voltage stays approximately constant','designed for reverse-bias operation','its depletion region is very wide','its p and n sides are heavily doped'],
 'Heavy doping makes the Zener junction depletion layer narrow rather than very wide. Its reverse-breakdown voltage remains approximately constant over its specified operating-current range.'),
35:('What logic function does the pictured +6 V LED with two parallel open/closed switches implement when glow=1?',
 ['OR','NOR','AND','NAND'],
 'Either switch closed (input 1) completes a path from +6 V through the LED to ground, lighting it. Both open (00) leaves the LED dark. Thus Y=A+B, OR. Unlike the previously reviewed LED-shunt circuit, here the LED is upstream of the parallel switches.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][29:35]==KEY and sec['candidate_key_cells']==40 and sec['printed_key_pdf_page']==15
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==458 and idx['chapterCounts']['Physics|'+CH]==91
 assert set(CARDS)|set(HELD)==set(range(30,36)) and not (set(CARDS)&set(HELD)) and len(KEY)==len(CODES)==6
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[13];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex2-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-30];ident=f'physics-semiconductor-electronics-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-') and '-option' not in name]
  optfigs=[[figs[f'q{n}-option{i}']] for i in range(1,5)] if n in (31,33) else [[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex2','sourcePdf':PDF,'sourcePage':14,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.14 · {CODES[n-30]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':14,'publisher_code':CODES[n-30],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE II PDF P.14; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[14],'printed_key_pdf_page':15,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':14,'publisher_code':CODES[n-30],'printed_key':KEY[n-30],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise II p.14: five reviewed cards, Q32 duplicate held and eleven figures; production unverified')
if __name__=='__main__':main()
