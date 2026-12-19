#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise II PDF p.9 (Q72–77)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex2z01'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex2-page10-source-review.json'; MANIFEST='pdf-modern1-ex2-page10-chapter-manifest.json'
KEY=[2,2,2,1,1,1,4,2,1]; CODES=['MP0094','MP0095','MP0096','MP0097','MP0098','MP0099','MP0100','MP0101','MP0103']
BOXES={'q06-graph1':(332,147,428,222),'q06-graph2':(440,147,536,222),'q06-graph3':(332,232,428,305),'q06-graph4':(440,232,536,305)}
HELD={
7:'Source key (4) requires emitted electrons to have wavelengths ≥2.8×10⁻⁹ m. But 500 nm photons carry 2.48 eV, minus 2.28 eV work function gives Kmax=0.20 eV and λmin≈2.74×10⁻⁹ m, smaller than 2.8×10⁻⁹ m; holds printed numerical contradiction and uncontrolled emission-energy range.',
9:'The text says electron and photon have the same “energy E” without specifying that electron E is kinetic energy. Key (1) assumes nonrelativistic electron kinetic energy, whereas equal total energies would give a different momentum/wavelength relation. Hold ambiguous energy reference.'
}
CARDS={
1:('Light of energy flux 25×10⁴ W/m² reflects normally from a perfect mirror of area 15 cm². What is the average force?',
 ['1.25×10⁻⁶ N','2.50×10⁻⁶ N','1.20×10⁻⁶ N','3.0×10⁻⁶ N'],
 'For a perfect reflector F=2IA/c=2×2.5×10⁵×15×10⁻⁴/(3×10⁸)=2.5×10⁻⁶ N.'),
2:('Incident photon energy increases by 20%, raising maximum photoelectron kinetic energy from 0.5 to 0.8 eV. What is the work function?',
 ['0.65 eV','1.0 eV','1.3 eV','1.5 eV'],
 'The kinetic-energy difference 0.3 eV is 20% of original photon energy, 1.5 eV; work function=1.5−0.5=1.0 eV.'),
3:('If a nonrelativistic particle’s kinetic energy becomes sixteen times its initial value, by what percentage does its de Broglie wavelength decrease?',
 ['25%','75%','60%','50%'],
 'λ∝1/√K; the final wavelength is 1/4 of the initial wavelength, a 75% decrease.'),
4:('On one metal, light of wavelength λ yields stopping potential 3V₀, while 2λ yields V₀. What is the threshold wavelength?',
 ['4λ','λ/4','λ/6','6λ'],
 'Let x=hc/λ. Then x−Φ=3eV₀ and x/2−Φ=eV₀, so Φ=x/4 and λthreshold=4λ.'),
5:('Radiation of total energy E falls normally on a perfectly reflecting surface. What is the transferred momentum (c is light speed)?',
 ['2E/c','2E/c²','E/c²','E/c'],
 'Incoming photons have momentum E/c; reflection reverses them, transferring 2E/c to the surface.'),
6:('Which of the four original momentum-versus-de Broglie wavelength graphs is correct?',
 ['graph (1): inverse curve','graph (2): falling straight line','graph (3): rising convex curve','graph (4): rising straight line'],
 'p=h/λ, so p decreases hyperbolically as λ increases: original graph (1). Four source choices are preserved in order.'),
8:('On a photoelectric surface, illumination at λ/2 yields three times the maximum electron kinetic energy at λ. What is its work function?',
 ['hc/(3λ)','hc/(2λ)','hc/λ','2hc/λ'],
 'Set x=hc/λ. With K₁=x−Φ and K₂=2x−Φ=3K₁, solve Φ=x/2=hc/(2λ).'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][:9]==KEY and sec['candidate_key_cells']==37 and sec['printed_key_pdf_page']==13
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==489 and idx['chapterCounts']['Physics|'+CH]==67
 assert set(CARDS)|set(HELD)==set(range(1,10)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[9];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex2-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-1];ident=f'physics-dual-nature-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]  # Q35 graphs are ordered option figures, not repeated in the stem
  optfigs=[[figs[f'q06-graph{k}']] for k in range(1,5)] if n==6 else [[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex2','sourcePdf':PDF,'sourcePage':10,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.10 · {CODES[n-1]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':10,'publisher_code':CODES[n-1],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE II PDF P.10; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[10],'printed_key_pdf_page':13,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':10,'publisher_code':CODES[n-1],'printed_key':KEY[n-1],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise II p.10: seven reviewed PYQ cards, four ordered figures and two holds; production unverified')
if __name__=='__main__':main()
