#!/usr/bin/env python3
"""One-shot source-reviewed Semiconductor Exercise II PDF p.12 (printed p.218)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'
PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex2z03.json'
REVIEW='pdf-semiconductor-ex2-page12-source-review.json'
MANIFEST='pdf-semiconductor-ex2-page12-chapter-manifest.json'
CH='Semiconductor Electronics'
KEY=[2,1,3,1,2,4,3,1,3]
CODES=['SC0267','SC0268','SC0270','SC0271','SC0272','SC0273','SC0275','SC0276','SC0277']
# Crop rectangles in PDF points, checked against the rendered p.5 artwork.
BOXES={'q17-led-parallel-switches':(100,192,250,330)}
HELD={
18:'Reverse bias increases depletion width, already published as Exercise I Q48. Hold semantic duplicate.',
20:'The drawn two input inverters followed by NOR yield AND(A,B), matching the previously published Exercise II Q3 circuit. Hold duplicate even though the source presents the answer as four truth tables.',
21:'Determining which of four left-to-right diode potentials forward biases the diode repeats reviewed Exercise II Q11, with changed voltages only. Hold semantic/diagram duplicate.',
22:'NAND as the universal gate was already published as Exercise I Q63. Hold semantic duplicate.',
23:'Group-V phosphorus donor doping creates n-type semiconductor, already the basis of reviewed Exercise I Q12. Hold semantic duplicate.',
24:'At equal majority-carrier density and equal applied electric field, conductivity is greater for the n-type material because electron mobility exceeds hole mobility. But the stem asks to compare total currents without stating equal cross-sectional areas or equivalent sample geometries; I=qnμEA is not determined by density and field alone. Printed key 3 silently assumes matching dimensions. Hold missing geometry.'
}
CARDS={
16:('An LED made from GaAsP has band gap 1.9 eV. Approximately what wavelength of light does it emit?',
 ['10.4×10⁻²⁶ m','654 nm','654 Å','654×10⁻¹¹ m'],
 'The emitted photon energy is approximately the gap: λ≈1240 eV·nm / 1.9 eV≈653 nm, rounded to the keyed 654 nm.'),
17:('What Boolean function is implemented by the pictured two parallel switches A/B shunting an LED?',
 ['NOR','AND','OR','NAND'],
 'Switches in the 1 positions individually connect the LED supply node to ground through the parallel shunt, turning the LED off whenever A or B is 1. Only A=B=0 leaves it lit: Y=¬(A+B), NOR. The original switch/LED figure is attached.'),
19:('Which materials typically have a negative temperature coefficient of resistance?',
 ['insulators and semiconductors','metals','insulators only','semiconductors only'],
 'For typical insulating and semiconductor solids, thermally activated carrier generation raises conductivity as temperature rises, lowering resistance; ordinary metals instead have a positive coefficient in this regime.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][15:24]==KEY and sec['candidate_key_cells']==40 and sec['printed_key_pdf_page']==15
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==456 and idx['chapterCounts']['Physics|'+CH]==85
 assert set(CARDS)|set(HELD)==set(range(16,25)) and not (set(CARDS)&set(HELD)) and len(KEY)==len(CODES)==9
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[11];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex2-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-16];ident=f'physics-semiconductor-electronics-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-') and '-option' not in name]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex2','sourcePdf':PDF,'sourcePage':12,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.12 · {CODES[n-16]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':12,'publisher_code':CODES[n-16],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE II PDF P.12; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[12],'printed_key_pdf_page':15,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':12,'publisher_code':CODES[n-16],'printed_key':KEY[n-16],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise II p.12: three reviewed cards, six holds and one source circuit; production unverified')
if __name__=='__main__':main()
