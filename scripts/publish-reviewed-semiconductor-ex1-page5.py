#!/usr/bin/env python3
"""One-shot source-reviewed Semiconductor Exercise I PDF p.5 (printed p.211)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'
PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex1z04.json'
REVIEW='pdf-semiconductor-ex1-page5-source-review.json'
MANIFEST='pdf-semiconductor-ex1-page5-chapter-manifest.json'
CH='Semiconductor Electronics'
KEY=[1,2,1,2,3,3,1,2,4,2]
CODES=['SC0031','SC0032','SC0033','SC0034','SC0035','SC0133','SC0037','SC0038','SC0039','SC0040']
# Crop rectangles in PDF points, checked against the rendered p.5 artwork.
BOXES={
 'q37-series-diode':(98,645,284,725),
 'q38-four-biased-diodes':(329,107,466,291),
 'q39-diode-divider':(345,364,510,437),
 'q40-diode-two-potentials':(346,505,508,532),
 'q42-diode-network':(349,649,506,720),
}
CARDS={
33:('Which way does conventional minority-carrier current flow across a p–n junction?',
 ['from n side to p side','from p side to n side','n to p under forward bias, reversed under reverse bias','p to n under forward bias, reversed under reverse bias'],
 'Minority holes on the n side drift toward p, and minority electrons on the p side drift toward n; electron charge reverses their contribution to conventional current. Both give n-to-p conventional current, irrespective of bias direction.'),
34:('Which way does conventional majority-carrier diffusion current flow across a p–n junction?',
 ['from n side to p side','from p side to n side','n to p under forward bias, reversed under reverse bias','p to n under forward bias, reversed under reverse bias'],
 'Majority holes diffuse p to n and majority electrons diffuse n to p, with electron charge reversing conventional current. Both contributions flow p to n.'),
35:('Under which bias does the diffusion current exceed the drift current in a p–n junction?',
 ['forward bias','reverse bias','zero bias','never'],
 'At equilibrium they balance; forward bias lowers the barrier and raises majority-carrier diffusion current, making it greater than minority drift current.'),
36:('Under which bias is the net flow of minority holes from the n region toward the p region?',
 ['forward bias','reverse bias','zero bias','both forward and reverse bias'],
 'A reverse-biased junction sweeps minority holes from the n region across the depletion layer toward the p region; diffusion in the opposite direction is suppressed.'),
37:('The pictured 2 V battery forward-biases a diode with constant 0.5 V drop. What series resistance gives a 5 mA operating current?',
 ['3 kΩ','300 kΩ','300 Ω','200 kΩ'],
 'The diagram places the diode in series with R. The resistor takes 2−0.5=1.5 V at 0.005 A, so R=1.5/0.005=300 Ω.'),
38:('In the four original circuits (a)–(d), which diodes are forward biased?',
 ['(a), (b) and (d)','(c) only','(a) and (c)','(b) and (d)'],
 'In (a), right anode at +10 V exceeds left cathode at +5 V; in (c), right anode at −5 V exceeds left cathode at −12 V. In (b) and (d), anode is lower than cathode. Thus only (a) and (c) conduct.'),
39:('For the ideal diode and 30 V supply in the original circuit, what is V_AB?',
 ['10 V','20 V','30 V','none of these'],
 'The ideal diode conducts from node A into the right 10 Ω branch. That branch parallels the A–B 10 Ω resistor (5 Ω equivalent); the upper 10 Ω is in series. Thus V_AB=30×5/(10+5)=10 V.'),
40:('With the shown ideal diode between the 3 V and 1 V terminals and a 100 Ω series resistor, what is diode current?',
 ['200 mA','20 mA','2 mA','zero'],
 'The diode points from the 3 V terminal toward 1 V and is forward biased. Its ideal drop is zero, giving (3−1)/100=0.02 A=20 mA.'),
41:('About how large is the resistance of a reverse-biased p–n junction diode?',
 ['1 Ω','10² Ω','10³ Ω','10⁶ Ω'],
 'In reverse bias only a very small leakage current flows, so the junction has a large effective resistance; the printed order-of-magnitude choice is 10⁶ Ω.'),
42:('In the original ideal-diode 5 V network, what is the indicated current I?',
 ['5/40 A','5/50 A','5/10 A','5/20 A'],
 'The upper diode blocks the attempted left-to-right current. The middle diode conducts, leaving bottom 20 Ω and middle 30 Ω in the 5 V loop. Therefore I=5/(20+30)=5/50 A.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][32:42]==KEY and sec['candidate_key_cells']==87 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==449 and idx['chapterCounts']['Physics|'+CH]==25
 assert list(CARDS)==list(range(33,43)) and len(KEY)==len(CODES)==10
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[4];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-33];ident=f'physics-semiconductor-electronics-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex1','sourcePdf':PDF,'sourcePage':5,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.5 · {CODES[n-33]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':5,'publisher_code':CODES[n-33],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE I PDF P.5; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[5],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':[],
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise I p.5: ten reviewed cards, five source diagrams; production unverified')
if __name__=='__main__':main()
