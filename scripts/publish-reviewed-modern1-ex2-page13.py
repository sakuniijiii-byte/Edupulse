#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise II PDF p.9 (Q72–77)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex2z04'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex2-page13-source-review.json'; MANIFEST='pdf-modern1-ex2-page13-chapter-manifest.json'
KEY=['Bonus',2,2,2,3,4,1,4,2]; CODES=['MP0490','MP0491','MP0492','MP0493','MP0494','MP0495','MP0501','MP0496','MP0497']
BOXES={}
HELD={
29:'Printed grid explicitly says Bonus. The stem says incident frequencies ν and ν/2 respectively have stopping potentials Vs/2 and Vs, making the lower frequency have a higher stopping potential on the same metal, impossible for positive h/e. Hold source contradiction/bonus, no keyed choice.',
32:'Photon energy minus work function gives 2 eV and 2 V stopping potential, repeating the direct computation in Exercise I Q37 with only numerical values changed. Hold semantic duplicate.',
35:'Minimum bremsstrahlung wavelength depends inversely on tube voltage, already published as Exercise I Q75. Hold semantic duplicate.',
37:'Maximum photoelectron kinetic energy independent of intensity repeats Exercise I Q21. Hold semantic duplicate.'
}
CARDS={
30:('A thermal electron has de Broglie wavelength λ at 27°C. What is its wavelength at 927°C?',
 ['4λ','λ/2','λ/4','2λ'],
 'Temperatures are 300 K and 1200 K, so typical thermal momentum doubles and λ∝1/√T halves.'),
31:('Blue light can eject photoelectrons from a metal, but green light cannot. Which listed color can also eject them?',
 ['red','violet','orange','yellow'],
 'Violet light has higher photon frequency and energy than blue, so remains above the threshold.'),
33:('A metal has threshold frequency ν₀. At incident frequency 4ν₀, what is maximum photoelectron kinetic energy?',
 ['hν₀','2hν₀','3hν₀','4hν₀'],
 'Kmax=h(4ν₀)−hν₀=3hν₀.'),
34:('Work functions are Cs 2.14 eV, K 2.30 eV, Na 2.75 eV. Which surface emits photoelectrons under 2.20 eV radiation?',
 ['both Na and K','K only','Na only','Cs only'],
 'Only caesium has Φ≤2.20 eV; potassium and sodium require higher energy.'),
36:('What is the approximate de Broglie wavelength of an electron accelerated through 81 V?',
 ['13.6 nm','136 nm','1.36 nm','0.136 nm'],
 'λ≈12.27/√81 Å=1.363 Å=0.1363 nm.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][28:37]==KEY and sec['candidate_key_cells']==37 and sec['printed_key_pdf_page']==13
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==492 and idx['chapterCounts']['Physics|'+CH]==87
 assert set(CARDS)|set(HELD)==set(range(29,38)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[12];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex2-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-29];ident=f'physics-dual-nature-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]  # Q35 graphs are ordered option figures, not repeated in the stem
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex2','sourcePdf':PDF,'sourcePage':13,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.13 · {CODES[n-29]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':13,'publisher_code':CODES[n-29],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE II PDF P.13; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[13],'printed_key_pdf_page':13,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':13,'publisher_code':CODES[n-29],'printed_key':KEY[n-29],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise II p.13: five reviewed PYQ cards and four bonus/duplicate holds; production unverified')
if __name__=='__main__':main()
