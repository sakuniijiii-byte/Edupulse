#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise II PDF p.9 (Q72–77)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex2z02'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex2-page11-source-review.json'; MANIFEST='pdf-modern1-ex2-page11-chapter-manifest.json'
KEY=[4,2,1,4,1,1,2,4,1]; CODES=['MP0104','MP0105','MP0107','MP0108','MP0109','MP0110','MP0149','MP0150','MP0151']
BOXES={}
HELD={
10:'Same-source Exercise II Q4 already published: given two stopping potentials at λ and 2λ, solve for the threshold wavelength. Q10 changes only the numerical stopping-potential ratio; hold semantic duplicate.',
12:'The neutron mean-thermal-energy de Broglie formula h/√(3mkT) duplicates published Exercise I Q51 with an atom instead of a neutron. Hold.',
17:'4.0 eV work function gives cutoff wavelength 310 nm, the identical numerical calculation already published as Exercise I Q11. Hold.',
18:'At equal kinetic energy proton/alpha wavelength ratio 2:1 is identical to published Exercise I Q64. Hold.'
}
CARDS={
11:('A metal gives photoelectrons up to 2 eV when struck by 5 eV photons. With 6 eV photons, which anode potential relative to the cathode stops them?',
 ['−1 V','−3 V','+3 V','+4 V'],
 'Work function is 3 eV, so new maximum KE is 3 eV. The anode must be 3 V below the cathode to repel even fastest electrons.'),
13:('Silver has photoelectric cutoff wavelength 3250 Å. At 2536 Å illumination, what approximate emitted-electron maximum speed follows?',
 ['0.6×10⁴ m/s','61×10³ m/s','0.3×10⁶ m/s','6×10⁵ m/s'],
 'Kmax=hc(1/253.6nm−1/325nm)≈1.07 eV. Then v=√(2K/m)≈6.1×10⁵ m/s.'),
14:('An electron initially moves at v₀ in +x and enters a uniform electric field −E₀ in x at t=0. What is its de Broglie wavelength at time t?',
 ['λ₀/(1+eE₀t/(mv₀))','λ₀(1+eE₀t/(mv₀))','λ₀t','λ₀'],
 'Electron charge −e makes force +eE₀ in x. Its momentum becomes mv₀+eE₀t, so λ/λ₀=mv₀/(mv₀+eE₀t).'),
15:('For the same metal, light at 2ν₀ yields fastest electron speed v₁ while light at 5ν₀ yields v₂. What is v₁:v₂?',
 ['1:2','1:4','4:1','2:1'],
 'Photoelectron energies are hν₀ and 4hν₀; speed ∝√K, so v₁:v₂=1:2.'),
16:('An electron accelerates through 10,000 V. What is its approximate de Broglie wavelength?',
 ['12.2×10⁻¹³ m','12.2×10⁻¹² m','12.2×10⁻¹⁴ m','12.2 nm'],
 'λ≈12.27/√10000 Å=0.1227 Å=12.27×10⁻¹² m; printed option (2) is the closest.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][9:18]==KEY and sec['candidate_key_cells']==37 and sec['printed_key_pdf_page']==13
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==490 and idx['chapterCounts']['Physics|'+CH]==74
 assert set(CARDS)|set(HELD)==set(range(10,19)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[10];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex2-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-10];ident=f'physics-dual-nature-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]  # Q35 graphs are ordered option figures, not repeated in the stem
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex2','sourcePdf':PDF,'sourcePage':11,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.11 · {CODES[n-10]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':11,'publisher_code':CODES[n-10],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE II PDF P.11; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[11],'printed_key_pdf_page':13,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':11,'publisher_code':CODES[n-10],'printed_key':KEY[n-10],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise II p.11: five reviewed PYQ cards and four duplicate holds; production unverified')
if __name__=='__main__':main()
