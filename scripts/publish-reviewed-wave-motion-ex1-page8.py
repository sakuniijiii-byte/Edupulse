#!/usr/bin/env python3
"""Review rendered Wave Motion Exercise I p.8 Q64–74; source-check stationary string and tension keys."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - WAVE MOTION (1).pdf'
REVIEW='pdf-wave-motion-ex1-page8-source-review.json';MANIFEST='pdf-wave-motion-ex1-page8-chapter-manifest.json'
CHAPTERS={'Waves':'physics-waves-allen-pdf-wave-motion-ex1z07.json'}
CODES=dict(zip(range(64,75),'WM0075 WM0076 WM0077 WM0078 WM0079 WM0080 WM0081 WM0083 WM0085 WM0086 WM0089'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-wave-motion-ex1-{name}.png'
HELD={}
CARDS={
64:('A stationary wave has Y=A sin(100t)cos(0.01x). What is the speed of its standing-wave pattern?',
 ['1 m/s','10² m/s','10⁴ m/s','Zero'],4,'A standing-wave pattern has fixed nodes and antinodes, hence zero pattern propagation speed (the constituent traveling waves do move).'),
65:('If a sonometer string’s tension increases fourfold, how does its fundamental frequency change?',
 ['Fourfold','One quarter','Doubles','Halves'],3,'f∝√T for unchanged length and linear density; √4=2.'),
66:('A sonometer resonant with a fork uses a 1 kg hanging mass on Earth. Moon gravity is Earth’s divided by six. What hanging mass restores the same frequency?',
 ['1 kg','√6 kg','6 kg','36 kg'],3,'The same string tension requires Mmoon gmoon=Mearth gearth, so Mmoon=6 kg.'),
67:('A 10 m fixed string has five vibrating segments and wave speed 20 m/s. What is its oscillation frequency?',
 ['10 Hz','5 Hz','4 Hz','2 Hz'],2,'Five segments each span λ/2, so λ=2L/5=4 m and f=v/λ=5 Hz.'),
68:('A standing wave has three nodes and two antinodes across a span of 1.21 Å. What is its wavelength?',
 ['1.21 Å','2.42 Å','0.605 Å','4.84 Å'],1,'Three successive nodes enclose two half-wavelength segments: total length one wavelength, 1.21 Å.'),
69:('A string at tension 129.6 N makes 10 beats/s with a fork. Increasing tension to 160 N brings unison. What is fork frequency?',
 ['100 Hz','50 Hz','150 Hz','200 Hz'],1,'At old tension f_old/f_fork=√(129.6/160)=0.9. Difference is 0.1 f_fork=10 Hz, so f_fork=100 Hz.'),
70:('To double a string’s vibration frequency with length and density fixed, how must its tension change?',
 ['Halve','Triple','Quadruple','Eightfold'],3,'Frequency scales as √tension, so doubling frequency requires fourfold tension.'),
71:('Why is a standing wave called stationary?',
 ['Its particles never move','Particles do not execute SHM','There is no net energy flow along the wave','Interference cannot occur'],3,'Counterpropagating waves make stationary nodes with zero net longitudinal transfer of energy.'),
72:('A sonometer string is tensioned by a hanging mass M. What happens to its fundamental frequency if the mass is completely immersed in water without touching the container?',
 ['Increases','Constant','Decreases','Cannot say'],3,'Buoyancy reduces apparent weight and string tension; f∝√T therefore decreases.'),
73:('For the second harmonic on a string of length ℓ fixed at both ends, where should it be plucked and lightly touched to establish the mode?',
 ['Pluck at ℓ/2, touch at 3ℓ/4','Pluck at ℓ/2, touch at ℓ/4','Pluck at ℓ/4, touch at 3ℓ/4','Pluck at ℓ/4, touch at ℓ/2'],4,'The second harmonic has its interior node at ℓ/2 and antinodes at ℓ/4 and 3ℓ/4.'),
74:('A sonometer string’s tension and diameter are doubled while material density is halved. How does its fundamental frequency n change?',
 ['n/4','√2 n','n','n/√2'],3,'Linear density ∝material density×diameter², so it doubles: (1/2)×2²=2. Tension also doubles, leaving √(T/μ) and frequency unchanged.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-motion-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==100
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==336 and idx['chapterCounts']['Physics|Waves']==110
 assert set(CODES)==set(range(64,75))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[7].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-wave-motion','section':'ex1','sourcePdf':PDF,'sourcePage':8,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.8 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':8,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED WAVE MOTION EXERCISE I PDF P.8 Q64–74; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[8],
  'printed_key_pdf_page':11,'questions':review,'held_source_questions':{str(n):{'pdf_page':8,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Waves','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Wave Motion Exercise I p.8: eleven cards, standing strings and tension; production unverified')
if __name__=='__main__':main()
