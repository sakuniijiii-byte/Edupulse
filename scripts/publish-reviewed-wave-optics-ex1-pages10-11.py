#!/usr/bin/env python3
"""One-shot source-reviewed Wave Optics I Q101–120, three ambiguous cells held."""
from pathlib import Path
import hashlib,json,re,importlib.util
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex1z06.json';REVIEW='pdf-wave-optics-ex1-pages10-11-source-review.json';MANIFEST='pdf-wave-optics-ex1-pages10-11-chapter-manifest.json'
CODES={n:f'WO{n+1:04}' for n in range(101,121)}
CARDS={
101:('Red light is generally used to observe diffraction pattern from single slit. If green light is used instead of red light, then diffraction pattern :',['Will be more clear','Will be contract','Will be expanded','Will not visualize'],2,'Green light has shorter wavelength than red, so central width 2λD/a contracts.'),
102:(r'Diffraction of sound waves is more evident than light waves in daily life because :-',[r'$\lambda_{\mathrm{Sound}}>\lambda_{\mathrm{light}}$',r'$\lambda_{\mathrm{sound}}=\lambda_{\mathrm{light}}$',r'$\lambda_{\mathrm{sound}}<\lambda_{\mathrm{light}}$','Sound waves are longitudinal but light waves are transverse.'],1,'Audible sound wavelengths are commonly comparable to everyday openings; visible light wavelengths are far smaller.'),
103:('In single slit Fraunhoffer diffraction which type of wavefront is required :',['cylindrical','spherical','elliptical','plane'],4,'The Fraunhofer/far-field arrangement uses a plane wavefront incident on the slit.'),
104:('If in Fraunhofer diffraction due to a single slit, the slit width is increased, then the width of the central maximum will',['increase','decrease','not change','change depends on the wavelength of light used'],2,'Angular central width≈2λ/a decreases as slit width a increases.'),
106:('Light waves can be polarised as they are :',['Transverse','Of high frequency','Longitudinal','Reflected'],1,'Only a transverse field has an orientation that a polarizer can select.'),
107:('Through which character we can distinguish the light waves from sound waves :',['Interference','Refraction','Polarisation','Reflection'],3,'Both may interfere, refract and reflect; ordinary sound in a fluid is longitudinal, whereas light polarizes.'),
108:('Which of following can not be polarised :',['Radio waves','Ultraviolet rays','Infrared rays','Ultrasonic waves'],4,'Ultrasonic sound in ordinary fluids is longitudinal; radio, UV and infrared electromagnetic waves are transverse.'),
109:('The transverse nature of light is shown by',['Interference of light','Refraction of light','Polarisation of light','Dispersion of light'],3,'Polarization discriminates transverse waves; interference alone does not.'),
110:(r'The angle of polarisation for any medium is $60^\circ$, what will be critical angle for this :',[r'$\sin^{-1}\!\sqrt{3}$',r'$\tan^{-1}\!\sqrt{3}$',r'$\cos^{-1}\!\sqrt{3}$',r'$\sin^{-1}\!\dfrac{1}{\sqrt{3}}$'],4,'Brewster n=tan60°=√3; for medium to air, sin critical angle=1/n=1/√3.'),
111:(r'The angle of incidence at which reflected light is totally polarized for reflection from air to glass (refractive index $n$)',[r'$\sin^{-1}(n)$',r'$\sin^{-1}\!\left(\dfrac{1}{n}\right)$',r'$\tan^{-1}\!\left(\dfrac{1}{n}\right)$',r'$\tan^{-1}(n)$'],4,'Brewster law for air→glass gives tan i_B=n.'),
112:(r"A ray of light is incident on the surface of a glass plate at an angle of incidence equal to Brewster's angle $\phi$. If $\mu$ represents the refractive index of glass with respect to air, then the angle between reflected and refracted rays is :",[r'$90^\circ+\phi$',r'$\sin^{-1}(\mu\cos\phi)$',r'$90^\circ$',r'$90^\circ-\sin^{-1}\!\left(\dfrac{\sin\phi}{\mu}\right)$'],3,'At the polarizing angle reflected and refracted rays are perpendicular.'),
113:('Refractive index of material is equal to tangent of polarizing angle. It is called.',["Brewster's law","Lambert's law","Malus's law","Bragg's law"],1,'Brewster law for light from air into a medium is tan i_B=n.'),
114:('When unpolarized light beam is incident from air onto glass (n=1.5) at the polarizing angle :',['Reflected beam is 100 percent polarized','Reflected and refracted beams are partially polarized','The reflected and refracted ray will not perpendicular to each other','All of the above'],1,'At Brewster incidence the reflected component is completely linearly polarized and the two rays are perpendicular.'),
115:(r'When the angle of incidence on a material is $60^\circ$, the reflected light is completely polarized. The velocity of the refracted ray inside the material is (in $\mathrm{ms^{-1}}$) :',[r'$3\times10^8$',r'$\left(\dfrac{3}{\sqrt{2}}\right)\times10^8$',r'$\sqrt{3}\times10^8$',r'$0.5\times10^8$'],3,'tan60°=√3, hence speed c/n=(3/√3)×10⁸=√3×10⁸ m/s.'),
117:('Plane polarised light is passed through a polaroid. On viewing through the polariod we find that when the polariod is given one complete rotation about the direction of the light, one of the following is observed.',['The intensity of light gradually decreases to zero and remains at zero','The intensity of light gradually increases to a maximum and remains at maximum','There is no change in intensity','The intensity of light is twice maximum and twice zero'],4,'Malus law I∝cos²θ repeats after 180°; over a full 360° there are two maxima and two zeros.'),
118:('Polarised glass is used in sun glasses because :',['It reduces the light intensity to half on account of polarisation','It is fashionable','It has good colour','It is cheaper'],1,'An ideal polarizing sheet transmits half of unpolarized light and suppresses polarized glare.'),
120:(r'When an unpolarized light of intensity $I_0$ is incident on a polarizing sheet, the intensity of the light which does not get transmitted is :',['Zero',r'$I_0$',r'$\dfrac{1}{2}I_0$',r'$\dfrac{1}{4}I_0$'],3,'Ideal polarizer transmits I₀/2 of unpolarized light; the other half is not transmitted.'),
}
HELD={
105:'Printed key (2) says a polariser is used to produce polarized light, but option (1) “Reduce intensity of light” is also true for unpolarized incident light. Hold the overlapping alternatives.',
116:'The source places a polaroid at 45° to incoming light but does not specify the incoming polarization state or angle between its electric field and transmission axis. Malus-law output can vary; printed key I₀/2 relies on an unstated state/orientation.',
119:'Printed key (4) says a rotating analyzer varies between a maximum and zero; option (1) says it varies between a maximum and a minimum, also true because the minimum is zero. Hold the overlapping alternatives.'}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 spec=importlib.util.spec_from_file_location('printed_keys',R/'scripts/new-physics-200-print-keys.py')
 grid=importlib.util.module_from_spec(spec);spec.loader.exec_module(grid)
 assert len(grid.PRINTED_KEYS[PDF])==120 and grid.PRINTED_KEYS[PDF]==sec['text_layer_key_candidate']
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==240 and idx['chapterCounts']['Physics|Wave Optics']==88
 assert BANK not in idx['files'] and all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 assert set(CARDS)|set(HELD)==set(range(101,121)) and not set(CARDS)&set(HELD) and len(CARDS)==17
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
  assert stem and proof and len(opts)==len(set(opts))==4 and key==grid.PRINTED_KEYS[PDF][n-1]
  ident=f'physics-wave-optics-pdf-ex1-q{n:03}';assert ident not in ids
  page=10 if n<=113 else 11;code=CODES[n]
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
 audit={'status':'LOCALLY PUBLISHED WAVE OPTICS I PDF PP.10–11; Q105/Q116/Q119 HELD; PUBLIC PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[10,11],
  'printed_key_pdf_page':11,'printed_key_q106_to_q120':grid.PRINTED_KEYS[PDF][105:],
  'questions':reviews,'held_source_questions':HELD,
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'publisher_code_rule':'WO(number+1) for printed questions Q101–120','production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Wave Optics','bank_file':BANK,'bank_files':[BANK],
  'new_questions':17,'new_ordered_choices':68,'printed_key_cells':18,'held_source_questions':HELD,
  'source_review_file':'data/'+REVIEW,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Wave Optics']=105
 (D/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 (D/REVIEW).write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 (D/MANIFEST).write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 (D/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 print('LOCALLY PUBLISHED Wave Optics I PDF pp.10–11: 17 canonical cards; Q105/Q116/Q119 held; production unverified')
if __name__=='__main__':main()
