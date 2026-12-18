#!/usr/bin/env python3
"""One-shot reviewed Wave Optics Exercise II p.13 release from rendered print, Q1–9."""
from pathlib import Path
import hashlib,importlib.util,json,re
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex2z02.json'
AUDIT='pdf-wave-optics-ex2-page13-source-review.json';MANIFEST='pdf-wave-optics-ex2-page13-chapter-manifest.json'
CODES=dict(zip(range(10,19),'WO0142 WO0147 WO0148 WO0152 WO0153 WO0154 WO0188 WO0189 WO0190'.split()))
HELD={}
CARDS={
10:('A linear aperture 0.02 cm wide is placed just in front of a lens of focal length 60 cm. Parallel light of wavelength 5×10⁻⁵ cm illuminates it normally. What is the distance from the screen centre to the first dark diffraction band?',
 ['0.20 cm','0.15 cm','0.10 cm','0.25 cm'],2,'First minimum in the focal plane is at y=fλ/a=60×5×10⁻⁵/0.02=0.15 cm.'),
11:('Young’s experiment is first performed in air and then in a medium. The eighth bright fringe in the medium coincides with the fifth dark fringe in air. The medium’s refractive index is approximately:',
 ['1.59','1.69','1.78','1.25'],3,'With the printed fringe indexing, ybright=8βmedium=8βair/μ and yfifth-dark=(9/2)βair. Therefore μ=16/9≈1.78.'),
12:('Polaroids P₁ and P₂ have perpendicular axes. Unpolarized light of intensity I₀ falls on P₁. A third polaroid P₃ between them makes 45° with P₁. What is the intensity after P₂?',
 ['I₀/4','I₀/8','I₀/16','I₀/2'],2,'P₁ transmits I₀/2. Successive 45° Malus-law factors of 1/2 at P₃ and P₂ yield I₀/8.'),
13:('Unpolarized light from air strikes a material of refractive index μ at an angle for which reflected and refracted rays are perpendicular. Which statement is correct?',
 ['Reflected electric vector is parallel to the plane of incidence','Reflected electric vector is perpendicular to the plane of incidence','Incidence angle is sin⁻¹(1/μ)','Incidence angle is tan⁻¹(1/μ)'],2,'At Brewster’s angle the reflected ray is plane polarized with electric vector perpendicular to the plane of incidence; tan iB=μ.'),
14:('In Young’s experiment slit spacing is 2 mm, wavelength is 5896 Å and screen distance 100 cm. The angular fringe width is 0.20°. What slit spacing gives 0.21° with unchanged wavelength and screen distance?',
 ['1.8 mm','1.9 mm','2.1 mm','1.7 mm'],2,'Angular fringe width λ/d is inverse in d. New d=2(0.20/0.21) mm≈1.9 mm.'),
15:('An astronomical refracting telescope needs both large angular magnification and high angular resolution. Which objective is suitable?',
 ['Small focal length and large diameter','Large focal length and small diameter','Large focal length and large diameter','Small focal length and small diameter'],3,'Magnification grows with objective focal length and diffraction-limited angular resolution improves with objective diameter.'),
16:('In a double-slit experiment with 400 nm light, the angular fringe width is 0.2°. What will the angular fringe width be when the entire apparatus is immersed in water of refractive index 4/3?',
 ['0.266°','0.15°','0.05°','0.1°'],2,'The wavelength and fringe angular width decrease by μ=4/3, giving 0.2°×3/4=0.15°.'),
17:('In Young’s double-slit experiment with no initial phase difference, the path difference at the fifth dark minimum is:',
 ['5λ/2','10λ/2','9λ/2','11λ/2'],3,'The nth dark fringe has path difference (n−1/2)λ; n=5 gives 9λ/2.'),
18:('The angular width of the central Fraunhofer diffraction maximum is θ₀ for 6000 Å light. What wavelength reduces the angular width by 30% with the same slit?',
 ['1800 Å','4200 Å','6000 Å','420 Å'],2,'For a fixed slit, angular width scales as λ; new wavelength is 0.70×6000 Å=4200 Å.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-optics-ex2-print-keys.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert mod.PRINTED_KEYS==sec['text_layer_key_candidate'] and set(CODES)==set(range(10,19))==set(CARDS)|set(HELD) and len(mod.PRINTED_KEYS)==31
 idx=json.loads((D/'practice-bank-index.json').read_text());assert idx['chapterCounts']['Physics|Wave Optics']==128 and len(idx['files'])==297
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
  pg=13
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':a,'acceptedCorrect':[a-1],
   'c':'Wave Optics','source':'allen-pdf-wave-optics','section':'ex2','sourcePdf':PDF,'sourcePage':pg,
   'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 2 · Q{n} · PDF p.{pg} · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':pg,'publisher_code':CODES[n],
   'printed_key':a,'chapter':'Wave Optics','stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(x.encode()) for x in opts], 'stem_figures':[],
   'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,
   'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-wave-optics','sourceLabel':'ALLEN PDF · Wave Optics (Exercise II p.13 reviewed)',
  'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':'Wave Optics',
  'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED WAVE OPTICS EXERCISE II P.13 Q10–18; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[13],
  'printed_key_pdf_page':15,'questions':reviews,
  'held_source_questions':{str(n):{'pdf_page':13,'publisher_code':CODES[n],
   'printed_key':mod.PRINTED_KEYS[n-1],'chapter':'Wave Optics','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'new_questions':len(questions),
  'new_ordered_choices':len(questions)*4,'held_questions':sorted(HELD),
  'source_review_file':'data/'+AUDIT,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Wave Optics']+=len(questions)
 for f,obj in [(BANK,bank),(AUDIT,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)]:
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Wave Optics Exercise II p.13: 9 cards, Q19–31 under review; production unverified')
if __name__=='__main__':main()
