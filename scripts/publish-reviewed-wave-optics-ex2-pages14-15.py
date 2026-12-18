#!/usr/bin/env python3
"""One-shot reviewed Wave Optics Exercise II pp.14–15 release from rendered print, Q1–9."""
from pathlib import Path
import hashlib,importlib.util,json,re
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex2z03.json'
AUDIT='pdf-wave-optics-ex2-pages14-15-source-review.json';MANIFEST='pdf-wave-optics-ex2-pages14-15-chapter-manifest.json'
CODES=dict(zip(range(19,32),'WO0192 WO0193 WO0194 WO0195 WO0198 WO0199 WO0201 WO0202 WO0203 WO0204 WO0205 WO0210 WO0211'.split()))
HELD={19:'The interface and direction of incidence are unspecified. Brewster angle is below 45° for incidence from optically denser to rarer medium and above 45° for air-to-denser incidence; the printed key (4) assumes only the latter.'}
CARDS={
20:('In Young’s double-slit experiment, slit separation is halved and screen distance from the slits is doubled. What happens to fringe width?',
 ['One-fourth','Double','Half','Four times'],4,'β=λD/d; doubling D and halving d makes β four times as large.'),
21:('Two coherent waves produce a central interference maximum. What is their phase difference there?',
 ['Zero','π','3π/2','π/2'],1,'At a central maximum the path difference and phase difference are zero (modulo 2π).'),
22:('Why is a large-focal-length, large-aperture objective best suited to an astronomical telescope?',
 ['Large aperture contributes to image quality and visibility','Large objective area improves light gathering','Large aperture improves resolution','All of the above'],4,'The large aperture gathers more light and reduces diffraction-limited angular blur; all three aperture-related statements apply.'),
23:('In Young’s experiment the two slit amplitudes are in the ratio 2:3. If I₀ is the maximum intensity, what is the intensity at path difference λ/3?',
 ['3I₀/25','6I₀/25','7I₀/25','9I₀/25'],3,'I∝2²+3²+2×2×3 cos(2π/3)=7; Imax∝(2+3)²=25. Therefore I=7I₀/25.'),
24:('The angular width of the central single-slit diffraction maximum depends on I: distance between slit and source; II: light wavelength; III: slit width. Which apply?',
 ['I, II','II, III','I, III','I, II, III'],2,'Angular full width ≈2λ/a depends on wavelength and slit width, not source distance.'),
25:('Young’s double-slit pattern has eight fringes in a fixed screen segment at 600 nm. How many fringes appear in the same segment at 400 nm?',
 ['8','9','12','6'],3,'Fringe count is inversely proportional to wavelength: 8×600/400=12.'),
26:('Linearly polarized light of intensity 10 lumen strikes a polarizer. Output intensity is 2.5 lumen. What angle is between polarization direction and polarizer axis?',
 ['75°','30°','45°','60°'],4,'Malus’s law gives cos²θ=2.5/10=1/4, hence θ=60°.'),
27:('In Young’s experiment light frequency is 500 THz, slit separation 0.2 mm and screen distance 1 m. What is the width of ten fringes?',
 ['15 mm','30 mm','3 mm','1.5 mm'],2,'λ=c/f=600 nm and β=λD/d=3 mm; ten fringe spacings occupy 30 mm.'),
28:('Linearly polarized light of intensity I after a polarizer falls on an analyzer at 30° to its axis. What intensity exits?',
 ['I/2','I/3','3I/4','2I/3'],3,'Malus’s law gives Iout=I cos²30°=3I/4.'),
29:('If the screen in Young’s double-slit experiment is moved farther from the slit plane, which change occurs?',
 ['Angular fringe separation increases','Angular fringe separation decreases','Linear fringe separation increases','Linear fringe separation decreases'],3,'Angular spacing λ/d is fixed; linear spacing β=λD/d grows with D.'),
30:('A light ray from air falls at 60° on a glass surface of refractive index √3. What angle is between the reflected and refracted rays?',
 ['60°','90°','120°','30°'],2,'The Brewster angle for glass is arctan√3=60°. Reflected and refracted rays are perpendicular.'),
31:('Young’s double-slit experiment: Statement I says moving the screen away leaves angular fringe separation constant. Statement II says increasing source wavelength decreases angular fringe separation. Which is true?',
 ['Both false','I true, II false','I false, II true','Both true'],2,'Angular spacing λ/d is independent of screen distance and increases with wavelength, so I is true and II false.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-optics-ex2-print-keys.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert mod.PRINTED_KEYS==sec['text_layer_key_candidate'] and set(CODES)==set(range(19,32))==set(CARDS)|set(HELD) and len(mod.PRINTED_KEYS)==31
 idx=json.loads((D/'practice-bank-index.json').read_text());assert idx['chapterCounts']['Physics|Wave Optics']==137 and len(idx['files'])==298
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
  pg=14 if n<=29 else 15
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':a,'acceptedCorrect':[a-1],
   'c':'Wave Optics','source':'allen-pdf-wave-optics','section':'ex2','sourcePdf':PDF,'sourcePage':pg,
   'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 2 · Q{n} · PDF p.{pg} · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':pg,'publisher_code':CODES[n],
   'printed_key':a,'chapter':'Wave Optics','stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(x.encode()) for x in opts], 'stem_figures':[],
   'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,
   'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-wave-optics','sourceLabel':'ALLEN PDF · Wave Optics (Exercise II pp.14–15 reviewed)',
  'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':'Wave Optics',
  'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED WAVE OPTICS EXERCISE II PP.14–15 Q19–31 EXCEPT Q19 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[14,15],
  'printed_key_pdf_page':15,'questions':reviews,
  'held_source_questions':{str(n):{'pdf_page':14 if n<=29 else 15,'publisher_code':CODES[n],
   'printed_key':mod.PRINTED_KEYS[n-1],'chapter':'Wave Optics','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'new_questions':len(questions),
  'new_ordered_choices':len(questions)*4,'held_questions':sorted(HELD),
  'source_review_file':'data/'+AUDIT,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Wave Optics']+=len(questions)
 for f,obj in [(BANK,bank),(AUDIT,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)]:
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Wave Optics Exercise II pp.14–15: 12 cards, Q19 held; Exercise II reviewed; production unverified')
if __name__=='__main__':main()
