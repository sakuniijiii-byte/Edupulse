#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise III PDF p.14 (Q1–9)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex3z01'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex3-page14-source-review.json'; MANIFEST='pdf-modern1-ex3-page14-chapter-manifest.json'
KEY=[2,3,1,3,2,2,2,3,4]; CODES=['MP0112','MP0113','MP0114','MP0115','MP0116','MP0118','MP0119','MP0120','MP0121']
BOXES={}
HELD={
2:'At fixed metal, doubled photon frequency yields more than doubled maximum KE; this repeats published Exercise II Q26’s same positive-work-function increased-photon-energy/superlinear-K ratio inference. Hold semantic duplicate.',
9:'For the same metal, 2hν₀ and 5hν₀ photons give speed ratio 1:2, exactly the frequency/speed relation already published as Exercise II Q15. Hold direct duplicate.'
}
CARDS={
1:('A 3 mW laser beam normally strikes a perfect reflector over 3 mm². What pressure does it exert?',
 ['6.6×10⁻³ N/m²','6.6×10⁻⁶ N/m²','6.6×10⁻⁹ N/m²','6.6 N/m²'],
 'Intensity P/A=10³ W/m² and reflecting radiation pressure=2I/c≈6.67×10⁻⁶ N/m². The 633 nm wavelength is irrelevant.'),
3:('Tungsten has threshold wavelength 2300 Å. Under 1800 Å UV illumination, what is the maximum photoelectron kinetic energy?',
 ['1.5 eV','2.2 eV','3.0 eV','5.0 eV'],
 'Kmax=hc(1/180 nm−1/230 nm)≈1.50 eV.'),
4:('Maximum photoelectron kinetic energy doubles when illumination wavelength changes from 400 nm to 310 nm. What is the metal work function?',
 ['0.9 eV','1.7 eV','2.2 eV','3.1 eV'],
 'Photon energies are 3.10 and 4.00 eV. With K₂=2K₁, 4.00−Φ=2(3.10−Φ), so Φ=2.20 eV.'),
5:('At wavelength λ the fastest photoelectron has speed v. At 3λ/4, how does its speed compare with √(4/3) v?',
 ['smaller than √(4/3) v','greater than √(4/3) v','equal to 2v','zero'],
 'Let incident energy be x and work function Φ>0. At 3λ/4, Knew=4x/3−Φ=4Kold/3+Φ/3, so vnew>√(4/3) v.'),
6:('Two monochromatic beams A and B have equal intensity on the same metal and every incident photon ejects one electron. What is the ratio of electron counts NA/NB?',
 ['(λA/λB)²','λA/λB','λB/λA','1'],
 'At equal energy flux photon count is flux divided by hc/λ, hence count ∝λ and NA/NB=λA/λB.'),
7:('A metal photoelectric cutoff wavelength is 5200 Å. Which listed lamp can provide radiation capable of electron emission?',
 ['1 W infrared','50 W ultraviolet','50 W infrared','10 W infrared'],
 'The wavelength must be ≤520 nm. Ultraviolet photons qualify; infrared does not, regardless of lamp power.'),
8:('Metals A, B, C have work functions 1.92, 2.0 and 5.0 eV. Which emit photoelectrons under 4100 Å light?',
 ['none','A only','A and B only','all three'],
 'Photon energy≈1240/410≈3.02 eV exceeds A and B thresholds but not C’s 5.0 eV.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][:9]==KEY and sec['candidate_key_cells']==29 and sec['printed_key_pdf_page']==17
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==493 and idx['chapterCounts']['Physics|'+CH]==92
 assert set(CARDS)|set(HELD)==set(range(1,10)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[13];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex3-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-1];ident=f'physics-dual-nature-pdf-ex3-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex3','sourcePdf':PDF,'sourcePage':14,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.14 · {CODES[n-1]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':14,'publisher_code':CODES[n-1],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise III partial)','exercise':'ex3',
  'exerciseLabel':'Exercise 3 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE III PDF P.14; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[14],'printed_key_pdf_page':17,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':14,'publisher_code':CODES[n-1],'printed_key':KEY[n-1],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise III p.14: seven reviewed analytical cards and two repeat holds; production unverified')
if __name__=='__main__':main()
