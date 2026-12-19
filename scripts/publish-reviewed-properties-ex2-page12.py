#!/usr/bin/env python3
"""One-shot rendered-print publisher: Properties Exercise II PDF p.12 Q1–9."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data'
PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'
SOLID='Mechanical Properties of Solids'; FLUID='Mechanical Properties of Fluids'
PREFIX='physics-mechanical-properties-of-'
BANKS={SOLID:PREFIX+'solids-allen-pdf-properties-ex2z01.json',FLUID:PREFIX+'fluids-allen-pdf-properties-ex2z01.json'}
REVIEW='pdf-properties-ex2-page12-source-review.json'; MANIFEST='pdf-properties-ex2-page12-chapter-manifest.json'
KEY=[2,3,2,2,3,3,3,2,4];CODES=['FL0119','FL0120','FL0121','FL0122','FL0123','FL0124','FL0125','WE0089','FL0129']
BOXES={}
HELD={
1:'Fixed-volume wire Δℓ∝ℓ² under constant force, with a straight-line Δℓ-versus-ℓ² graph, repeats published Exercise I Q6’s same relation. Hold semantic duplicate.',
5:'Spray pump with tube radius R and n holes radius r gives vR²/(nr²), already published as Exercise I Q44. Hold direct duplicate.',
9:'Given a vertical cylinder with length pL in denser liquid, the remaining length may be partly above the top liquid. Keyed ρ[1+(n−1)p] requires *all* of remaining (1−p)L to be submerged in the lighter liquid, which the source does not specify. Hold ambiguous immersion state.'
}
CARDS={
2:('Many equal liquid drops of radius r merge into one drop of radius R and total volume V. Which surface-energy change is correct for tension T?',
 ['4VT(1/r−1/R) released','3VT(1/r+1/R) absorbed','3VT(1/r−1/R) released','no energy change'],
 'Initial total area=3V/r and final area=3V/R. Surface energy released=TΔA=3VT(1/r−1/R).'),
3:('At ocean depth 2700 m, water compressibility is 45.4×10⁻¹¹ Pa⁻¹ and density 10³ kg/m³. What is approximate fractional compression (g≈10 m/s²)?',
 ['1.0×10⁻²','1.2×10⁻²','1.4×10⁻²','0.8×10⁻²'],
 'ΔV/V≈βρgh=45.4×10⁻¹¹×10³×10×2700≈0.0123, closest 1.2×10⁻².'),
4:('A 40 m/s wind blows over a 250 m² roof while indoor pressure remains atmospheric. For air density 1.2 kg/m³, what idealized force acts on the roof?',
 ['4.8×10⁵ N upward','2.4×10⁵ N upward','2.4×10⁵ N downward','4.8×10⁵ N downward'],
 'Ideal Bernoulli exterior pressure drop=½ρv²=960 Pa. Indoor excess raises roof by ΔpA=960×250=2.4×10⁵ N.'),
6:('Steel Young modulus is twice brass’s. Two wires have equal length and area, one of each material. What steel:brass load ratio gives equal extension?',
 ['1:1','1:2','2:1','4:1'],
 'For equal geometry, ΔL=FL/(AY). Equal extensions require Fsteel/Fbrass=Ysteel/Ybrass=2.'),
7:('A water-wetting capillary’s equilibrium rise would be h, but the tube extends less than h above water. What happens?',
 ['water never rises','water overflows like a fountain','water reaches the tube tip and stays without overflowing','water stays a little below the tip'],
 'Wetting water fills the shorter tube; its meniscus curvature adjusts to balance the smaller hydrostatic head, without spontaneous fountain overflow.'),
8:('The heart pumps 5 litres/minute against pressure equivalent to a 150 mm mercury column (ρHg=13.6×10³ kg/m³, g=10 m/s²). What is its hydraulic power?',
 ['1.50 W','1.70 W','2.35 W','3.0 W'],
 'Pressure=ρgh=13.6×10³×10×0.15=2.04×10⁴ Pa; flow rate 0.005/60 m³/s; power ΔpQ=1.70 W.'),
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][:9]==KEY and sec['candidate_key_cells']==42 and sec['printed_key_pdf_page']==16
 assert set(CARDS)|set(HELD)==set(range(1,10)) and not(set(CARDS)&set(HELD))
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==508 and idx['chapterCounts']['Physics|'+SOLID]==21 and idx['chapterCounts']['Physics|'+FLUID]==66
 assert all(not (D/name).exists() for name in (*BANKS.values(),REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[11];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex2-'+name+'.png' for name in BOXES}
 rawfig={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in rawfig.items())
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions={SOLID:[],FLUID:[]}; rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  ch=SOLID if n==6 else FLUID;a=KEY[n-1]; ident=f'physics-properties-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')];opts=[[],[],[],[]]
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':ch,
     'source':'allen-pdf-properties','section':'ex2','sourcePdf':PDF,'sourcePage':12,'lockOrder':True,
     'img':imgs,'optionImages':opts,'note':f'Exercise 2 · Q{n} · PDF p.12 · {CODES[n-1]}','pdfReviewComplete':False}
  questions[ch].append(q)
  rows.append({'id':ident,'printed_number':n,'pdf_page':12,'publisher_code':CODES[n-1],'printed_key':a,'chapter':ch,
    'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
    'stem_figures':imgs,'ordered_option_figures':opts,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 audit={'status':'LOCALLY PUBLISHED PROPERTIES OF MATTER EXERCISE II PDF P.12; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[12],'printed_key_pdf_page':16,
  'questions':rows,'held_source_questions':{str(n):{'pdf_page':12,'publisher_code':CODES[n-1],'printed_key':KEY[n-1],'chapter':SOLID if n==1 else FLUID,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(sorted([q for group in questions.values() for q in group],key=lambda q:q['no']),ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{n:sha(raw) for n,raw in rawfig.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(BANKS.values()),'chapter_bank_files':BANKS,
  'new_questions':6,'new_ordered_choices':24,'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+list(BANKS.values()));idx['chapterCounts']['Physics|'+SOLID]+=1;idx['chapterCounts']['Physics|'+FLUID]+=5
 for ch,name in BANKS.items():
  obj={'sourceId':'allen-pdf-properties','sourceLabel':'ALLEN PDF · Properties of Matter and Fluid Mechanics (Exercise II partial)',
    'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':ch,'subject':'Physics','sourcePdf':PDF,'questions':questions[ch]}
  (D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 for name,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Properties II p.12: one solids and five fluids cards, three duplicate/immersion holds; production unverified')
if __name__=='__main__':main()
