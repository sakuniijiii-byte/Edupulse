#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise I PDF p.8 (Q60–71)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex1z07'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex1-page8-source-review.json'; MANIFEST='pdf-modern1-ex1-page8-chapter-manifest.json'
KEY=[1,4,1,4,4,2,3,2,1,2,1,1]; CODES=['MP0059','MP0060','MP0061','MP0062','MP0063','MP0082','MP0089','MP0041','MP0054','MP0058','MP0344','MP0345']
BOXES={}
HELD={
62:'Ordering electron, proton and alpha wavelengths at equal kinetic energy repeats the same mass-order task already published as Q47 on p.6; hold semantic duplicate.',
66:'The source gives an exactly stated 0.5% wavelength change but no sign of momentum change. For a momentum increase P, λ drop of 0.5% gives p_initial=199P, while a decrease P gives 201P; keyed 200P is only an unstated small-change approximation. Hold ambiguous/unsupported exact option.'
}
CARDS={
60:('If both mass and speed of a microscopic nonrelativistic particle are halved, how does its de Broglie wavelength change?',
 ['increases by a factor more than 2','increases by a factor of 2','decreases by a factor of 2','decreases by a factor more than 2'],
 'λ=h/(mv). Halving both m and v quarters p, so λ becomes four times as large, more than twice.'),
61:('An electron and a proton are accelerated from rest through the same voltage. What is λelectron/λproton?',
 ['1','me/mp','mp/me','√(mp/me)'],
 'At fixed potential and equal charge magnitude, λ∝1/√m, so λe/λp=√(mp/me).'),
63:('What is the de Broglie wavelength of a 120 eV electron (approximately)?',
 ['725 pm','500 pm','322 pm','112 pm'],
 'Electron λ≈12.27/√120 Å≈1.12 Å=112 pm.'),
64:('For a proton and alpha particle with the same kinetic energy, how are their wavelengths related?',
 ['λp=λα/4','λp=λα/2','λp=λα','λp=2λα'],
 'At equal kinetic energy λ=h/√(2mE) and alpha mass≈4mp, so λp=2λα.'),
65:('An electron microscope accelerates electrons first through 25 kV, then through 100 kV. In the nonrelativistic approximation of the printed choices, how does wavelength change?',
 ['increases twofold','decreases twofold','decreases fourfold','increases fourfold'],
 'λ∝1/√V, so quadrupling voltage approximately halves wavelength. Relativistic correction at 100 kV changes the ratio slightly but not the closest listed choice.'),
67:('What is the approximate de Broglie wavelength of the electron in the hydrogen ground-state Bohr orbit?',
 ['0.3 Å','3.3 Å','6.62 Å','10 Å'],
 'The n=1 standing wave has λ=2πr₁≈2π×0.529 Å=3.32 Å.'),
68:('How does the electron de Broglie wavelength compare with the circumference of its first Bohr orbit?',
 ['equal','twice the circumference','half the circumference','one fourth of the circumference'],
 'Bohr standing-wave condition is 2πr=nλ; at n=1, circumference equals one wavelength.'),
69:('An electron in the second Bohr orbit has de Broglie wavelength 10⁻⁹ m. What is the orbit circumference?',
 ['10⁻⁹ m','2×10⁻⁹ m','3×10⁻⁹ m','4×10⁻⁹ m'],
 'The n=2 standing-wave condition gives circumference=2λ=2×10⁻⁹ m.'),
70:('What is the maximum photon energy of X-rays from a Coolidge tube accelerated through 120 kV?',
 ['1.2×10⁵ eV','10¹⁰ eV','10¹⁵ eV','10²⁰ eV'],
 'One electron gains eV=120 keV. A single bremsstrahlung photon can carry at most that energy.'),
71:('An X-ray tube runs at 25 kV. What is its approximate minimum X-ray wavelength?',
 ['0.49 Å','0.29 Å','0.19 Å','0.39 Å'],
 'Duane–Hunt limit λmin=hc/(eV)≈12.4 keV·Å/25 keV≈0.496 Å.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][59:71]==KEY and sec['candidate_key_cells']==77 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==487 and idx['chapterCounts']['Physics|'+CH]==51
 assert set(CARDS)|set(HELD)==set(range(60,72)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[7];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-60];ident=f'physics-dual-nature-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]  # Q35 graphs are ordered option figures, not repeated in the stem
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex1','sourcePdf':PDF,'sourcePage':8,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.8 · {CODES[n-60]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':8,'publisher_code':CODES[n-60],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE I PDF P.8; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[8],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':8,'publisher_code':CODES[n-60],'printed_key':KEY[n-60],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise I p.8: ten reviewed matter-wave and X-ray cards, two holds; production unverified')
if __name__=='__main__':main()
