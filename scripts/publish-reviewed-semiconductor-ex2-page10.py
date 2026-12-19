#!/usr/bin/env python3
"""One-shot source-reviewed Semiconductor Exercise II PDF p.10 (printed p.216)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'
PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex2z01.json'
REVIEW='pdf-semiconductor-ex2-page10-source-review.json'
MANIFEST='pdf-semiconductor-ex2-page10-chapter-manifest.json'
CH='Semiconductor Electronics'
KEY=[1,4,2,3,2,2,4]
CODES=['SC0152','SC0153','SC0156','SC0157','SC0158','SC0165','SC0167']
# Crop rectangles in PDF points, checked against the rendered p.5 artwork.
BOXES={
 'q01-solar-cell-iv':(132,144,208,214),
 'q03-inverters-nor':(106,629,242,687),
 'q04-square-input-diode':(350,129,519,183),
 'q04-option1':(329,216,410,266),
 'q04-option2':(441,216,521,266),
 'q04-option3':(329,268,410,317),
 'q04-option4':(441,268,521,317),
 'q05-battery-diode':(358,416,488,505),
 'q06-ideal-diode':(354,590,532,610),
 'q07-or-and':(365,680,505,706),
}
HELD={}
CARDS={
1:('For the pictured photovoltaic I–V curve, what do intercepts A and B represent?',
 ['solar cell: A open-circuit voltage, B short-circuit current','solar cell: A open-circuit voltage, B open-circuit current','photodiode: A open-circuit voltage, B open-circuit current','LED: A open-circuit voltage, B short-circuit current'],
 'The graph occupies the power-producing fourth quadrant of a solar cell. At I=0, A is the open-circuit voltage; at V=0, B is the negative-signed short-circuit current in the plotted convention.'),
2:('Which parameters determine the built-in barrier potential of a p–n junction: (a) semiconductor material, (b) doping concentration, (c) temperature?',
 ['(a) and (b) only','(b) only','(b) and (c) only','(a), (b) and (c)'],
 'The equilibrium barrier scales as (kT/q) ln(NₐNᴅ/nᵢ²). Intrinsic carrier density depends on the material and temperature, so all three factors influence it.'),
3:('What gate function does the pictured pair of input inverters followed by a NOR gate implement?',
 ['NAND','AND','NOR','OR'],
 'The network produces ¬(¬A+¬B)=A·B by De Morgan’s law, so it acts as AND.'),
4:('For the depicted ideal diode, load and square-wave input alternating +5 V and −5 V, which original output waveform appears across the load?',
 ['the 10 V positive pulse waveform','the −5 V negative pulse waveform','the 5 V positive pulse waveform','the −10 V negative pulse waveform'],
 'On the positive half-cycle the diode conducts and the load sees +5 V; on the negative half-cycle it blocks and the load falls to 0 V. The third source waveform shows these +5 V pulses; all four original choices are attached in order.'),
5:('In the original forward-biased diode circuit with 3.5 V supply, 0.5 V diode drop and 100 Ω series resistor, what is the current?',
 ['35 mA','30 mA','40 mA','20 mA'],
 'The resistor voltage is 3.5−0.5=3.0 V; I=3.0/100=0.03 A=30 mA.'),
6:('For the original ideal diode between nodes A=+4 V and B=−6 V with a 1 kΩ series resistor, what is the current from A to B?',
 ['0 A','10⁻² A','10⁻¹ A','10⁻³ A'],
 'The diode points from A to B and conducts. The potential difference is 4−(−6)=10 V, so I=10/1000=0.01 A=10⁻² A.'),
7:('For the pictured OR(A,B) followed by AND with C, which input A,B,C makes Y equal to 1?',
 ['0,1,0','1,0,0','1,1,0','1,0,1'],
 'The diagram computes Y=(A+B)·C. Only option 4 makes C=1 and A+B=1. Exercise I Q71 showed the same network with a contradictory printed key and is held; this distinct previous-year question supplies a key consistent with its diagram.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][:7]==KEY and sec['candidate_key_cells']==40 and sec['printed_key_pdf_page']==15
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==454 and idx['chapterCounts']['Physics|'+CH]==71
 assert set(CARDS)|set(HELD)==set(range(1,8)) and not (set(CARDS)&set(HELD)) and len(KEY)==len(CODES)==7
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[9];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex2-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-1];ident=f'physics-semiconductor-electronics-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-') and '-option' not in name]
  optfigs=[[figs[f'q04-option{i}']] for i in range(1,5)] if n==4 else [[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex2','sourcePdf':PDF,'sourcePage':10,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.10 · {CODES[n-1]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':10,'publisher_code':CODES[n-1],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE II PDF P.10; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[10],'printed_key_pdf_page':15,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':10,'publisher_code':CODES[n-1],'printed_key':KEY[n-1],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise II p.10: seven reviewed previous-year cards and ten source figures; production unverified')
if __name__=='__main__':main()
