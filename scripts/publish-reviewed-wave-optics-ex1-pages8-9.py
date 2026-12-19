#!/usr/bin/env python3
"""One-shot source-reviewed Wave Optics I PDF pp.8–9, Q75–100 (three holds)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex1z05.json';REVIEW='pdf-wave-optics-ex1-pages8-9-source-review.json';MANIFEST='pdf-wave-optics-ex1-pages8-9-chapter-manifest.json'
# All printed codes on these pages are offset by one from the question number.
CODES={n:f'WO{n+1:04}' for n in range(75,101)}
CARDS={
75:(r'Monochromatic green light has wavelength $5\times10^{-7}\,\mathrm{m}$. The separation between slits is 1 mm. The fringe width of interference pattern obtained on screen at a distance of 2 meter is :',['1 mm','0.5 mm','2 mm','0.1 mm'],1,'β=λD/d=(5×10⁻⁷ m)(2 m)/(10⁻³ m)=1 mm.'),
76:("In Young's double slit experiment when wavelength of 700 nm is used then fringe width of 0.7 mm is obtained. If wavelength of 500nm is used then what is the fringe width?",['0.35 mm','0.5 mm','3.5 mm','5 mm'],2,'β scales with λ: 0.7 mm×500/700=0.5 mm.'),
77:('What will be the effect on fringe width, when distance between slits become doubled-',['1/2 times','2 times','1/4 times','Unchanged'],1,'β=λD/d is halved when slit separation doubles.'),
78:('The conversation going on, in some room, can be heard by the person outside the room. The reason for it is :',['Interference of sound','Reflection of sound','Diffraction of sound','Refraction of sound'],3,'Sound waves diffract around doorways or room openings.'),
79:('Phenomenon of diffraction occurs :',['only in case of light and sound waves','for all kinds of waves','for electro-magnetic waves and not for matter waves','for light waves but not is case of X rays'],2,'Mechanical, electromagnetic and matter waves all diffract under suitable conditions.'),
80:('Which of the following ray gives more distinct diffraction :',['X-ray','light ray',r'$\gamma$ –ray','Radio wave'],4,'Radio wavelengths are longest among these examples, giving a larger angular spread for the same aperture.'),
83:('Light waves do not travels strictly in straight line, can be best explained by :',['Particle nature of light','Diffraction','Interference','Polarisation'],2,'Diffraction is bending/spreading at edges and apertures, contrary to exact rectilinear propagation.'),
84:('In the diffraction pattern of a single slit aperture, the width of the central fringe compared to widths of the other fringes, is :',['equal','less','little more','double'],4,'Between first minima the central maximum spans 2λD/a, approximately twice a secondary-fringe interval λD/a.'),
86:('Central fringe obtained in diffraction pattern due to a single slit :',['is of minimum intensity','is of maximum intensity','intensity does not depend upon slit width','none of the above'],2,'At θ=0 all slit elements are in phase; the central maximum is brightest.'),
87:('In a single slit diffraction pattern, if the light source is used of less wavelength than previous one. Then width of the central fringe will be :',['less','increase','unchanged','none of the above'],1,'Central width ∝λ/a; a shorter wavelength narrows it.'),
88:('In the laboratory, diffraction of light by a single slit is being observed. If slit is made slightly narrow, then diffraction pattern will :',['be more spreaded than before','be less spreaded than before','be spreaded as before','be disappeared'],1,'Angular width ≈2λ/a increases as slit width a decreases.'),
89:(r'For Fraunhofer single slit diffraction :',['width of central maxima is proportional to $\\lambda$','on increasing the slit width, the width of central maxima decreases',r'on making the slit width $a=\lambda$, central fringe spreads in the range $\pm90^\circ$','all of the above are correct'],4,'Width∝λ/a; for a=λ first minima satisfy sinθ=±1, so the central interval extends to ±90°.'),
90:(r"In a Fraunhofer's diffraction by a slit, if slit width is $a$, wavelength $\lambda$, focal length of lens is $f$, linear width of central maxima is :",[r'$\dfrac{f\lambda}{a}$',r'$\dfrac{fa}{\lambda}$',r'$\dfrac{2f\lambda}{a}$',r'$\dfrac{f\lambda}{2a}$'],3,'First minima occur at ±fλ/a in the focal plane; full central width is 2fλ/a.'),
91:(r"In a Fraunhofer's diffraction obtained by a single slit aperture, the value of path difference for $n^{\mathrm{th}}$ order of minima is :",[r'$n\lambda$',r'$2n\lambda$',r'$(2n-1)\lambda/2$',r'$(2n-1)\lambda$'],1,'The path difference between extreme rays of the slit is a sinθ=nλ at its nth minimum.'),
92:(r'A light source of $5000\,\mathrm{\AA}$ wavelength produces a single slit diffraction. The first minima in diffraction pattern is seen, at a distance of 5mm from central maxima. The distance between screen and slit is 2 metre. The width of slit in mm will be :',['0.1','0.4','0.2','2'],3,'a=Dλ/y=2×(5×10⁻⁷ m)/(5×10⁻³ m)=0.2 mm.'),
93:(r"A plane wave front of wavelength $6000\,\mathrm{\AA}$ is incident upon a slit of 0.2mm width, which enables Fraunhofer's diffraction pattern to be obtained on a screen 2 metre away. Width of the central maxima in mm will be :",['10','12','8','2'],2,'Full central width 2Dλ/a=2×2×0.0006 mm/0.2 mm=12 mm.'),
94:(r'The waves of $600\,\mu\mathrm{m}$ wave length are incident normally on a slit of 1.2mm width. The value of diffraction angle corresponding to the first minima will be (in radian) :',[r'$\dfrac{\pi}{2}$',r'$\dfrac{\pi}{6}$',r'$\dfrac{\pi}{3}$',r'$\dfrac{\pi}{4}$'],2,'First minimum sinθ=λ/a=0.6/1.2=1/2; θ=π/6, not the small-angle substitute 0.5 rad.'),
95:('In Fraunhoffer diffraction the centre of diffraction image is :',['always bright','always dark','sometimes bright and sometimes dark','bright for large wavelength and dark for low wavelength'],1,'Zero path difference at θ=0 gives central constructive superposition.'),
96:(r'A single slit of width $d$ is placed in the path of beam of wavelength $\lambda$. The angular width of the principal maximum obtained is :',[r'$\dfrac{d}{\lambda}$',r'$\dfrac{\lambda}{d}$',r'$\dfrac{2\lambda}{d}$',r'$\dfrac{2d}{\lambda}$'],3,'Between first minima at ±λ/d (small-angle), full angular width is 2λ/d.'),
97:('Bending of light waves at the sharp edges of an opaque obstacle is known as',['refraction','reflection','diffraction','interference'],3,'The wave spreading/bending near a sharp edge is diffraction.'),
98:('Diffraction and interference of light refers to :',['quantum nature of light','wave nature of light','transverse nature of light','electromagnetic nature of light'],2,'Superposition effects establish wave behavior, not transverse direction specifically.'),
99:('The phenomenon of diffraction of light was discovered by :',['Huygens','Newton','Fresnel','Grimaldi'],4,'Francesco Maria Grimaldi first described and named light diffraction in the seventeenth century.'),
100:(r'Angular width ($\theta$) of central maximum of a diffraction pattern of a single slit does not depend upon :',['Distance between slit and source','Wavelength of light used','Width of the slit','Frequency of light used'],1,'Angular width ≈2λ/a depends on wavelength (hence frequency), slit width, not source distance.'),
}
HELD={
81:'Printed key (2) says “all fringes” have unequal width. The central band differs, but secondary bands are approximately equal-width in the usual small-angle single-slit model; the universal wording is misleading.',
82:'Printed key (3) says spread decreases AND mid-band narrows as slit widens; option (2) already correctly says spread decreases. Two alternatives are true, so hold rather than silently choosing the more detailed one.',
85:'Printed key (4) combines non-uniform width and intensity, while option (2) also asserts different widths. Under the keyed interpretation both descriptions hold; hold the overlapping alternatives.'}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==239 and idx['chapterCounts']['Physics|Wave Optics']==65
 assert BANK not in idx['files'] and all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 assert set(CARDS)|set(HELD)==set(range(75,101)) and not set(CARDS)&set(HELD) and len(CARDS)==23
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in pg.get_text() for pg in doc)==1,(n,code)
 existing=set();ids=set()
 for f in idx['files']:
  b=json.loads((D/f).read_text())
  for q in b.get('questions',b.get('qs',[])):
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
   if 'id' in q:ids.add(q['id'])
 assert all(norm(stem) not in existing for stem,_,_,_ in CARDS.values())
 questions=[];reviews=[]
 for n,(stem,opts,key,proof) in sorted(CARDS.items()):
  assert stem and proof and len(opts)==len(set(opts))==4 and key==sec['text_layer_key_candidate'][n-1]
  ident=f'physics-wave-optics-pdf-ex1-q{n:03}';assert ident not in ids
  page=8 if n<=87 else 9;code=CODES[n]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':key,'acceptedCorrect':[key-1],
   'c':'Wave Optics','source':'allen-pdf-wave-optics','section':'ex1','sourcePdf':PDF,'sourcePage':page,
   'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.{page} · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':page,'publisher_code':code,'printed_key':key,
   'chapter':'Wave Optics','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(x.encode()) for x in opts],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]],
   'transcribed_from_rendered_print':True,'scientific_answer_check':proof})
 bank={'sourceId':'allen-pdf-wave-optics','sourceLabel':'ALLEN PDF · Wave Optics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Wave Optics','subject':'Physics',
  'sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED WAVE OPTICS I PDF PP.8–9; THREE HELD; PUBLIC PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[8,9],
  'printed_key_pdf_page':11,'questions':reviews,'held_source_questions':HELD,
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'publisher_code_rule':'WO(number+1) for printed questions Q75–100', 'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Wave Optics','bank_file':BANK,'bank_files':[BANK],
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'printed_key_cells':len(questions),
  'held_source_questions':HELD,'source_review_file':'data/'+REVIEW,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Wave Optics']=88
 (D/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 (D/REVIEW).write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 (D/MANIFEST).write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 (D/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 print('LOCALLY PUBLISHED Wave Optics I PDF pp.8–9: 23 canonical cards; Q81/Q82/Q85 held; production unverified')
if __name__=='__main__':main()
