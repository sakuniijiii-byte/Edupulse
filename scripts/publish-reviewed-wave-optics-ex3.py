#!/usr/bin/env python3
"""One-shot reviewed Wave Optics Exercise III release from rendered PDF pp.16–17."""
from pathlib import Path
import hashlib,importlib.util,json,re
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex3.json'
AUDIT='pdf-wave-optics-ex3-source-review.json';MANIFEST='pdf-wave-optics-ex3-chapter-manifest.json'
CODES=dict(zip(range(1,17),'WO0161 WO0162 WO0163 WO0164 WO0165 WO196 WO197 WO0166 WO0167 WO0168 WO0169 WO0170 WO0171 WO0172 WO0125 WO0126'.split()))
HELD={9:'The printed amplitude A is not specified as incident unpolarized amplitude or amplitude after the polarizer; the keyed A/(2√2) requires the former, while the latter gives A/2.',12:'Duplicate of Exercise III Q4: both ask for the one-slit central intensity relative to the two-equal-slit central maximum (I₀/4).'}
CARDS={
1:('Two coherent sources of equal intensity produce a maximum of 100 units. If one amplitude is reduced by 20%, what is the new maximum intensity?', ['100','81','89','60'],2,'Equal original amplitudes each contribute 5 units of resultant amplitude; new maximum amplitude is 5+4=9 and intensity is 81.'),
2:('An interference pattern has fringe width β. If the source frequency doubles, the fringe width becomes:', ['β/2','β','2β','3β/2'],1,'Wavelength is inversely proportional to frequency; β=λD/d falls to β/2.'),
3:('The (n+4)th blue bright fringe and nth red bright fringe coincide. Red and blue wavelengths are 7800 Å and 5200 Å. Find n.', ['2','4','6','8'],4,'(n+4)5200=n7800 gives n=8.'),
4:('The central interference fringe from two identical slit sources has intensity I. Closing one slit gives intensity I₀ at the same point. The correct relation is:', ['I=I₀','I=2I₀','I=4I₀','I=I₀/4'],3,'Two equal coherent slit amplitudes add, giving four times the intensity of one slit.'),
5:('In a double-slit experiment the angular fringe width for sodium light of wavelength 5890 Å is 0.20°. What wavelength change increases the angular width by 10%?', ['Increase of 589 Å','Decrease of 589 Å','Increase of 6479 Å','Zero'],1,'At fixed slit separation angular fringe width is proportional to wavelength, so Δλ=0.10×5890 Å=589 Å.'),
6:('In Young’s double-slit experiment d=1 mm, λ=500 nm and D=1.0 m. How many bright fringes are formed in one centimetre of screen?', ['20','25','10','15'],1,'β=λD/d=0.5 mm, hence 10 mm contains 20 fringe spacings.'),
7:('In Young’s double-slit experiment λ=500 nm, d=1.00 mm and D=1.0 m. Find the smallest distance from the central maximum at which intensity is half the maximum.', ['2.5×10⁻⁴ m','1.25×10⁻⁴ m','3×10⁻⁶ m','4.3×10⁻⁵ m'],2,'I/Imax=cos²(πy/β)=1/2 first occurs at y=β/4=1.25×10⁻⁴ m.'),
8:('For a single slit of width a, the usual approximate direction of the first secondary Fraunhofer diffraction maximum is:', ['a sinθ=λ/2','a cosθ=3λ/2','a sinθ=λ','a sinθ=3λ/2'],4,'The first secondary maximum lies approximately midway between the first and second minima: a sinθ≈3λ/2.'),
10:('Two Nicol prisms have principal planes at 60° to each other. What percentage of incident unpolarized light passes through both?', ['50%','100%','12.5%','37.5%'],3,'The first polarizer transmits half; Malus’s law gives another factor cos²60°=1/4: total 1/8=12.5%.'),
11:('Two waves Y₁=a sinωt and Y₂=a sin(ωt+δ) interfere. The resultant intensity is proportional to:', ['a cos²(δ/2)','a² cos(δ/2)','a² cosδ','a² cos²(δ/2)'],4,'The combined amplitude is 2a cos(δ/2); intensity ∝a² cos²(δ/2).'),
13:('Find the angular width of the central single-slit diffraction maximum if λ=6000 Å and slit width a=18×10⁻⁵ cm. Given sin⁻¹(1/3)=19.47°.', ['28.4°','38.94°','30°','260°'],2,'λ/a=1/3; central maximum spans both sides, 2 sin⁻¹(1/3)=38.94°.'),
14:('The first secondary maximum in single-slit diffraction has approximately what percentage of the central maximum intensity?', ['4%','25%','75%','50%'],1,'The first side lobe intensity is approximately 0.047 of central peak, closest to 4%.'),
15:('Young’s double slits are 2 mm apart, screen 2 m away, and wavelengths λ₁=12000 Å and λ₂=10000 Å illuminate them. Find the smallest noncentral distance where bright fringes coincide.', ['3 mm','8 mm','6 mm','4 mm'],3,'m₁λ₁=m₂λ₂ first for m₁=5 and m₂=6; y=5×12000 Å×2 m/(2 mm)=6 mm.'),
16:('Fast electrons strike a narrow slit normally and diffract onto a distant fluorescent screen. If electron speed increases, what happens to the angular width of the central maximum?', ['Unaffected','Electron diffraction is not observed','Increases','Decreases'],4,'De Broglie wavelength h/p decreases with momentum; diffraction angular width scales as λ/a and decreases.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-optics-ex3-print-keys.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert mod.PRINTED_KEYS==sec['text_layer_key_candidate'] and set(CODES)==set(range(1,17))==set(CARDS)|set(HELD)
 idx=json.loads((D/'practice-bank-index.json').read_text());assert idx['chapterCounts']['Physics|Wave Optics']==105 and len(idx['files'])==295
 assert not any((D/f).exists() for f in (BANK,AUDIT,MANIFEST))
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   ids.add(q.get('id'));existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 import pymupdf
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in p.get_text() for p in pdf)==1,(n,code)
 questions=[];reviews=[]
 for n,(stem,opts,a,check) in sorted(CARDS.items()):
  assert len(opts)==len(set(opts))==4 and a==mod.PRINTED_KEYS[n-1] and check
  ident=f'physics-wave-optics-pdf-ex3-q{n:03}';assert ident not in ids
  pg=16 if n<=10 else 17
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':a,'acceptedCorrect':[a-1],
   'c':'Wave Optics','source':'allen-pdf-wave-optics','section':'ex3','sourcePdf':PDF,'sourcePage':pg,
   'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 3 · Q{n} · PDF p.{pg} · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':pg,'publisher_code':CODES[n],
   'printed_key':a,'chapter':'Wave Optics','stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(x.encode()) for x in opts], 'stem_figures':[],
   'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,
   'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-wave-optics','sourceLabel':'ALLEN PDF · Wave Optics (Exercise III reviewed)',
  'exercise':'ex3','exerciseLabel':'Exercise 3 (partial)','chapter':'Wave Optics',
  'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED WAVE OPTICS EXERCISE III EXCEPT TWO HOLDS; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[16,17],
  'printed_key_pdf_page':17,'questions':reviews,
  'held_source_questions':{str(n):{'pdf_page':16 if n<=10 else 17,'publisher_code':CODES[n],
   'printed_key':mod.PRINTED_KEYS[n-1],'chapter':'Wave Optics','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'new_questions':len(questions),
  'new_ordered_choices':len(questions)*4,'held_questions':sorted(HELD),
  'source_review_file':'data/'+AUDIT,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Wave Optics']+=len(questions)
 for f,obj in [(BANK,bank),(AUDIT,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)]:
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Wave Optics Exercise III: 14 cards, Q9/Q12 held; production unverified')
if __name__=='__main__':main()
