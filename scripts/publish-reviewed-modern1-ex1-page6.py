#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise I PDF p.6 (Q39–48)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex1z05'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex1-page6-source-review.json'; MANIFEST='pdf-modern1-ex1-page6-chapter-manifest.json'
KEY=[3,4,3,1,1,3,3,4,3,2]; CODES=['MP0079','MP0091','MP0030','MP0031','MP0032','MP0033','MP0034','MP0035','MP0036','MP0037']
BOXES={}
HELD={39:'Given maximum electron kinetic energy and asked for the numerically equal stopping potential, this repeats published Q29 on p.4; hold semantic duplicate.'}
CARDS={
40:('A metal has threshold frequency ν₀. Light at 2ν₀ hits it. What is the maximum emitted electron speed, in terms of h, ν₀ and electron mass m?',
 ['2√(hν₀/m)','√(hν₀/(2m))','√(hν₀/m)','√(2hν₀/m)'],
 'Work function hν₀; Kmax=2hν₀−hν₀=hν₀=mv²/2, so v=√(2hν₀/m).'),
41:('For a nonrelativistic particle of mass m and kinetic energy E, which de Broglie wavelength formula is correct?',
 ['h√(2mE)','√(2mE)/h','h/√(2mE)','hE/√(2mE)'],
 'p=√(2mE) and λ=h/p. Fraction bars and radicals were checked on the rendered page.'),
42:('What is the approximate de Broglie wavelength of a nonrelativistic 100 eV electron?',
 ['1.2 Å','10 Å','100 Å','1 Å'],
 'Electron λ≈12.27/√V Å≈12.27/10=1.23 Å.'),
43:('A deuteron and a proton are accelerated through the same potential difference. What is λdeuteron/λproton?',
 ['1/√2','√2','1/2','2'],
 'Both carry the same charge, so λ∝1/√m at fixed voltage; deuteron mass is approximately twice proton mass.'),
44:('An electron starts from rest at potential 20 V and moves to potential 40 V. What is its de Broglie wavelength at 40 V?',
 ['0.75 Å','7.5 Å','2.75 Å','2.75 m'],
 'The electron gains 20 eV, not 40 eV: λ≈12.27/√20 Å≈2.75 Å.'),
45:('An electron travels at 6.6×10³ m/s. Using m=9×10⁻³¹ kg and h=6.62×10⁻³⁴ J·s, what is its de Broglie wavelength?',
 ['1×10⁻¹⁹ m','1×10⁻⁵ m','1×10⁻⁷ m','1×10⁻¹⁰ m'],
 'λ=h/(mv)=6.62×10⁻³⁴/(9×10⁻³¹×6.6×10³)≈1.1×10⁻⁷ m.'),
46:('An electron’s de Broglie wavelength shrinks from 10⁻¹⁰ m to 0.5×10⁻¹⁰ m. How much energy must be added relative to its original kinetic energy E?',
 ['4E','E','2E','3E'],
 'λ∝1/√E. Halving λ quadruples total kinetic energy from E to 4E, so add 3E.'),
47:('Which order has increasing de Broglie wavelength for an electron, proton, neutron and alpha particle, all at the same kinetic energy?',
 ['electron, proton, neutron, alpha','electron, neutron, proton, alpha','alpha, neutron, proton, electron','proton, electron, alpha, neutron'],
 'At fixed nonrelativistic kinetic energy λ∝1/√m. Alpha is heaviest, then neutron (slightly heavier than proton), then proton, then electron.'),
48:('An electron gun accelerates electrons through 50,000 V. What approximate de Broglie wavelength matches the listed choices?',
 ['0.55 Å','0.055 Å','0.077 Å','0.095 Å'],
 'Nonrelativistically λ≈12.27/√50000 Å≈0.055 Å; the relativistic correction is small (~0.054 Å).'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][38:48]==KEY and sec['candidate_key_cells']==77 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==485 and idx['chapterCounts']['Physics|'+CH]==32
 assert set(CARDS)|set(HELD)==set(range(39,49)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[5];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-39];ident=f'physics-dual-nature-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]  # Q35 graphs are ordered option figures, not repeated in the stem
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex1','sourcePdf':PDF,'sourcePage':6,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.6 · {CODES[n-39]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':6,'publisher_code':CODES[n-39],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE I PDF P.6; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[6],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':6,'publisher_code':CODES[n-39],'printed_key':KEY[n-39],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise I p.6: nine reviewed photoelectric/de Broglie cards and one repeat hold; production unverified')
if __name__=='__main__':main()
