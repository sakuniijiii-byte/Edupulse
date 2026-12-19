#!/usr/bin/env python3
"""One-shot rendered-print review: Modern Physics I Exercise I PDF p.4 (Q23–30)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Dual Nature of Radiation and Matter'
PDF='EXERCISE- MODERN PHYSICS-1 (1).pdf'; PREFIX='physics-dual-nature-of-radiation-and-matter-allen-pdf-modern1-ex1z03'
BANK=PREFIX+'.json'; REVIEW='pdf-modern1-ex1-page4-source-review.json'; MANIFEST='pdf-modern1-ex1-page4-chapter-manifest.json'
KEY=[2,2,2,4,1,4,1,2]; CODES=['MP0011','MP0013','MP0017','MP0024','MP0025','MP0071','MP0010','MP0012']
BOXES={'q24-stopping-potential-graphs':(120,312,247,403)}
HELD={
26:'Moving a point source from 1 m to 2 m quarters its incident intensity and electron emission rate; the reverse distance change and same inverse-square concept were just published as Q25 on this page. Hold semantic duplicate.',
27:'The source curves share a stopping potential but differ in saturation current. This proves equal work functions and differing collected electron rates, not necessarily identical cathode substances: different materials can have the same work function. The keyed “same substance” conclusion is stronger than the graph establishes. Hold.',
28:'Photoelectron number per second proportional to intensity is the same current-versus-intensity relationship already published as Q19. Hold semantic duplicate.'
}
CARDS={
23:('A point monochromatic light source moves from 0.2 m to 0.6 m from a photoelectric cell. Initially its stopping potential is 0.6 V. What remains true at the new distance?',
 ['stopping potential becomes 0.2 V','stopping potential stays 0.6 V','saturation current becomes 6 mA','saturation current stays 18 mA'],
 'Frequency is unchanged, so the photon energy and maximum photoelectron energy stay fixed; stopping potential remains 0.6 V. Under inverse-square illumination, current would fall from 18 mA to 2 mA.'),
24:('The original stopping-potential versus frequency plots for surfaces A and B have A’s zero crossing at lower frequency. How does A’s work function compare with B’s?',
 ['A greater','A smaller','same','not comparable'],
 'At zero stopping potential ν=ν₀=Φ/h. A’s threshold frequency is lower, so ΦA<ΦB. The original two-line graph is attached.'),
25:('A point light source illuminating a photocell is moved from distance d to d/2. At fixed frequency and collection conditions, by what factor does electron emission rate change?',
 ['unchanged','fourfold','twofold','one quarter'],
 'Point-source intensity scales as 1/r². Halving distance raises incident photon flux fourfold and emission rate fourfold above threshold.'),
29:('A photoelectric surface emits electrons with maximum kinetic energy 4 eV under 6 eV photons. What is its stopping potential?',
 ['4 V','6 V','8 V','10 V'],
 'The stopping condition eVstop=Kmax. An electron of 4 eV requires 4 V retarding potential.'),
30:('A metal’s photoelectric cutoff wavelength is 200 nm. What is maximum electron kinetic energy under 100 nm illumination?',
 ['12.4 eV','6.2 eV','100 eV','200 eV'],
 'Photon energy is 1240/100=12.4 eV, threshold work function 1240/200=6.2 eV, leaving Kmax=6.2 eV.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][22:30]==KEY and sec['candidate_key_cells']==77 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==483 and idx['chapterCounts']['Physics|'+CH]==21
 assert set(CARDS)|set(HELD)==set(range(23,31)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[3];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-dual-nature-of-radiation-and-matter-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-23];ident=f'physics-dual-nature-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-modern1','section':'ex1','sourcePdf':PDF,'sourcePage':4,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.4 · {CODES[n-23]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':4,'publisher_code':CODES[n-23],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-modern1','sourceLabel':'ALLEN PDF · Modern Physics I (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED MODERN PHYSICS I EXERCISE I PDF P.4; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[4],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':4,'publisher_code':CODES[n-23],'printed_key':KEY[n-23],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Modern Physics I Exercise I p.4: five reviewed photoelectric cards and three duplicate/graph holds; production unverified')
if __name__=='__main__':main()
