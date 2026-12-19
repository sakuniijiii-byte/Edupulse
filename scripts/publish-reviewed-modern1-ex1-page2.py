#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise I PDF p.2 (Q1–11)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex1z01'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex1-page2-source-review.json'; MANIFEST='pdf-modern1-ex1-page2-chapter-manifest.json'
KEY=[2,1,2,3,2,1,1,4,2,2,3]; CODES=['MP0001','MP0002','MP0022','MP0072','MP0029','MP0051','MP0052','MP0066','MP0369','MP0403','MP0006']
BOXES={}
HELD={}
CARDS={
1:('What is approximately the energy in electronvolts of a photon at the maximum visible-light wavelength (around 750 nm)?',
 ['1 eV','1.6 eV','3.2 eV','7 eV'],
 'E(eV)≈1240/λ(nm)=1240/750≈1.65 eV, nearest 1.6 eV.'),
2:('What is the momentum of a photon of frequency 1.5×10¹³ Hz?',
 ['3.3×10⁻²⁹ kg·m/s','3.3×10⁻³⁴ kg·m/s','6.6×10⁻³⁴ kg·m/s','6.6×10⁻³⁰ kg·m/s'],
 'Photon momentum p=hν/c=(6.63×10⁻³⁴)(1.5×10¹³)/(3.0×10⁸)≈3.3×10⁻²⁹ kg·m/s.'),
3:('Which printed value and unit are correct for Planck’s constant?',
 ['6.63×10⁻³⁴ J/s','6.63×10⁻³⁴ kg·m²/s','6.63×10⁻³⁴ kg·m²','6.63×10⁻³⁴ J·s⁻¹'],
 'h≈6.63×10⁻³⁴ J·s=6.63×10⁻³⁴ kg·m²/s. Options 1 and 4 instead print inverse seconds after joule.'),
4:('A 667 nm He–Ne laser emits 9 mW. Approximately how many photons reach a target per second when the beam is fully incident?',
 ['3×10¹⁹','9×10¹⁷','3×10¹⁶','9×10¹⁵'],
 'Photon energy hc/λ≈2.98×10⁻¹⁹ J; photon rate P/E=(9×10⁻³)/(2.98×10⁻¹⁹)≈3×10¹⁶ s⁻¹.'),
5:('What happens to both photon energy E and momentum p if its wavelength is decreased?',
 ['both decrease','both increase','p increases while E decreases','p decreases while E increases'],
 'E=hc/λ and p=h/λ, so both increase when λ decreases.'),
6:('A 4400 Å photon travels in vacuum. What are its energy-equivalent mass E/c² and momentum?',
 ['5×10⁻³⁶ kg and 1.5×10⁻²⁷ kg·m/s','5×10⁻³⁵ kg and 1.5×10⁻²⁶ kg·m/s','zero and 1.5×10⁻²⁶ kg·m/s','5×10⁻³⁶ kg and 1.67×10⁻⁴³ kg·m/s'],
 'For λ=4.4×10⁻⁷ m, p=h/λ≈1.51×10⁻²⁷ kg·m/s and energy-equivalent mass p/c≈5.02×10⁻³⁶ kg. This is not photon rest mass, which is zero.'),
7:('Which printed equation correctly gives a photon’s energy in terms of wavelength λ?',
 ['E=hc/λ','E=mv²/2','p=E/(2c)','E=mc²/2'],
 'Photon energy is E=hν=hc/λ. The third printed equation is off by a factor 2; the others are not photon energy relations as stated.'),
8:('What is approximately the momentum of a photon whose energy is 1 MeV?',
 ['0.33×10⁶ kg·m/s','7×10⁻²⁴ kg·m/s','10⁻²² kg·m/s','5×10⁻²² kg·m/s'],
 '1 MeV=1.602×10⁻¹³ J. Photon momentum p=E/c≈5.34×10⁻²² kg·m/s, nearest 5×10⁻²².'),
9:('What is approximately the momentum of an X-ray photon of wavelength 10⁻¹⁰ m?',
 ['1.5×10⁻²³ kg·m/s','6.6×10⁻²⁴ kg·m/s','6.6×10⁻⁴⁴ kg·m/s','2.2×10⁻⁵² kg·m/s'],
 'p=h/λ=6.63×10⁻³⁴/10⁻¹⁰≈6.6×10⁻²⁴ kg·m/s.'),
10:('What is the typical order of magnitude of an X-ray photon’s energy?',
 ['MeV','keV','eV','GeV'],
 'Typical diagnostic/characteristic X-rays carry photon energies on the order of kiloelectronvolts.'),
11:('A substance has photoelectric work function 4.0 eV. What is its longest photoemission wavelength approximately?',
 ['540 nm','400 nm','310 nm','220 nm'],
 'At threshold hc/λ₀=4.0 eV; λ₀≈1240/4.0=310 nm.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][:11]==KEY and sec['candidate_key_cells']==77 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==481 and idx['chapterCounts']['Physics|'+CH]==0
 assert set(CARDS)|set(HELD)==set(range(1,12)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[1];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-1];ident=f'physics-dual-nature-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex1','sourcePdf':PDF,'sourcePage':2,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.2 · {CODES[n-1]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':2,'publisher_code':CODES[n-1],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE I PDF P.2; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[2],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':2,'publisher_code':CODES[n-1],'printed_key':KEY[n-1],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise I p.2: eleven reviewed photon cards, no holds; production unverified')
if __name__=='__main__':main()
