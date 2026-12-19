#!/usr/bin/env python3
"""One-shot source-reviewed Semiconductor Exercise II PDF p.15 (printed p.221)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'
PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex2z06.json'
REVIEW='pdf-semiconductor-ex2-page15-source-review.json'
MANIFEST='pdf-semiconductor-ex2-page15-chapter-manifest.json'
CH='Semiconductor Electronics'
KEY=[4,2,1,4,4]
CODES=['SC0292','SC0293','SC0294','SC0295','SC0296']
# Crop rectangles in PDF points, checked against the rendered p.5 artwork.
BOXES={
 'q38-inverters-nand':(102,477,244,538),
 'q38-option1':(88,549,139,626),
 'q38-option2':(204,549,255,626),
 'q38-option3':(330,74,409,141),
 'q38-option4':(448,74,525,141),
}
HELD={
36:'Both printed statements are already reviewed elsewhere: photovoltaic conversion in Exercise II Q1 and reverse-breakdown Zener regulation in Exercise II Q25/Exercise I Q58. Hold combined semantic duplicate.',
39:'Two input inverters feeding NOR implement AND, exactly the previously published Exercise II Q3 network; the pictorial answer format does not make this a distinct concept. Hold diagram duplicate.'
}
CARDS={
37:('In a center-tapped two-diode full-wave rectifier containing a capacitor and load, which component removes AC ripple from the output?',
 ['the p–n junction diodes','the capacitor','the load resistor','the center-tapped transformer'],
 'The capacitor stores charge near waveform peaks and discharges between them, smoothing the pulsating rectified DC. The diodes rectify and the transformer supplies AC; neither alone removes ripple.'),
38:('Which original truth table matches the pictured two input inverters feeding a NAND gate?',
 ['Y for 00,01,10,11: 0,1,1,1','Y for 00,01,10,11: 1,0,1,0','Y for 00,01,10,11: 0,0,0,1','Y for 00,01,10,11: 1,1,1,0'],
 'The output is ¬(¬A·¬B)=A+B, OR, giving 0,1,1,1 in the printed 00/01/10/11 row order. The four source truth tables, including two continued at the top of the opposite column, are attached in position order.'),
40:('Which listed element doped into germanium yields a p-type semiconductor?',
 ['antimony','phosphorus','arsenic','boron'],
 'Boron is trivalent (group III), an acceptor in tetravalent germanium that creates majority holes. Antimony, phosphorus and arsenic are group-V donors and produce n-type material.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][35:40]==KEY and sec['candidate_key_cells']==40 and sec['printed_key_pdf_page']==15
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==459 and idx['chapterCounts']['Physics|'+CH]==96
 assert set(CARDS)|set(HELD)==set(range(36,41)) and not (set(CARDS)&set(HELD)) and len(KEY)==len(CODES)==5
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[14];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex2-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-36];ident=f'physics-semiconductor-electronics-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-') and '-option' not in name]
  optfigs=[[figs[f'q38-option{i}']] for i in range(1,5)] if n==38 else [[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex2','sourcePdf':PDF,'sourcePage':15,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.15 · {CODES[n-36]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':15,'publisher_code':CODES[n-36],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE II PDF P.15; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[15],'printed_key_pdf_page':15,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':15,'publisher_code':CODES[n-36],'printed_key':KEY[n-36],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise II p.15: three reviewed cards, two duplicates held and five figures; production unverified')
if __name__=='__main__':main()
