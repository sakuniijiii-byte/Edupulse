#!/usr/bin/env python3
"""One-shot rendered-print review: Properties of Matter Exercise I PDF p.9 (Q83–95)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Mechanical Properties of Fluids'
PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'; PREFIX='physics-mechanical-properties-of-fluids-allen-pdf-properties-ex1z06'
BANK=PREFIX+'.json'; REVIEW='pdf-properties-ex1-page9-source-review.json'; MANIFEST='pdf-properties-ex1-page9-chapter-manifest.json'
KEY=[1,4,4,4,3,1,2,1,2,2,3,2,1]; CODES=['FL0085','FL0086','FL0087','FL0088','FL0089','FL0090','FL0091','FL0092','FL0093','FL0094','FL0095','FL0096','FL0097']
BOXES={'q89-bubbles-common-surface':(198,681,272,745)}
HELD={
84:'For two different liquids, capillary heights are proportional to T cosθ/ρ. The source supplies tensions and densities but not either contact angle with its tube. Keyed 9/10 assumes identical contact angles without saying so; hold.',
90:'“Energy necessary” to double an isothermal soap-bubble radius is underspecified: keyed 24πr²T is the surface-energy increase, while gas expansion, work and heat exchange depend on thermodynamic surroundings. Hold unsupported single-energy interpretation.',
93:'In free fall a wetting liquid fills the capillary length: a 30 cm version of already published Q76’s orbiting/free-fall tube filling its whole length. Hold direct duplicate.',
94:'A generic liquid “may remain” in a capillary without contact angle; supported weight is 2πrT cosθ. Keyed T≈0.05 N/m assumes cosθ=1, which is unstated. Hold.',
95:'Inverts Q94 with near-identical weight and T to solve radius. The same missing contact-angle assumption applies, and this repeats Q94’s held relation. Hold.'
}
CARDS={
83:('When two small liquid droplets merge into one larger droplet, how does their surface energy change?',
 ['energy is released','energy is absorbed','unchanged','mass is converted into energy'],
 'At fixed total volume, merging reduces total exposed surface area, so surface energy is released.'),
85:('Which property of molten lead helps produce nearly spherical lead shot droplets?',
 ['specific weight','specific gravity','compressibility','surface tension'],
 'Surface tension minimizes exposed area of small molten drops, yielding near-spherical lead shot.'),
86:('A liquid has surface tension 5 N/m and forms a thin film spanning area 0.02 m². What is the film surface energy?',
 ['0.05 J','0.025 J','0.3 J','0.2 J'],
 'Film has two free surfaces, so E=2TA=2×5×0.02=0.20 J.'),
87:('Water rises 3 cm in a wetting capillary. Using T=75×10⁻³ N/m, ρ≈1000 kg/m³ and g≈10 m/s², what is its diameter?',
 ['0.1 mm','0.5 mm','1 mm','2 mm'],
 'For wetting water, h=2T/(ρgr). Solve r=0.15/(1000×10×0.03)=0.5 mm, diameter 1 mm.'),
88:('If one free liquid surface of tension T increases area by A, how much does its surface energy increase?',
 ['AT','A/T','A²T','A²T²'],
 'Single-surface energy E=TA; area increment A raises energy by TA.'),
89:('Two touching soap bubbles have radii 4 cm and 5 cm. As labeled in the source figure, what is the radius of their common curved film?',
 ['4 cm','20 cm','5 cm','4.5 cm'],
 'The pressure difference between bubbles is 4T(1/4−1/5) in reciprocal-cm units; across their common soap film it is 4T/R. Thus 1/R=1/4−1/5=1/20, R=20 cm.'),
91:('A liquid does not wet a solid wall when its contact angle is which kind?',
 ['zero','obtuse (>90°)','acute (<90°)','45°'],
 'Nonwetting liquid has contact angle greater than 90°, so cosθ<0 and capillary depression rather than rise occurs.'),
92:('What is excess pressure inside a soap bubble of radius r with surface tension T?',
 ['2T/r','4T/r','T/(2r)','T/r'],
 'A soap bubble has two interfaces; each contributes 2T/r, giving a total 4T/r.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][82:95]==KEY and sec['candidate_key_cells']==108 and sec['printed_key_pdf_page']==11
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==505 and idx['chapterCounts']['Physics|'+CH]==48
 assert set(CARDS)|set(HELD)==set(range(83,96)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[8];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-mechanical-properties-of-fluids-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-83];ident=f'physics-properties-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-properties','section':'ex1','sourcePdf':PDF,'sourcePage':9,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.9 · {CODES[n-83]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':9,'publisher_code':CODES[n-83],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-properties','sourceLabel':'ALLEN PDF · Properties of Matter and Fluid Mechanics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED PROPERTIES OF MATTER EXERCISE I PDF P.9; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[9],'printed_key_pdf_page':11,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':9,'publisher_code':CODES[n-83],'printed_key':KEY[n-83],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Properties of Matter Exercise I p.9: eight reviewed capillarity/bubble cards, one figure and five holds; production unverified')
if __name__=='__main__':main()
