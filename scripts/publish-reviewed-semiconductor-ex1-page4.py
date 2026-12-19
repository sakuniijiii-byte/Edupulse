#!/usr/bin/env python3
"""One-shot, source-reviewed Semiconductor Exercise I PDF p.4 (printed p.210)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex1z03.json'
REVIEW='pdf-semiconductor-ex1-page4-source-review.json';MANIFEST='pdf-semiconductor-ex1-page4-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[1,2,1,2,4,3,4,3,2,3,4]
CODES=['SC0022','SC0023','SC0024','SC0025','SC0026','SC0137','SC0027','SC0028','SC0029','SC0030','SC0136']
HELD={22:'The false temperature-resistivity statement is the same reviewed semiconductor temperature coefficient as published Exercise I Q1, expressed as a false-statement choice. Hold semantic duplicate.',25:'An n-type donor level just below the conduction band is already the keyed source graphic answer in published Exercise I Q5. Hold semantic duplicate.',27:'Antimony donor doping of Ge making electrons outnumber holes repeats the reviewed phosphorus donor-doping result published in Exercise I Q12. Hold semantic duplicate.'}
# Ordered options read from rendered PDF p.4; grid independently read from rendered p.9.
CARDS={
23:('Carbon in diamond, silicon and germanium are tetravalent. Which stated relation among their band gaps is true?', ['Eg(C)<Eg(Ge)','Eg(C)>Eg(Si)','Eg(C)=Eg(Si)','Eg(C)<Eg(Si)'], 'Diamond has a much wider band gap (~5.5 eV) than silicon (~1.1 eV) and germanium (~0.7 eV). Therefore Eg(C)>Eg(Si).'),
24:('In a conventional semiconductor, how do electron mobility μₑ and hole mobility μₕ compare?', ['μₑ>μₕ','μₑ<μₕ','μₑ=μₕ','μₑ<0 and μₕ>0'], 'In common silicon/germanium crystals, conduction electrons have greater mobility than valence holes, so μₑ>μₕ.'),
26:('What is the approximate band gap of silicon at room temperature?', ['4.4 eV','0.3 eV','0.7 eV','1.1 eV'], 'Silicon’s indirect band gap is about 1.1 eV at room temperature; ~0.7 eV is germanium.'),
28:('Which idealized region of a p–n junction has nearly no mobile electrons or holes?', ['p region','n region','entire junction','depletion region'], 'Diffusing mobile carriers recombine near the interface, leaving a space-charge depletion region dominated by fixed dopant ions.'),
29:('Near the depletion zone of an equilibrium p–n junction, what fixed charges are present?', ['positive ions only','negative ions only','positive and negative dopant ions','mobile electrons and holes only'], 'Donors on the n side leave positive fixed ions and acceptors on the p side leave negative fixed ions.'),
30:('What creates the depletion layer in a p–n junction?', ['drift of holes','diffusion of free carriers','migration of impurity ions','drift of electrons'], 'Majority carriers diffuse across the concentration gradient and recombine, uncovering immobile dopant ions and building the depletion field.'),
31:('In an unbiased p–n junction diode at equilibrium, which way does the built-in electric field point?', ['potential is uniform everywhere','p side is at higher potential','from n side to p side','from p side to n side'], 'Positive ionized donors remain on the n side and negative ionized acceptors on the p side; electric field points from n toward p.'),
32:('What describes forward bias of a p–n junction?', ['positive battery to p, depletion becomes thicker','positive to n, depletion becomes thinner','positive to n, depletion becomes thicker','positive to p, depletion becomes thinner'], 'Forward bias puts battery positive on p and negative on n, lowering the barrier and narrowing the depletion layer.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][21:32]==KEY and sec['candidate_key_cells']==87 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==448 and idx['chapterCounts']['Physics|'+CH]==17
 assert set(CARDS)|set(HELD)==set(range(22,33)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[3].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-22];ident=f'physics-semiconductor-electronics-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex1','sourcePdf':PDF,'sourcePage':4,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.4 · {CODES[n-22]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':4,'publisher_code':CODES[n-22],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs, 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE I PDF P.4; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[4],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':4,'publisher_code':CODES[n-22],'printed_key':KEY[n-22],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise I p.4: eight reviewed cards, Q22/Q25/Q27 duplicates held; production unverified')
if __name__=='__main__':main()
