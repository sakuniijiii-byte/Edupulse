#!/usr/bin/env python3
"""One-shot source-reviewed Semiconductor Exercise III PDF p.18 (printed p.224)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'
PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex3z03.json'
REVIEW='pdf-semiconductor-ex3-page18-source-review.json'
MANIFEST='pdf-semiconductor-ex3-page18-chapter-manifest.json'
CH='Semiconductor Electronics'
KEY=[2,4,1,3,4,3,4,2,2]
CODES=['SC0224','SC0121','SC0124','SC0226','SC0227','SC0228','SC0229','SC0230','SC0231']
# Crop rectangles in PDF points, checked against the rendered p.5 artwork.
BOXES={
 'q16-option1':(76,88,225,136),
 'q16-option2':(76,139,225,182),
 'q16-option3':(76,185,225,238),
 'q20-nand-truth-table':(195,677,254,738),
 'q22-tied-nand-nor':(349,213,515,260),
 'q22-option1':(345,260,405,317),
 'q22-option2':(458,260,519,317),
 'q22-option3':(345,320,405,379),
 'q22-option4':(458,320,519,379),
}
HELD={
19:'The pictured two input inverters feeding NOR implement AND(A,B), the same diagram and answer already published as Exercise II Q3. Hold semantic/diagram duplicate.',
21:'Two input NOT gates followed by NAND implement OR(A,B), already published from the same network and four source truth-table choices in Exercise II Q38. Hold duplicate.',
23:'The printed 00→0, 01→1, 10→1, 11→0 truth table is XOR, already published as Exercise I Q60 and circuit Q77. Hold duplicate.',
24:'The tied-input NORs invert A and B before a final NOR, yielding AND by De Morgan, the same function/construction as the reviewed tied-input NANDs into NOR on this page Q22. Hold semantic circuit duplicate.'
}
CARDS={
16:('Which of the three original transformer-and-diode circuits does not provide any rectified load current?',
 ['first original two-diode circuit','second original two-diode circuit','third center-tapped circuit','none of these'],
 'In the second drawing the two diodes point in the same direction around a single closed secondary-load loop: either traversal of the loop makes one reverse-biased, so neither half-cycle can carry load current. The first circuit has opposite-facing diodes and the third has a center tap. Original three diagrams attached in order; fourth choice is text only.'),
17:('A photodiode material has band gap 2.0 eV. What is the minimum photon frequency for band-gap absorption?',
 ['1×10¹⁴ Hz','20×10¹⁴ Hz','10×10¹⁴ Hz','5×10¹⁴ Hz'],
 'At the threshold hν=Eg; 2.0 eV=3.2×10⁻¹⁹ J and h≈6.63×10⁻³⁴ J·s, giving ν≈4.83×10¹⁴ Hz, nearest 5×10¹⁴ Hz.'),
18:('A photodiode with band gap 2.5 eV can detect which listed radiation wavelength?',
 ['4000 Å','6000 Å','4000 nm','6000 nm'],
 'Its longest band-gap-exciting wavelength is 1240/2.5≈496 nm≈4960 Å. Of the options only 4000 Å (400 nm) is shorter and has enough photon energy.'),
20:('Which gate matches the pictured truth table, printed in 11,01,10,00 order with outputs 0,1,1,1?',
 ['NOT','OR','XOR','NAND'],
 'Only simultaneous high inputs (11) produce low output, while 00,01 and 10 produce high output. This is NAND. The source row order and values are retained in the attached original table.'),
22:('Which original truth table matches the pictured two tied-input NAND gates feeding a NOR gate?',
 ['00,01,10,11 outputs 0,1,1,0','00,01,10,11 outputs 0,1,1,1','00,01,10,11 outputs 1,1,1,0','00,01,10,11 outputs 0,0,0,1'],
 'Each tied-input NAND inverts one input, yielding ¬A and ¬B; NOR of these gives ¬(¬A+¬B)=A·B. Thus output 0,0,0,1, the fourth original source table. Circuit and all four choices attached.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][15:24]==KEY and sec['candidate_key_cells']==30 and sec['printed_key_pdf_page']==19
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==462 and idx['chapterCounts']['Physics|'+CH]==111
 assert set(CARDS)|set(HELD)==set(range(16,25)) and not (set(CARDS)&set(HELD)) and len(KEY)==len(CODES)==9
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[17];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex3-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-16];ident=f'physics-semiconductor-electronics-pdf-ex3-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-') and '-option' not in name]
  optfigs=([[figs[f'q16-option{i}']] for i in range(1,4)]+[[]]) if n==16 else ([[figs[f'q22-option{i}']] for i in range(1,5)] if n==22 else [[],[],[],[]])
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex3','sourcePdf':PDF,'sourcePage':18,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.18 · {CODES[n-16]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':18,'publisher_code':CODES[n-16],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise III partial)','exercise':'ex3',
  'exerciseLabel':'Exercise 3 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE III PDF P.18; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[18],'printed_key_pdf_page':19,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':18,'publisher_code':CODES[n-16],'printed_key':KEY[n-16],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise III p.18: five reviewed cards, four duplicate holds and nine source figures; production unverified')
if __name__=='__main__':main()
