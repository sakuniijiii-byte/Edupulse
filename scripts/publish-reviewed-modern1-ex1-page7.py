#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise I PDF p.7 (Q49–59)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex1z06'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex1-page7-source-review.json'; MANIFEST='pdf-modern1-ex1-page7-chapter-manifest.json'
KEY=[2,2,2,4,4,3,2,2,4,3,2]; CODES=['MP0038','MP0039','MP0040','MP0042','MP0048','MP0049','MP0050','MP0053','MP0055','MP0056','MP0057']
BOXES={}
HELD={56:'Rendered option (2) is h/√(2mE), the same nonrelativistic de Broglie formula already published as Q41 on p.6; hold direct duplicate.'}
CARDS={
49:('For a neutron of mass 1.7×10⁻²⁷ kg and kinetic energy 3 eV, what is the approximate de Broglie wavelength?',
 ['1.6×10⁻¹⁰ m','1.6×10⁻¹¹ m','1.4×10⁻⁹ m','1.4×10⁻¹³ m'],
 'h/√(2mE) with E=3×1.6×10⁻¹⁹ J gives ~1.6×10⁻¹¹ m.'),
50:('What is λproton:λα for a proton and alpha particle accelerated through the same voltage?',
 ['1:2','2√2:1','√2:1','2:1'],
 'At equal voltage λ∝1/√(mq). Alpha has mass 4mp and charge 2e, so λp/λα=√8=2√2.'),
51:('Using the mean translational energy 3kT/2 of an atom of mass m at temperature T, what is its de Broglie wavelength?',
 ['h/(mkT)','h/√(3mkT)','√(3mkT)/h','√(3mkT)'],
 'p=√(2m×3kT/2)=√(3mkT), hence λ=h/√(3mkT).'),
52:('For an electron with speed v approaching c and rest mass m₀, which relativistic de Broglie relation applies?',
 ['λ=h/(m₀v)','λ=h/√(2mE)','λ²=h²/√(2mE)','λ=h√(1−v²/c²)/(m₀v)'],
 'Relativistic momentum p=γm₀v; λ=h/p=h√(1−v²/c²)/(m₀v). The printed radical is checked on the rendered page.'),
53:('An electron and a proton have the same de Broglie wavelength. How does the electron kinetic energy compare with the proton’s?',
 ['zero','infinite','equal','greater'],
 'Equal λ means equal momentum. For the same p, the lighter electron has larger kinetic energy (even relativistically).'),
54:('What behavior of an electron is conveyed by its de Broglie relation λ=h/p?',
 ['particle nature only','wave nature only','dual nature','neither'],
 'A particle momentum p corresponds to a wavelength λ, connecting its particle and wave aspects.'),
55:('What happens to an electron’s de Broglie wavelength as its speed increases?',
 ['increases','decreases','stays the same','doubles'],
 'Momentum rises with speed and λ=h/p falls; the conclusion also holds relativistically.'),
57:('At equal speed, which of a proton, alpha particle, neutron and beta particle has the largest de Broglie wavelength?',
 ['proton','alpha particle','neutron','beta particle'],
 'λ=h/(γmv); at equal v the lowest-mass particle, a beta electron, has the largest λ.'),
58:('A proton is about 1840 times heavier than an electron. What kinetic energy does it gain through a 1 kV potential difference?',
 ['1840 keV','1/1840 keV','1 keV','920 keV'],
 'Electrical work is qV. A singly charged proton gains 1000 eV=1 keV, regardless of its mass.'),
59:('An electron and a photon have the same wavelength. Which listed quantity can they also have in common?',
 ['energy','momentum','velocity','angular momentum'],
 'Both have momentum magnitude p=h/λ; their energy and velocity relations differ.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][48:59]==KEY and sec['candidate_key_cells']==77 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==486 and idx['chapterCounts']['Physics|'+CH]==41
 assert set(CARDS)|set(HELD)==set(range(49,60)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[6];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-49];ident=f'physics-dual-nature-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]  # Q35 graphs are ordered option figures, not repeated in the stem
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex1','sourcePdf':PDF,'sourcePage':7,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.7 · {CODES[n-49]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':7,'publisher_code':CODES[n-49],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE I PDF P.7; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[7],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':7,'publisher_code':CODES[n-49],'printed_key':KEY[n-49],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise I p.7: ten reviewed matter-wave cards and one duplicate hold; production unverified')
if __name__=='__main__':main()
