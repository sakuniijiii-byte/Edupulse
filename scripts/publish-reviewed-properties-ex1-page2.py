#!/usr/bin/env python3
"""One-shot rendered-print review: Properties of Matter Exercise I PDF p.2 (Q1–10)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Mechanical Properties of Solids'
PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'; PREFIX='physics-mechanical-properties-of-solids-allen-pdf-properties-ex1z01'
BANK=PREFIX+'.json'; REVIEW='pdf-properties-ex1-page2-source-review.json'; MANIFEST='pdf-properties-ex1-page2-chapter-manifest.json'
KEY=[4,2,3,1,1,3,1,2,1,4]; CODES=['FL0001','FL0002','FL0003','FL0004','FL0005','FL0006','FL0007','FL0008','FL0009','FL0010']
BOXES={'q04-load-extension':(184,645,271,724)}
HELD={5:'Young’s modulus does not monotonically depend on density across arbitrary materials. The printed key (1) asserts it necessarily increases as density increases, which is not a physical law; hold unsupported correlation.'}
CARDS={
1:('The lower face of a cube is fixed and a force acts on its upper face at 30° to that face. Which changes can result?',
 ['shape only','size only','volume only','both shape and size'],
 'The applied force has both tangential and normal components, producing shear and normal strain; shape and size can change.'),
2:('A uniform vertical wire of length L has weight W and carries a load W₁ at its lower end. What is the tensile stress at height L/4 above the lower end if cross-section is s?',
 ['W₁/s','(W₁+W/4)/s','(W₁+3W/4)/s','(W₁+W)/4'],
 'The cross-section supports the load plus the weight of the bottom L/4 of uniform wire: W₁+W/4, divided by area s.'),
3:('Steel has breaking stress 6×10⁶ N/m² and density 8×10³ kg/m³. With g=10 m/s², what is the maximum self-supported vertical wire length?',
 ['140 m','120 m','75 m','200 m'],
 'Maximum top stress from own weight is ρgL. Thus L=6×10⁶/(8×10³×10)=75 m.'),
4:('Equal-dimension wires A and B have the source load-versus-extension graph attached. How do their Young moduli compare?',
 ['YA>YB','YA<YB','YA=YB','YB=2YA'],
 'For equal geometry, load/extension slope is AY/L. The source graph shows A’s slope steeper than B’s; YA>YB.'),
6:('A fixed volume V of iron is drawn into wires of differing length ℓ. For constant force F and Young modulus Y, how does extension scale with ℓ?',
 ['1/ℓ²','1/ℓ','ℓ²','ℓ'],
 'A=V/ℓ and Δℓ=Fℓ/(AY)=Fℓ²/(VY), so extension is proportional to ℓ².'),
7:('A uniform wire extends by ℓ mm under a hanging load W. If it is draped over a pulley with equal loads W at both free ends, what is its total extension?',
 ['ℓ','2ℓ','zero','ℓ/2'],
 'Tension along each half remains W, so total extension F L/(AY) remains ℓ; equal opposite loads do not cancel tension.'),
8:('A rubber string 8 cm long has density 1.5 kg/m³ and Young modulus 5×10⁸ N/m². What is its extension under its own weight with g≈10 m/s²?',
 ['9.6×10⁻⁵ m','9.6×10⁻¹¹ m','9.6×10⁻³ m','9.6 m'],
 'For a uniform hanging string ΔL=ρgL²/(2Y)=1.5×10×0.08²/(10⁹)=9.6×10⁻¹¹ m.'),
9:('A ball at 200 m depth in water contracts in volume by 0.1%. What approximate bulk modulus does this imply? Use ρwater≈10³ kg/m³ and g≈9.8 m/s².',
 ['19.6×10⁸ N/m²','19.6×10⁻¹⁰ N/m²','19.6×10¹⁰ N/m²','19.6×10⁻⁸ N/m²'],
 'Extra hydrostatic pressure ρgh=1.96×10⁶ Pa. Fractional compression=0.001, so B≈1.96×10⁹ Pa=19.6×10⁸ Pa.'),
10:('Pressure rises from 1.01×10⁵ Pa to 1.165×10⁵ Pa while volume decreases by 10%. What is bulk modulus?',
 ['204.8×10⁵ Pa','102.4×10⁵ Pa','51.2×10⁵ Pa','1.55×10⁵ Pa'],
 'Pressure change is 1.55×10⁴ Pa. Dividing by volume-strain magnitude 0.10 gives 1.55×10⁵ Pa.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][:10]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==497 and idx['chapterCounts']['Physics|'+CH]==0
 assert set(CARDS)|set(HELD)==set(range(1,11)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[1];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-mechanical-properties-of-solids-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-1];ident=f'physics-properties-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-properties','section':'ex1','sourcePdf':PDF,'sourcePage':2,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.2 · {CODES[n-1]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':2,'publisher_code':CODES[n-1],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-properties','sourceLabel':'ALLEN PDF · Properties of Matter and Fluid Mechanics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED PROPERTIES OF MATTER EXERCISE I PDF P.2; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[2],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':2,'publisher_code':CODES[n-1],'printed_key':KEY[n-1],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Properties of Matter Exercise I p.2: nine reviewed elasticity cards, one source graph, one false-correlation hold; production unverified')
if __name__=='__main__':main()
