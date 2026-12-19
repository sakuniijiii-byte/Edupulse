#!/usr/bin/env python3
"""One-shot rendered-print review: Properties of Matter Exercise I PDF p.7 (Q58–69)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Mechanical Properties of Fluids'
PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'; PREFIX='physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z04'
BANK=PREFIX+'.json'; REVIEW='pdf-properties-ex1-page7-source-review.json'; MANIFEST='pdf-properties-ex1-page7-chapter-manifest.json'
KEY=[1,3,1,3,4,2,2,3,1,1,1,2]; CODES=['FL0061','FL0062','FL0063','FL0064','FL0065','FL0066','FL0067','FL0068','FL0069','FL0070','FL0071','FL0072']
BOXES={'q67-film-slider':(399,417,453,486)}
HELD={
60:'The stem only gives the “speed” of two differently sized balls in a viscous liquid, not their terminal speeds or the time/force conditions. The keyed quarter-speed invokes Stokes terminal v∝r² without that premise; hold.',
64:'For a sphere of mass M and radius R in a viscous fluid, terminal speed is proportional to [M−(4π/3)ρfluid R³]/R. Keyed M/R neglects buoyancy without specifying negligible displaced-fluid mass. Hold unsupported simplification.'
}
CARDS={
58:('Two identical falling drops each have terminal speed 5 cm/s. On coalescing, what is their new terminal speed under Stokes drag?',
 ['4^(1/3)×5 cm/s','4^(1/3) cm/s','5^(1/3)×4 cm/s','4^(2/3)×5 cm/s'],
 'Volume doubles, so radius grows 2^(1/3). Terminal speed scales as radius squared, giving 2^(2/3)×5=4^(1/3)×5 cm/s.'),
59:('Same-sized gold and silver spheres fall in a liquid. Given densities 19.5, 10.5 and liquid 1.5 in the same units, what is silver terminal speed if gold terminal speed is 0.2 m/s?',
 ['0.4 m/s','0.133 m/s','0.1 m/s','0.2 m/s'],
 'Stokes terminal speed at fixed radius scales with density contrast. Ratio silver/gold=(10.5−1.5)/(19.5−1.5)=1/2; speed=0.1 m/s.'),
61:('What limits the speed of a raindrop falling through air?',
 ['surface tension','air buoyancy alone','viscous force of air','air current'],
 'As speed rises, aerodynamic drag grows until it balances net downward force, yielding terminal speed.'),
62:('Poise is a unit of which property?',
 ['pressure','friction','surface tension','dynamic viscosity'],
 'One poise is the CGS dynamic-viscosity unit, one g/(cm·s).'),
63:('Two raindrops have radii in the ratio 1:2. In the Stokes terminal regime, what is their terminal-speed ratio?',
 ['4:1','1:4','2:1','1:2'],
 'Stokes terminal speed v∝r² at equal density contrast, so 1²:2²=1:4.'),
65:('A water drop of radius 0.0015 mm falls through air of viscosity 2.0×10⁻⁵ kg/(m·s). With water density 10³ kg/m³ and g=10 m/s², what is its Stokes terminal speed?',
 ['1.0×10⁻⁴ m/s','2.0×10⁻⁴ m/s','2.5×10⁻⁴ m/s','5.0×10⁻⁴ m/s'],
 'Convert radius to 1.5×10⁻⁶ m. Neglect air density: v=2ρgr²/(9η)=2.5×10⁻⁴ m/s.'),
66:('Why can small spiders and insects move across a water surface without immediately sinking?',
 ['surface tension provides an effective supported surface','they have low weight alone','they swim','buoyancy alone always supports them'],
 'Surface tension along the contact line supplies an upward component supporting their weight.'),
67:('A film spans a U-wire and light 30 cm slider supporting 1.5×10⁻² N weight, as in the source sketch. What is film surface tension?',
 ['0.025 N/m','0.0125 N/m','0.1 N/m','0.05 N/m'],
 'A thin film has two free surfaces, so supporting force=2Tℓ. Thus T=0.015/(2×0.30)=0.025 N/m.'),
68:('A liquid drop of diameter D breaks into 27 equal smaller drops. With surface tension T, what is the increase in surface energy?',
 ['2πTD²','4πTD²','πTD²','none of these'],
 'Each smaller radius is original r/3. Final total area=3 original area, so ΔA=2×4πr²=2πD²; energy increase=TΔA.'),
69:('Compare excess pressure p₁ in a single-interface air bubble just beneath water surface with p₂ in a same-radius liquid drop just outside it.',
 ['p₁=2p₂','p₁=p₂','p₂=2p₁','p₂=0 but p₁≠0'],
 'Both have one curved liquid-air interface and Laplace excess pressure 2T/r, unlike a two-surface soap bubble.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][57:69]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==503 and idx['chapterCounts']['Physics|'+CH]==26
 assert set(CARDS)|set(HELD)==set(range(58,70)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[6];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-58];ident=f'physics-properties-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-properties','section':'ex1','sourcePdf':PDF,'sourcePage':7,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.7 · {CODES[n-58]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':7,'publisher_code':CODES[n-58],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-properties','sourceLabel':'ALLEN PDF · Properties of Matter and Fluid Mechanics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED PROPERTIES OF MATTER EXERCISE I PDF P.7; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[7],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':7,'publisher_code':CODES[n-58],'printed_key':KEY[n-58],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Properties of Matter Exercise I p.7: ten reviewed viscosity/surface-tension cards, one figure and two holds; production unverified')
if __name__=='__main__':main()
