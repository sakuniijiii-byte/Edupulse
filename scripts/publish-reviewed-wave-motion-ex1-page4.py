#!/usr/bin/env python3
"""Review rendered Wave Motion Exercise II p.4 Q22–29; retain source rope profile at A and B."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - WAVE MOTION (1).pdf'
REVIEW='pdf-wave-motion-ex1-page4-source-review.json';MANIFEST='pdf-wave-motion-ex1-page4-chapter-manifest.json'
CHAPTERS={'Waves':'physics-waves-allen-pdf-wave-motion-ex1z03.json'}
CODES={n:f'WM{n+1:04}' for n in range(22,30)}
FIGURES={'q23-rope-profile':((108,448,222,532),'6d01732e1b1e7495d8e2186032a9e6f6aae5f903be6ffb58925d26d5f765d7d1')}
def fig(name):return f'pdf-figures/physics-wave-motion-ex1-{name}.png'
HELD={}
CARDS={
22:('Traveling string waves are y₁=(2 cm)sin(3x−6t), y₂=(3 cm)sin(4x−12t) and y₃=(4 cm)sin(5x−11t), with x in metres and t in seconds. Which has greatest propagation speed and which has greatest maximum transverse particle speed?',
 ['Wave 1 for both','Wave 2 propagates fastest; wave 1 particles fastest','Wave 3 for both','Wave 2 propagates fastest; wave 3 particles fastest'],4,'Propagation speeds ω/k are 2,3,2.2 m/s. Maximum transverse particle speeds Aω are 12,36,44 cm/s, respectively.'),
23:('In the source snapshot a rope wave travels from left to right. At point A the profile rises across zero; at B it falls across zero. Which pair of statements is true?',
 ['Phase at A exceeds B; A moves upward','Phase at A exceeds B; B moves upward','Phase at B exceeds A; A moves upward','Phase at B exceeds A; B moves upward'],2,'For a right-going wave y=f(x−vt), instantaneous velocity is −v times spatial slope. Thus B moves up and A down. With phase ωt−kx, A (left) has greater phase than B.'),
24:('A string of linear density 1.3×10⁻⁴ kg/m carries y=0.021sin(x+30t), with x in metres. What is its tension?',
 ['1.17×10⁻² N','1.17×10⁻¹ N','1.17×10⁻³ N','None'],2,'ω=30 rad/s and k=1 rad/m, so speed=30 m/s. Tension μv²=1.3×10⁻⁴×900=0.117 N.'),
25:('For an ideal gas at constant temperature, how does sound speed depend on atmospheric pressure?',
 ['Proportional to pressure','Proportional to pressure squared','Proportional to square root of pressure','Independent of pressure'],4,'v=√(γP/ρ). At fixed ideal-gas temperature, P and ρ vary together; v=√(γRT/M), independent of pressure.'),
26:('At room temperature sound speed in pure oxygen is V. How does it compare with speed in a mixture of hydrogen and oxygen?',
 ['Mixture speed less than V','Mixture speed more than V','Same speed','Nothing can be said'],2,'Adding light hydrogen lowers mean molar mass, increasing speed √(γRT/M) relative to pure oxygen.'),
27:('On what material properties does sound speed in a gas depend?',
 ['Only wavelength','Density and elasticity','Intensity','Amplitude and frequency'],2,'The speed is the square root of elastic modulus divided by density.'),
28:('If a sound wave’s displacement amplitude doubles while frequency becomes one quarter at the same point, how does its intensity change?',
 ['Doubles','Halves','Becomes one quarter','Unchanged'],3,'In the same medium intensity ∝A²ω²; factor 2²×(1/4)²=1/4.'),
29:('Sound passes from water (1450 m/s) into air (330 m/s). What happens to frequency and wavelength?',
 ['Both unchanged','Frequency unchanged, wavelength increases','Frequency unchanged, wavelength decreases','Frequency increases, wavelength decreases'],3,'Frequency is continuous at the interface. Wavelength=v/f decreases in the slower air.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-motion-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==100
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==332 and idx['chapterCounts']['Physics|Waves']==68
 assert set(CODES)==set(range(22,30))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[3].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Waves'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-wave-motion-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig('q23-rope-profile')] if n==23 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-wave-motion','section':'ex1','sourcePdf':PDF,'sourcePage':4,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.4 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':4,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED WAVE MOTION EXERCISE I PDF P.4 Q22–29; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[4],
  'printed_key_pdf_page':11,'questions':review,'held_source_questions':{str(n):{'pdf_page':4,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Oscillations','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-wave-motion','sourceLabel':'ALLEN PDF · Wave Motion (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Wave Motion Exercise I p.4: eight cards, source rope profile; production unverified')
if __name__=='__main__':main()
