#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise I PDF p.3 (Q12–22)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex1z02'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex1-page3-source-review.json'; MANIFEST='pdf-modern1-ex1-page3-chapter-manifest.json'
KEY=[1,2,1,2,4,2,4,2,3,4,1]; CODES=['MP0007','MP0008','MP0016','MP0020','MP0021','MP0023','MP0077','MP0003','MP0004','MP0005','MP0009']
BOXES={}
HELD={
13:'The source only says light of wavelength lesser than 6000 Å causes emission. This bounds the work function above by roughly 2.07 eV but does not establish a threshold at 6000 Å. The keyed 2 eV requires “only wavelengths below 6000 Å” or a specified threshold, absent from the source. Hold missing cutoff condition.'
}
CARDS={
12:('Material A has photoelectric work function 2.5 eV and threshold wavelength λ. What is the threshold wavelength for material B with work function 5 eV?',
 ['λ/2','2λ','λ','3λ'],
 'Threshold wavelength is hc/Φ. Doubling work function from 2.5 eV to 5 eV halves the threshold wavelength.'),
14:('Which listed phenomenon directly demonstrates the particle nature of light?',
 ['photoelectric effect','interference','refraction','polarization'],
 'Photoelectric emission involves discrete photon energy transfer to electrons; interference/polarization are wave properties.'),
15:('Light of frequency ν shines on a metal of threshold frequency ν₀. What is the metal’s work function?',
 ['hν','hν₀','h(ν−ν₀)','h(ν+ν₀)'],
 'At threshold the photon energy just supplies the work function, Φ=hν₀.'),
16:('A photoelectric surface has work function 3.3 eV. What is its threshold frequency?',
 ['4×10²³ Hz','8×10¹² Hz','4×10¹¹ Hz','8×10¹⁴ Hz'],
 'ν₀=Φ/h=(3.3×1.602×10⁻¹⁹ J)/(6.63×10⁻³⁴ J·s)≈8.0×10¹⁴ Hz.'),
17:('If ultraviolet light fails to eject electrons from a metal, which listed radiation is more likely to induce photoemission?',
 ['infrared','X-rays','radio waves','ordinary visible light'],
 'X-rays have much greater photon frequency/energy than ultraviolet, while infrared, radio and visible photons are lower-energy. This is the keyed higher-energy choice.'),
18:('Photoelectric emission requires incident light to exceed a minimum value of which property?',
 ['power','wavelength','intensity','frequency'],
 'Photon energy hν must exceed the work function, requiring ν≥ν₀; intensity alone cannot overcome the frequency threshold.'),
19:('At fixed frequency above threshold and fixed collection conditions, what incident-light property sets the photoelectric current?',
 ['frequency','intensity','angle of incidence','electrode separation'],
 'Higher intensity means more incident photons per second and thus more emitted electrons per second, raising the collected photocurrent when other conditions stay fixed.'),
20:('When photoelectrons are emitted under fixed monochromatic illumination, what statement describes their kinetic energies?',
 ['all have the same energy','maximum energy is independent of wavelength','each energy is no greater than a maximum kinetic energy','none of these'],
 'Emission from differing initial states leads to a distribution; no photoelectron exceeds the Einstein maximum Kmax=hν−Φ.'),
21:('For a photosensitive surface above threshold, which listed light property does the maximum photoelectron kinetic energy not depend on?',
 ['wavelength','frequency','surface material','intensity'],
 'Kmax=hν−Φ depends on frequency/wavelength and the surface work function, but not on intensity. The source says “kinetic energy of these electrons”; this card specifies the standard maximum-energy quantity.'),
22:('Sodium of work function 1.6 eV is illuminated at 6000 Å. What is the minimum possible kinetic energy among emitted photoelectrons?',
 ['0 eV','1.53 eV','2.46 eV','4.14 eV'],
 'Photon energy ≈1240/600≈2.07 eV exceeds Φ, giving maximum KE≈0.47 eV. Due to the energy distribution electrons can emerge with KE down to 0 eV; the question asks minimum, not maximum.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][11:22]==KEY and sec['candidate_key_cells']==77 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==482 and idx['chapterCounts']['Physics|'+CH]==11
 assert set(CARDS)|set(HELD)==set(range(12,23)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[2];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-12];ident=f'physics-dual-nature-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex1','sourcePdf':PDF,'sourcePage':3,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.3 · {CODES[n-12]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':3,'publisher_code':CODES[n-12],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE I PDF P.3; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[3],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':3,'publisher_code':CODES[n-12],'printed_key':KEY[n-12],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise I p.3: ten reviewed photoelectric cards and one missing-threshold hold; production unverified')
if __name__=='__main__':main()
