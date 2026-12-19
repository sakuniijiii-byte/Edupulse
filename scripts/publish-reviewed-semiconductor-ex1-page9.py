#!/usr/bin/env python3
"""One-shot source-reviewed Semiconductor Exercise I PDF p.9 (printed p.215)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'
PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex1z08.json'
REVIEW='pdf-semiconductor-ex1-page9-source-review.json'
MANIFEST='pdf-semiconductor-ex1-page9-chapter-manifest.json'
CH='Semiconductor Electronics'
KEY=[1,2,4,2,3,2,3,1,4,2]
CODES=['SC0101','SC0102','SC0103','SC0104','SC0105','SC0106','SC0107','SC0108','SC0109','SC0110']
# Crop rectangles in PDF points, checked against the rendered p.5 artwork.
BOXES={
 'q78-network':(103,99,234,134),
 'q78-option1':(91,140,144,199),
 'q78-option2':(204,140,258,199),
 'q78-option3':(91,208,144,267),
 'q78-option4':(204,208,258,267),
 'q79-boolean-source':(72,281,266,328),
 'q82-gate-symbols':(329,100,552,180),
}
HELD={
83:'NOR output high only when both inputs are low is already reviewed and published in Exercise I Q68; hold semantic duplicate.',
86:'The universal gate among NOT, OR, AND and NAND is NAND, already reviewed and published in Exercise I Q63; hold semantic duplicate.',
87:'The source diagram is NAND followed by tied-input NAND (an inverter), so it gives AND, already published as Exercise I Q66 NAND followed by NOT; hold semantic duplicate.'
}
CARDS={
78:('Which of the four original truth tables matches the pictured AND-then-OR network with A and complemented B?',
 ['Y for 00,01,10,11: 0,0,1,1','Y for 00,01,10,11: 0,0,0,1','Y for 00,01,10,11: 1,1,1,0','Y for 00,01,10,11: 0,1,1,0'],
 'The OR receives A directly and A·¬B from the AND. By absorption Y=A+A·¬B=A, yielding the first original truth table, 0,0,1,1 in printed input-row order. The four source tables are attached by option position.'),
79:('In Boolean algebra, what is equivalent to ¬A·¬B?',
 ['A+B','¬(A+B)','A·B','¬A·¬B'],
 'De Morgan’s law gives ¬A·¬B=¬(A+B), the second printed position. Source crop retains the original complement bars on stem and options.'),
80:('How many two-input NOR gates are needed to construct a two-input NAND gate using only NOR gates?',
 ['one','three','two','four'],
 'Two tied-input NORs produce ¬A and ¬B, a third NOR combines these into A·B, and a fourth tied-input NOR inverts A·B to NAND. Four are required in this standard two-input NOR-only construction.'),
81:('How many two-input NAND gates are needed to construct a two-input AND gate using only NAND gates?',
 ['three','two','one','four'],
 'The first NAND makes ¬(A·B), and a second NAND with both inputs tied to this output inverts it, yielding A·B. Thus two.'),
82:('Which of the original gates (a)–(d), with their shown 1/0 inputs, have output 1?',
 ['(a) and (b)','(b) and (c)','(c) and (d)','(a) and (d)'],
 'The original figure shows (a) NOR(1,1)=0, (b) NOR(0,1)=0, (c) NAND(0,1)=1 and (d) XNOR(0,0)=1. Thus only (c) and (d).'),
84:('Logic gates are the building blocks of which kind of system?',
 ['abacus system','analog system','digital system','none of these'],
 'Gates implement Boolean operations on binary states, forming the elementary components of digital circuits.'),
85:('What is Boolean algebra fundamentally based on?',
 ['logic','truth alone','numbers alone','symbols alone'],
 'Boolean algebra formalizes logical operations and relationships between true/false variables.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][77:87]==KEY and sec['candidate_key_cells']==87 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==453 and idx['chapterCounts']['Physics|'+CH]==64
 assert set(CARDS)|set(HELD)==set(range(78,88)) and not (set(CARDS)&set(HELD)) and len(KEY)==len(CODES)==10
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[8];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-78];ident=f'physics-semiconductor-electronics-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n}-') and '-option' not in name]
  optfigs=[[figs[f'q78-option{i}']] for i in range(1,5)] if n==78 else [[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex1','sourcePdf':PDF,'sourcePage':9,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.9 · {CODES[n-78]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':9,'publisher_code':CODES[n-78],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE I PDF P.9; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[9],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':9,'publisher_code':CODES[n-78],'printed_key':KEY[n-78],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise I p.9: seven reviewed cards, three duplicate holds, seven source figures; production unverified')
if __name__=='__main__':main()
