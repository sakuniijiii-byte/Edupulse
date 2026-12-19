#!/usr/bin/env python3
"""One-shot rendered-print publisher: Properties Exercise I PDF p.4 Q25–32."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data'
PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'
SOLID='Mechanical Properties of Solids'; FLUID='Mechanical Properties of Fluids'
PREFIX='physics-mechanical-properties-of-'
BANKS={SOLID:PREFIX+'solids-allen-pdf-properties-ex1z03.json',FLUID:PREFIX+'fluids-allen-pdf-properties-ex1z01.json'}
REVIEW='pdf-properties-ex1-page4-source-review.json'; MANIFEST='pdf-properties-ex1-page4-chapter-manifest.json'
KEY=[2,3,3,3,4,1,2,4];CODES=['FL0028','FL0029','FL0030','FL0031','FL0032','FL0033','FL0034','FL0035']
BOXES={'q26-vessels':(66,285,275,390),'q28-two-balances':(136,584,235,682),'q29-liquid-interface':(365,100,486,219),'q32-coin-block':(373,580,483,666)}
HELD={}
CARDS={
25:('What work is stored in stretching an initially relaxed wire of length L, area A and Young modulus Y quasistatically by x?',
 ['YAx²/L','YAx²/(2L)','YAL²/x','YAL²/(2x)'],
 'The final tension is YAx/L, so elastic energy is ½×(YAx/L)×x=YAx²/(2L).'),
26:('The original figure shows vessels A and B of equal base area holding water at equal height H, though A contains four times the mass. What is the ratio of base thrusts A:B?',
 ['4:1','2:1','1:1','16:1'],
 'Base pressure is ρgH regardless of vessel shape or total water mass. Equal base areas make thrusts equal.'),
27:('For a stationary cylinder filled to height h with liquid density d, what is the mean gauge pressure along its vertical wall?',
 ['zero','hdg','hdg/2','2hdg'],
 'Hydrostatic gauge pressure rises linearly from zero at the surface to dgh at the bottom, averaging dgh/2.'),
28:('With a 2 kg spring-scale reading for a hanging block and 5 kg pan-scale reading for a liquid-filled beaker, what happens when the block is lowered into the liquid without touching the beaker?',
 ['spring scale exceeds 2 kg','pan scale drops below 5 kg','spring scale drops below 2 kg and pan scale rises above 5 kg','both readings unchanged'],
 'Buoyancy reduces spring tension. By Newton’s third law the block pushes downward on the liquid with equal force, raising the beaker pan reading; source arrangement is attached.'),
29:('A solid ball rests at the interface of two immiscible liquids as in the source figure. Which density ordering is possible?',
 ['ρ₃<ρ₁<ρ₂','ρ₁>ρ₃>ρ₂','ρ₁<ρ₂<ρ₃','ρ₁<ρ₃<ρ₂'],
 'The top layer must be less dense than the bottom layer, and an interface-supported ball must have density between them: ρ₁<ρ₃<ρ₂.'),
30:('A floating boat 3 m by 2 m sinks an extra 1 cm when a person boards. What is the person’s mass in freshwater?',
 ['60 kg','62 kg','72 kg','128 kg'],
 'Extra displaced volume≈3×2×0.01=0.06 m³, with water mass 1000×0.06=60 kg.'),
31:('A block has density 981 kg/m³. What happens when placed in water of density about 1000 kg/m³?',
 ['sinks','floats partly submerged','floats completely submerged','floats entirely above the water'],
 'An object less dense than water floats with submerged fraction ρblock/ρwater≈0.981, leaving a small portion above the surface.'),
32:('A coin initially rests on a floating wooden block in a water vessel, as in the source diagram. The coin then falls into and sinks in the water. How do block immersion depth ℓ and water level h change?',
 ['ℓ decreases, h increases','ℓ increases, h decreases','both increase','both decrease'],
 'Once the coin leaves the block, block immersion falls. The sunk coin displaces its own volume, less than the water volume previously displaced by its weight, so water level also falls.'),
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][24:32]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 assert set(CARDS)==set(range(25,33)) and not HELD
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==499 and idx['chapterCounts']['Physics|'+SOLID]==20 and idx['chapterCounts']['Physics|'+FLUID]==0
 assert all(not (D/name).exists() for name in (*BANKS.values(),REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[3];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex1-'+name+'.png' for name in BOXES}
 rawfig={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in rawfig.items())
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions={SOLID:[],FLUID:[]}; rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  ch=SOLID if n==25 else FLUID;a=KEY[n-25]; ident=f'physics-properties-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')];opts=[[],[],[],[]]
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':ch,
     'source':'allen-pdf-properties','section':'ex1','sourcePdf':PDF,'sourcePage':4,'lockOrder':True,
     'img':imgs,'optionImages':opts,'note':f'Exercise 1 · Q{n} · PDF p.4 · {CODES[n-25]}','pdfReviewComplete':False}
  questions[ch].append(q)
  rows.append({'id':ident,'printed_number':n,'pdf_page':4,'publisher_code':CODES[n-25],'printed_key':a,'chapter':ch,
    'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
    'stem_figures':imgs,'ordered_option_figures':opts,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 audit={'status':'LOCALLY PUBLISHED PROPERTIES OF MATTER EXERCISE I PDF P.4; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[4],'printed_key_pdf_page':11,
  'questions':rows,'held_source_questions':{},'transcription_digest':sha(json.dumps([q for group in questions.values() for q in group],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{n:sha(raw) for n,raw in rawfig.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(BANKS.values()),'chapter_bank_files':BANKS,
  'new_questions':8,'new_ordered_choices':32,'held_questions':[],'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+list(BANKS.values()));idx['chapterCounts']['Physics|'+SOLID]+=1;idx['chapterCounts']['Physics|'+FLUID]+=7
 for ch,name in BANKS.items():
  obj={'sourceId':'allen-pdf-properties','sourceLabel':'ALLEN PDF · Properties of Matter and Fluid Mechanics (Exercise I partial)',
    'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':ch,'subject':'Physics','sourcePdf':PDF,'questions':questions[ch]}
  (D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 for name,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Properties I p.4: one solids and seven fluids cards, four source figures; production unverified')
if __name__=='__main__':main()
