#!/usr/bin/env python3
"""One-shot, source-locked Wave Optics Exercise I PDF pp.2–3 release (Q5/Q11/Q23 held)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]
D=R/'data'
PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex1z01.json'
REVIEW='pdf-wave-optics-ex1-pages2-3-source-review.json'
MANIFEST='pdf-wave-optics-ex1-pages2-3-chapter-manifest.json'
# Every alternative below was separately compared with rendered source pp.2–3.
# Typographical oddities in the printed material are preserved; formula layout is
# reconstructed with TeX rather than copied from the lossy PDF text layer.
CARDS={
 1:("Which of the following phenomenon can not be explained by the Huygen's theory -",['Refraction','Reflection','Diffraction','Polarization'],4,'The original wavefront construction does not establish the transverse character needed to explain polarization.'),
 2:("Huygen's principle is applicable to -",['Only light waves','Only sound waves','Only mechanical waves','For all the above waves'],4,'Secondary-wavelet construction applies to wave propagation, including light and mechanical/sound waves.'),
 3:("According to huygen's theory of secondary wavelets, following can be explained -",['Propagation of light in medium','Reflection of light','Refraction of light','All of the above'],4,'Wavefront propagation and its boundary behavior give all three phenomena.'),
 4:("Huygen's theory of secondary waves can be used to find-",['Velocity of light','The wavelength of light','Wave front geometrically','Magnifying power of microscope'],3,'The envelope of secondary wavelets constructs the subsequent wavefront geometrically.'),
 6:('Light has a wave nature, because-',['the light travel in a straight line','Light exhibts phenomenon of reflection and refraction','Light exhibits phenomenon of interference','Light exhibits phenomenon of photo electric effect'],3,'Interference establishes superposition and wave behavior; photoelectric emission supports the photon description.'),
 7:('Wave nature of light is verified by-',['Interference','Photo electric effect','Reflection','Refraction'],1,'Interference is specifically a wave-superposition effect.'),
 8:('The energy in the phenomenon of interference :',['is conserved, gets redistributed','is equal at every point','is destroyed in regions of dark fringes','is created at the place of bright fringes'],1,'Interference redistributes intensity; it does not create or destroy total energy.'),
 9:('The resultant amplitude in interference with two coherent sources depends upon :',['only amplitude','only phase difference','on both the above','none of the above'],3,'Resultant amplitude squared is A₁²+A₂²+2A₁A₂cos φ, depending on both amplitudes and phase.'),
 10:('Which of following nature of light waves is supported by the phenomenon of interference :',['longitudinal','transverse','both transverse and longitudinal','None of the above'],4,'Interference by itself does not distinguish transverse from longitudinal waves; polarization does.'),
 12:('The phase difference corresponding to path difference of x is :',[r'$\dfrac{2\pi x}{\lambda}$',r'$\dfrac{2\pi\lambda}{x}$',r'$\dfrac{\pi x}{\lambda}$',r'$\dfrac{\pi\lambda}{x}$'],1,'A full wavelength gives 2π radians, hence Δφ=2πx/λ.'),
 13:('The coherent source of light produces constructive interference when phase difference betwen them is :',[r'$\pi$',r'$\dfrac{1}{2}\pi$',r'$\dfrac{3}{2}\pi$',r'$2\pi$'],4,'Constructive superposition occurs at integer multiples of 2π.'),
 14:('Phenomenon of interference is not observed by two sodium lamps of same power. It is because both waves have :',['not constant phase difference','zero phase difference','different intensity','different frequencies'],1,'Two independent lamps lack a stable mutual phase even if their emitted wavelengths are similar.'),
 15:('Coherent sources can be obtained :',['only by division of wave front','only by division of amplitude','both by division of amplitude and wave front','none of the above'],3,'Splitting a common source by either wavefront or amplitude division maintains mutual coherence.'),
 16:(r'In an interference of light derived from two slit apertures, if at some point on the screen, yellow light has a path difference of $\dfrac{3\lambda}{2}$, then the fringe at that point will be :',['yellow in colour','white in colour','dark','bright'],3,'An odd half-wavelength path difference gives destructive interference.'),
 17:(r'Two beams of light having intensities $I$ and $4I$ interfer to produce a fringe pattern on a screen. The phase difference between the beam is $\dfrac{\pi}{2}$ at point A and $2\pi$ at point B. Then find out the difference between the resultant intensities at A and B.',['2I','5I','I','4I'],4,'I(A)=I+4I+4I cos(π/2)=5I; I(B)=5I+4I=9I; difference=4I.'),
 18:(r'Amplitude of waves observed by two light sources of same wave length are $a$ and $2a$ and have a phase difference of $\pi$ between them. Then minimum intensity of light will be proportional to :',['0',r'$5a^2$',r'$a^2$',r'$9a^2$'],3,'At π phase offset, resultant amplitude magnitude is |2a−a|=a; intensity ∝a².'),
 19:('If the intensity of the waves observed by two coherent sources is I. Then the intensity of resultant wave in constructive interference will be :-',['2I','4I','I','None of the above'],2,'For two equally intense coherent waves, (√I+√I)²=4I.'),
 20:(r'If intensity of each of the two waves is $I$ and they are having phase difference of $120^\circ$, when the waves are superimposed, then the resultant intensity will be :',['I','2I','I/2','4I'],1,'Iresult=2I+2Icos 120°=I.'),
 21:('Ratio of intensity of two waves is 25 : 1. If interference occurs, then ratio of maximum and minimum intensity should be :',['25 : 1','5 : 1','9 : 4','4 : 9'],3,'Amplitude ratio 5:1 gives Imax:Imin=(5+1)²:(5−1)²=36:16=9:4.'),
 22:('The intensity of two waves is 2 and 3 unit, then average intensity of light in the overlapping region will have the value :',['2.5','6','5','13'],3,'Average over relative phase removes the cosine cross-term: 2+3=5.'),
 24:('The phenomenon of interference is shown by :',['Longitudinal mechanical waves only','Transverse mechanical waves only','Electromagnetic waves only','All the above type of waves'],4,'Superposition and interference occur for longitudinal mechanical, transverse mechanical and electromagnetic waves.'),
 25:('For the sustained interference of light, the necessary condition is that the two sources should :',['Have constant phase difference','Be narrow','Be close to each other','Of same amplitude'],1,'Stable phase difference is the defining requirement for sustained fringes; equal amplitudes only improve contrast.'),
 26:('If ratio of amplitude of two interfering source is 3 : 5. Then ratio of intensity of maxima and minima in interference pattern will be :',['25 : 16','5 : 3','16 : 1','25 : 9'],3,'Imax:Imin=(3+5)²:(5−3)²=64:4=16:1.'),
 27:('Two coherent light beams of intensity I and 4I are superposed. The maximum and minimum possible intensities in the resulting beam are :',['5I and 3I','5I and I','9I and 3I','9I and I'],4,'Field amplitudes √I and 2√I yield maximum 9I and minimum I.'),
}
HELD={
 5:'The publisher marks ether verification (4) as the main drawback, but the original construction also faced the rectilinear-propagation objection (1). Hold this historical/wording ambiguity rather than choosing a uniquely defensible drawback.',
 11:'Printed key (3) requires equal intensities for distinct interference; unequal sources (e.g. 2:1, option 1) also produce high-visibility distinct fringes. Equality optimizes contrast but is not necessary. Hold the misleading necessary-condition wording.',
 23:'Printed y₁=2sin(ωt−kx), y₂=3cos(ωt−kx) explicitly specify a fixed π/2 phase offset (mathematical coherence), but the prose calls them independent monochromatic sources and the printed key says incoherent (2). Do not silently reinterpret the given equations.'
}

def sha(raw):return hashlib.sha256(raw).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 raw=(R/'source-pdfs'/PDF).read_bytes();digest=sha(raw)
 source=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert digest==source['sha256']
 sec=next(s for s in source['sections'] if s['exercise']=='ex1')
 assert sec['printed_key_pdf_page']==11
 assert len(CARDS)==27-len(HELD) and set(CARDS)==set(range(1,28))-set(HELD) and set(HELD)=={5,11,23}
 doc=pymupdf.open(stream=raw,filetype='pdf')
 assert all(f'{n}.' in doc[1 if n<14 else 2].get_text() for n in CARDS)
 assert all(sum(f'WO{n:04}' in pg.get_text() for pg in doc)==1 for n in range(1,28))
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert idx['chapterCounts']['Physics|Wave Optics']==0 and BANK not in idx['files']
 assert all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST)), 'Already published: do not rerun'
 existing=set();ids=set()
 for f in idx['files']:
  bank=json.loads((D/f).read_text())
  for q in bank.get('questions',bank.get('qs',[])):
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
   if 'id' in q:ids.add(q['id'])
 assert all(norm(stem) not in existing for stem,_,_,_ in CARDS.values()),'Potential duplicate stem in live banks'
 questions=[];reviews=[]
 for n,(stem,opts,key,proof) in sorted(CARDS.items()):
  assert key==sec['text_layer_key_candidate'][n-1] and len(opts)==len(set(opts))==4 and stem and proof
  page=2 if n<14 else 3;code=f'WO{n:04}';ident=f'physics-wave-optics-pdf-ex1-q{n:03}'
  assert ident not in ids
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':key,'acceptedCorrect':[key-1],
   'c':'Wave Optics','source':'allen-pdf-wave-optics','section':'ex1','sourcePdf':PDF,'sourcePage':page,
   'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.{page} · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':page,'publisher_code':code,'printed_key':key,
   'chapter':'Wave Optics','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in opts],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]],
   'transcribed_from_rendered_print':True,'scientific_answer_check':proof})
 bank={'sourceId':'allen-pdf-wave-optics','sourceLabel':'ALLEN PDF · Wave Optics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Wave Optics',
  'subject':'Physics','sourcePdf':PDF,'questions':questions}
 review={'status':'LOCALLY PUBLISHED WAVE OPTICS I PDF PP.2–3, Q5/Q11/Q23 HELD; PUBLIC PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[2,3],
  'printed_key_pdf_page':11,'questions':reviews,'held_source_questions':HELD,
  'held_scope':'Q28 onward and Exercises II/III unreviewed',
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Wave Optics','bank_file':BANK,'bank_files':[BANK],
  'new_questions':len(questions),'new_ordered_choices':len(questions)*4,'printed_key_cells':len(questions),
  'held_source_questions':HELD,'source_review_file':'data/'+REVIEW,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Wave Optics']=len(questions)
 (D/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 (D/REVIEW).write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
 (D/MANIFEST).write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 (D/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 print(f'LOCALLY PUBLISHED {len(questions)} Wave Optics Exercise I PDF pp.2–3 cards; Q5/Q11/Q23 HELD; public production unverified')
if __name__=='__main__':main()
