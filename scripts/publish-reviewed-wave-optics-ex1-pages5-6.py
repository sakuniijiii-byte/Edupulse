#!/usr/bin/env python3
"""One-shot Wave Optics I PDF pp.5–6 release; disputed cells remain held."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex1z03.json'
REVIEW='pdf-wave-optics-ex1-pages5-6-source-review.json'
MANIFEST='pdf-wave-optics-ex1-pages5-6-chapter-manifest.json'
FIGS={60:('physics-wave-optics-ex1-q060-diagram.png',(445,114,558,201),'3233a453e80a451b09cfd12c93bc42a6e7884fcd1d9eebcac781e2c9944f14dd'),
      62:('physics-wave-optics-ex1-q062-diagram.png',(405,470,496,558),'31579ed03f620d386ae3170dc6a31e8ea434bf046f2104543d237dd3bb1c3446')}
# Source text and every alternative below compared against rendered PDF columns.
# Printed typos retained, mathematical layout re-typeset (never parser-promoted).
CARDS={
43:("Young's experiment proves that which of the following fact :",['light is made up of particles','light is made up of waves','light is made up of neither waves nor particles',"fringe width doesn't depend upon the spacing between slits."],2,'Interference provides evidence of wave behavior; β=λD/d depends on slit separation.'),
45:("In Young's double slit experiment :",['only interference occurs','only diffraction occurs','both interference and diffraction occurs','none of the above'],3,'A finite slit diffracts and the two diffracted fields interfere.'),
46:("In Young's double slit experiment, one of the slits is so painted that intensity of light emitted from it is half of that of the light emitted from other slit. Then:",['fringe system will disappear','bright fringes will become brighter and dark fringes will be darker','both bright and dark fringes will become darker','dark fringes will become less dark and bright fringes will become less bright.'],4,'For I and I/2, Imax=(√I+√(I/2))²<4I while Imin=(√I−√(I/2))²>0; contrast falls.'),
48:(r"In Young's double slit experiment, wavelength of light is $6000\,\mathrm{\AA}$. Then the phase difference between the light waves reaching the third bright fringe from the central fringe will be :",['zero',r'$2\pi$',r'$4\pi$',r'$6\pi$'],4,'The third-order maximum has path difference 3λ and phase difference 6π.'),
49:(r"If intensity of each wave in the observed interference pattern in Young's double slit experiment is $I_0$. then for some point P where the phase difference is $\phi$, intensity I will be :",[r'$I=I_0\cos\phi$',r'$I=I_0\cos^2\phi$',r'$I=I_0(1+\cos\phi)$',r'$I=2I_0(1+\cos\phi)$'],4,'Two equal intensities add to I=I₀+I₀+2I₀cosφ=2I₀(1+cosφ).'),
51:(r"In Young's experiment, monochromatic light through a single slit $S$ is used to illuminate the two slits $S_1$ and $S_2$. Interference fringes are obtained on a screen. The fringe width is found to be $w$. Now a thin sheet of mica (thickness $t$ and refractive index $\mu$) is placed near and in front of one of the two slits. Now the fringe width is found to be $w'$, then :",[r"$w'=w/\mu$",r"$w'=w\mu$",r"$w'=(\mu-1)tw$",r"$w'=w$"],4,'A sheet in one path shifts the entire fringe system but does not change β=λD/d.'),
52:(r"In Young's double slit experiment, the two slits act as coherent sources of equal amplitude $A$ and wavelength $\lambda$. In another experiment with the same set up the two slits are sources of equal amplitude $A$ and wavelength $\lambda$ but are incoherent. The ratio of the intensity of light at the mid-point of the screen in the first case to that in the second case is :",['4 : 1','2 : 1','1 : 1','None of the above'],2,'At the midpoint the coherent fields sum to 2A (intensity 4A²); independent incoherent intensities sum to 2A².'),
54:('In an interference experiment, the spacing between successive maxima or minima is :',[r'$\dfrac{\lambda d}{D}$',r'$\dfrac{\lambda D}{d}$',r'$\dfrac{dD}{\lambda}$',r'$\dfrac{\lambda d}{4D}$'],2,'Young fringe spacing β=λD/d.'),
55:("Young's experiment is performed in air and then performed in water, the fringe width :",['Will remain same','Will decrease','Will increase','Will be infinite'],2,'In water λ decreases while d and D remain unchanged, so β=λD/d decreases.'),
56:("In Young's experiment, one slit is covered with a blue filter and the other with a yellow filter. Then the interference pattern :",['Will be blue','Will be yellow','Will be green','Will not be formed'],4,'Distinct filtered spectral components have no mutually coherent common-frequency pair in the intended idealization.'),
57:(r"In Young's double slit experiment, a mica sheet of thickness $t$ and refractive index $\mu$ is introduced in the path of ray from the first source $S_1$. By how much distance the fringe pattern will be displaced:-",[r'$\dfrac{d}{D}(\mu-1)t$',r'$\dfrac{D}{d}(\mu-1)t$',r'$\dfrac{d}{(\mu-1)D}$',r'$\dfrac{D}{d}(\mu-1)$'],2,'Extra optical path (μ−1)t shifts fringes by (D/d)(μ−1)t.'),
58:(r"In Young's experiment, light of wavelength $6000\,\mathrm{\AA}$ is used to produce fringes of width 0.8 mm at a distance of 2.5 m. If the whole experiment is deep in a liquid of refractive index 1.6, then fringe width will be :",['0.5 mm','0.6 mm','0.4 mm','0.2 mm'],1,'Immersion reduces wavelength and fringe spacing by factor 1.6: 0.8/1.6=0.5 mm.'),
60:("In Young's experiment, monochromatic light is used to illuminate the two slits A and B. Interference fringes are observed on a screen placed in front of the slits. Now if a thin glass plate is placed normally in the path of the beam coming from the slit then :",['The fringes will disappear','The fringe width will decrease','The fringe width will increase','There will be no change in the fringe width'],4,'A path plate shifts fringe position, not the λD/d spacing; source geometry retained in attached diagram.'),
61:(r'The central fringe of interference pattern produced by light of wavelength $6000\,\mathrm{\AA}$ is found to shift to the position of $4^{\mathrm{th}}$ bright fringe, after a glass plate of $\mu=1.5$ is introduced. The thickness of the glass plate is :',['4.8 µm','8.23 µm','14.98 µm','3.78 µm'],1,'Four-fringe shift requires (μ−1)t=4λ; t=4(0.6 µm)/0.5=4.8 µm.'),
62:(r"In a Young's double slit experiment, a slab of thickness $1.2\,\mu\mathrm{m}$ and refractive index 1.5 is placed in front of one slit and another slab of thickness $t$ and refractive index 2.5 is placed in front of the second slit. If the position of the central fringe remains unaltered, then thickness $t$ is–",['0.4 µm','0.8 µm','1.2 µm','7 µm'],1,'Equal added optical paths: (1.5−1)×1.2 µm=(2.5−1)t ⇒ t=0.4 µm; diagram fixes slab/slit assignment.'),
63:('In Y.D.S.E. the fringe width is 0.2 mm. If wavelength of light is increase by 10% and separation between the slits is increased by 10% then fringe width will be :',['0.20 mm','0.165 mm','0.401 mm','0.242 mm'],1,'β∝λ/d; scaling numerator and denominator by 1.1 leaves 0.2 mm unchanged.'),
}
HELD={
44:'Printed key (2) says fringes disappear as slit separation increases; β decreases, but loss of fringes is not guaranteed without a resolution/coherence condition. Hold the unconditional conjunction.',
47:'Printed key (3) says red is nearest the central white fringe; β∝λ means violet appears closer than red for corresponding colored fringes (option 1). Hold the key conflict.',
50:'Printed key (3) says every bright fringe has equal intensity; the same source asserts diffraction in Q45, and a finite-slit diffraction envelope makes off-center bright fringes unequal. Hold this unstated idealization.',
53:'Printed key (3) gives 25:1 from slit widths 4:9 by assuming intensity∝width, but for uniformly illuminated coherent slit apertures field amplitude scales with width (giving 169:25, option 1); width-to-intensity relation is unstated. Hold.',
59:'Printed sheet is inserted “in front of the slits” (plural), not explicitly one slit. A sheet covering both paths gives no shift, absent from choices; printed key (2) presumes only one path. Hold wording ambiguity.',
64:'Printed key (2) gives separation of the third maximum and fifth minimum on the same side (3β/2). Opposite sides give 15β/2; the question omits side/direction. Hold ambiguity.'}

def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==237 and idx['chapterCounts']['Physics|Wave Optics']==39
 assert BANK not in idx['files'] and all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST)),'one-shot publisher already ran'
 assert set(CARDS)|set(HELD)==set(range(43,65)) and not set(CARDS)&set(HELD) and len(CARDS)==16
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 for n in range(43,65):
  code='WO0209' if n==64 else f'WO{n:04}'
  assert sum(code in page.get_text() for page in doc)==1,(n,code)
 for n,(name,rect,digest_fig) in FIGS.items():
  raw=doc[5].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*rect),alpha=False).tobytes('png')
  assert sha(raw)==digest_fig and (R/'images/pdf-figures'/name).read_bytes()==raw
 existing=set();ids=set()
 for filename in idx['files']:
  bank=json.loads((D/filename).read_text())
  for q in bank.get('questions',bank.get('qs',[])):
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
   if 'id' in q:ids.add(q['id'])
 assert all(norm(stem) not in existing for stem,_,_,_ in CARDS.values()),'possible duplicate stem'
 questions=[];reviews=[]
 for n,(stem,opts,key,proof) in sorted(CARDS.items()):
  assert len(opts)==len(set(opts))==4 and stem and proof and key==sec['text_layer_key_candidate'][n-1]
  code=f'WO{n:04}';page=5 if n<=53 else 6;ident=f'physics-wave-optics-pdf-ex1-q{n:03}'
  assert ident not in ids
  fig=['pdf-figures/'+FIGS[n][0]] if n in FIGS else []
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':key,'acceptedCorrect':[key-1],
   'c':'Wave Optics','source':'allen-pdf-wave-optics','section':'ex1','sourcePdf':PDF,'sourcePage':page,
   'lockOrder':True,'img':fig,'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.{page} · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':page,'publisher_code':code,'printed_key':key,
   'chapter':'Wave Optics','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in opts],
   'stem_figures':fig,'ordered_option_figures':[[],[],[],[]],
   'transcribed_from_rendered_print':True,'scientific_answer_check':proof})
 bank={'sourceId':'allen-pdf-wave-optics','sourceLabel':'ALLEN PDF · Wave Optics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Wave Optics',
  'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED WAVE OPTICS I PDF PP.5–6; SIX HELD; PUBLIC PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[5,6],
  'printed_key_pdf_page':11,'questions':reviews,'held_source_questions':HELD,
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{str(n):FIGS[n][2] for n in FIGS},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Wave Optics','bank_file':BANK,
  'bank_files':[BANK],'new_questions':len(questions),'new_ordered_choices':4*len(questions),
  'printed_key_cells':len(questions),'held_source_questions':HELD,
  'source_review_file':'data/'+REVIEW,'figure_files':{str(n):'pdf-figures/'+FIGS[n][0] for n in FIGS},
  'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Wave Optics']=55
 (D/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 (D/REVIEW).write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 (D/MANIFEST).write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 (D/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 print('LOCALLY PUBLISHED Wave Optics I pp.5–6: 16 canonical cards, two diagrams; six disputed cells held; production unverified')
if __name__=='__main__':main()
