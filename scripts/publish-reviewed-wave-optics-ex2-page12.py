#!/usr/bin/env python3
"""One-shot reviewed Wave Optics Exercise II p.12 release from rendered print, Q1–9."""
from pathlib import Path
import hashlib,importlib.util,json,re
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex2z01.json'
AUDIT='pdf-wave-optics-ex2-page12-source-review.json';MANIFEST='pdf-wave-optics-ex2-page12-chapter-manifest.json'
CODES=dict(zip(range(1,10),'WO0129 WO0130 WO0131 WO0132 WO0133 WO0134 WO0139 WO0140 WO0141'.split()))
HELD={}
CARDS={
1:('In Young’s double-slit experiment the intensity at a point with path difference λ is K. What is the intensity at a point with path difference λ/4?',
 ['K','K/4','K/2','Zero'],3,'At path difference λ the intensity is maximal K; at λ/4, cos²(π/4)=1/2, giving K/2.'),
2:('Light of wavelength 600 nm falls on a single slit 1 mm wide. A diffraction pattern appears on a screen 2 m away. What is the distance between the first dark fringes on either side of the central maximum?',
 ['1.2 cm','1.2 mm','2.4 cm','2.4 mm'],4,'The separation between ±first minima is 2λD/a=2×600 nm×2 m/(1 mm)=2.4 mm.'),
3:('Two slits are 1 mm apart and the screen is 1 m away, using 500 nm light. What width should each slit have to obtain ten double-slit maxima within the central single-slit diffraction maximum?',
 ['0.1 mm','0.5 mm','0.02 mm','0.2 mm'],4,'Number of interference spacings inside central envelope is (2λD/a)/(λD/d)=2d/a=10, so a=0.2 mm.'),
4:('A single slit of width a diffracts monochromatic light of wavelength λ onto a screen at distance D. What is the width of its central maximum?',
 ['Dλ/a','Da/λ','2Da/λ','2Dλ/a'],4,'First minima are at y≈±Dλ/a, giving width 2Dλ/a.'),
5:('At the first minimum beside the central single-slit diffraction maximum, what is the phase difference between a wavelet from the slit edge and a wavelet from the slit midpoint?',
 ['π/8 radian','π/4 radian','π/2 radian','π radian'],4,'The full slit has path difference λ at the first minimum, so half the slit has λ/2, a phase difference π.'),
6:('Two slits in Young’s experiment have widths in the ratio 1:25. Assuming equal illumination, what is the ratio Imax/Imin?',
 ['4/9','9/4','121/49','49/121'],2,'Slit intensities scale with widths, so amplitudes are in ratio 1:5. The intensity ratio is (5+1)²/(5−1)²=9/4.'),
7:('A single slit has its first diffraction minimum at 30° with light of wavelength 5000 Å. Under the standard approximation, at what angle is the first secondary maximum?',
 ['sin⁻¹(1/4)','sin⁻¹(2/3)','sin⁻¹(1/2)','sin⁻¹(3/4)'],4,'First minimum a sin30°=λ means a=2λ. First side maximum approximates a sinθ=3λ/2, hence sinθ=3/4.'),
8:('The maximum intensity in Young’s double-slit experiment is I₀. Slit separation d=5λ and screen distance D=10d. What is the intensity on the screen directly in front of one slit?',
 ['I₀','I₀/4','3I₀/4','I₀/2'],4,'Screen position y=d/2; path difference ≈dy/D=d/20=λ/4. Thus I=I₀ cos²(π/4)=I₀/2.'),
9:('Two coherent sources have intensity ratio n. Find (Imax−Imin)/(Imax+Imin) in the interference pattern.',
 ['√n/(n+1)²','2√n/(n+1)²','√n/(n+1)','2√n/(n+1)'],4,'Imax=(√I₁+√I₂)² and Imin=(√I₁−√I₂)²; their difference/sum is 2√(I₁I₂)/(I₁+I₂)=2√n/(n+1).')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-optics-ex2-print-keys.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert mod.PRINTED_KEYS==sec['text_layer_key_candidate'] and set(CODES)==set(range(1,10))==set(CARDS)|set(HELD) and len(mod.PRINTED_KEYS)==31
 idx=json.loads((D/'practice-bank-index.json').read_text());assert idx['chapterCounts']['Physics|Wave Optics']==119 and len(idx['files'])==296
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
  ident=f'physics-wave-optics-pdf-ex2-q{n:03}';assert ident not in ids
  pg=12
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':a,'acceptedCorrect':[a-1],
   'c':'Wave Optics','source':'allen-pdf-wave-optics','section':'ex2','sourcePdf':PDF,'sourcePage':pg,
   'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 2 · Q{n} · PDF p.{pg} · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':pg,'publisher_code':CODES[n],
   'printed_key':a,'chapter':'Wave Optics','stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(x.encode()) for x in opts], 'stem_figures':[],
   'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,
   'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-wave-optics','sourceLabel':'ALLEN PDF · Wave Optics (Exercise II p.12 reviewed)',
  'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':'Wave Optics',
  'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED WAVE OPTICS EXERCISE II P.12 Q1–9; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[12],
  'printed_key_pdf_page':15,'questions':reviews,
  'held_source_questions':{str(n):{'pdf_page':12,'publisher_code':CODES[n],
   'printed_key':mod.PRINTED_KEYS[n-1],'chapter':'Wave Optics','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'new_questions':len(questions),
  'new_ordered_choices':len(questions)*4,'held_questions':sorted(HELD),
  'source_review_file':'data/'+AUDIT,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Wave Optics']+=len(questions)
 for f,obj in [(BANK,bank),(AUDIT,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)]:
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Wave Optics Exercise II p.12: 9 cards, Q10–31 under review; production unverified')
if __name__=='__main__':main()
