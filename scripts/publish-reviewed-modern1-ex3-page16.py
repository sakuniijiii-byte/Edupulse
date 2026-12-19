#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise III PDF p.16 (Q19–27)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex3z03'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex3-page16-source-review.json'; MANIFEST='pdf-modern1-ex3-page16-chapter-manifest.json'
KEY=[2,3,2,3,2,2,3,1,3]; CODES=['MP0069','MP0073','MP0074','MP0076','MP0080','MP0083','MP0084','MP0085','MP0086']
BOXES={'q20-three-curves':(106,220,246,326)}
HELD={19:'The monochromatic photon-count-per-second calculation P/(hν) repeats published Exercise II Q24’s photon-rate calculation, with frequency rather than wavelength input. Hold semantic duplicate.'}
CARDS={
20:('The original graph plots photocurrent against anode potential for radiations a, b and c. Which statement fits the stopping-potential crossings and saturation currents?',
 ['b and c: same frequency and intensity','a and b: different frequencies and intensities','a and b: same frequency but different intensities','b and c: different frequencies and intensities'],
 'Curves a and b meet the voltage axis at the same retarding potential (same maximum KE/frequency), but have different saturation currents (different intensities). Source graph attached.'),
21:('S₁ emits 10¹⁵ photons/s at 5000 Å; S₂ emits 1.02×10¹⁵ photons/s at 5100 Å. What is P₂/P₁?',
 ['0.98','1.00','1.02','1.04'],
 'P∝photon-rate/λ, so P₂/P₁=1.02×5000/5100=1.00.'),
22:('A hydrogen electron falls from n=3 to n=1; its photon hits a material of 5.1 eV work function. What is the stopping potential?',
 ['12.1 V','17.2 V','7 V','5.1 V'],
 'Photon energy is 13.6(1−1/9)≈12.09 eV; maximum photoelectron KE≈6.99 eV, so stopping potential≈7 V.'),
23:('A nucleus of mass M recoils after emitting a photon of frequency ν. What is its approximate nonrelativistic recoil energy?',
 ['Mc²−hν','h²ν²/(2Mc²)','zero','hν'],
 'Photon momentum hν/c is balanced by nuclear recoil momentum; Erec=p²/(2M)=h²ν²/(2Mc²).'),
24:('A metal has threshold frequency 3.3×10¹⁴ Hz. At 8.2×10¹⁴ Hz illumination, what is the approximate stopping voltage?',
 ['1 V','2 V','3 V','5 V'],
 'Vstop=h(ν−ν₀)/e≈4.136×10⁻¹⁵ V·s×4.9×10¹⁴ Hz≈2.0 V.'),
25:('A hydrogen electron falls from orbit n to ground and illuminates a material of 2.75 eV work function. Stopping potential is 10 V. What is n?',
 ['2','3','4','5'],
 'Required photon energy=2.75+10=12.75 eV. 13.6(1−1/n²)=12.75 gives 1/n²=1/16, so n=4.'),
26:('Hydrogen n=2 to n=1 light produces stopping potential 3.57 V. What is the illuminated material’s threshold frequency?',
 ['1.6×10¹⁵ Hz','2.5×10¹⁵ Hz','4×10¹⁵ Hz','5×10¹⁵ Hz'],
 'Hydrogen photon energy=10.2 eV; work function=10.2−3.57=6.63 eV. Divide by h≈4.136×10⁻¹⁵ eV·s to obtain ≈1.6×10¹⁵ Hz.'),
27:('A 200 W sodium lamp converts 25% of its electrical power to 0.6 μm yellow light. How many photons per second does it emit?',
 ['62×10²⁰','3×10¹⁹','1.5×10²⁰','6×10¹⁸'],
 'Optical power=50 W. Each photon costs hc/λ≈3.31×10⁻¹⁹ J, giving ≈1.5×10²⁰ photons/s.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][18:27]==KEY and sec['candidate_key_cells']==29 and sec['printed_key_pdf_page']==17
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==495 and idx['chapterCounts']['Physics|'+CH]==107
 assert set(CARDS)|set(HELD)==set(range(19,28)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[15];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex3-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-19];ident=f'physics-dual-nature-pdf-ex3-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex3','sourcePdf':PDF,'sourcePage':16,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.16 · {CODES[n-19]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':16,'publisher_code':CODES[n-19],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise III partial)','exercise':'ex3',
  'exerciseLabel':'Exercise 3 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE III PDF P.16; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[16],'printed_key_pdf_page':17,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':16,'publisher_code':CODES[n-19],'printed_key':KEY[n-19],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise III p.16: eight reviewed analytical cards, one graph and one photon-rate hold; production unverified')
if __name__=='__main__':main()
