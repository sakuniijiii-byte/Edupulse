#!/usr/bin/env python3
"""Review rendered Wave Motion Exercise II p.12 Q1–8; source-read organ-pipe and beating keys."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - WAVE MOTION (1).pdf'
REVIEW='pdf-wave-motion-ex2-page12-source-review.json';MANIFEST='pdf-wave-motion-ex2-page12-chapter-manifest.json'
CHAPTERS={'Waves':'physics-waves-allen-pdf-wave-motion-ex2z01.json'}
CODES=dict(zip(range(1,9),'WM0152 WM0153 WM0155 WM0157 WM0161 WM0162 WM0163 WM0164'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-wave-motion-ex2-{name}.png'
HELD={}
CARDS={
1:('A uniform string is divided into three lengths with individual fixed-end fundamental frequencies n₁, n₂ and n₃ at the same tension. How is the original fundamental n related?',
 ['1/n=1/n₁+1/n₂+1/n₃','1/√n=1/√n₁+1/√n₂+1/√n₃','√n=√n₁+√n₂+√n₃','n=n₁+n₂+n₃'],1,'At common wave speed f=v/(2L), so segment lengths add: 1/n=∑1/nᵢ.'),
2:('How many natural resonances below 1250 Hz has an 85 cm air pipe closed at one end if sound speed is 340 m/s?',
 ['4','5','7','6'],4,'Fundamental f=340/(4×0.85)=100 Hz. Odd harmonics below 1250 are 100,300,500,700,900,1100 Hz: six.'),
3:('A closed pipe of length 20 cm has fundamental equal to the second overtone of an open–open pipe. What is the open pipe length?',
 ['100 cm','120 cm','140 cm','80 cm'],2,'Closed fundamental=v/(4×0.2)=v/0.8; open second overtone=3v/(2L). Equating gives L=1.2 m.'),
4:('A string between fixed points 75 cm apart resonates at 315 and 420 Hz with no other resonance between. What is its lowest resonance frequency?',
 ['105 Hz','155 Hz','205 Hz','10.5 Hz'],1,'Adjacent string harmonics differ by the fundamental frequency: 420−315=105 Hz.'),
5:('A uniform vertical rope of mass m₁ supports a block m₂ at its lower end. At the lower end a pulse has wavelength λ₁. What is wavelength λ₂ at the top divided by λ₁?',
 ['√(m₁/m₂)','√((m₁+m₂)/m₂)','√(m₂/m₁)','√((m₁+m₂)/m₁)'],2,'Pulse frequency is unchanged; wavelength scales with wave speed √(T/μ). Bottom tension is m₂g, top tension (m₁+m₂)g.'),
6:('For an air column open at one end and closed at the other, the first resonance is at 50 cm. What is the next resonance length?',
 ['66.7 cm','100 cm','150 cm','200 cm'],3,'The shortest length λ/4=50 cm; the next is 3λ/4=150 cm.'),
7:('An open pipe’s second overtone has the same frequency as the first overtone of a closed pipe of length L. What is the open pipe length?',
 ['L/2','4L','L','2L'],4,'Open second overtone is 3v/(2Lopen); closed first overtone 3v/(4L). Equating gives Lopen=2L.'),
8:('Three equal-amplitude sound waves with frequencies n−1, n and n+1 Hz interfere. How many intensity beats occur per second?',
 ['3','2','1','4'],2,'Their sum is [1+2cos(2πt)]cos(2πnt). Its magnitude has two local maxima per second (one large, one smaller), yielding two beats.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-motion-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==21
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==328 and idx['chapterCounts']['Physics|Waves']==27
 assert set(CODES)==set(range(1,9))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[11].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  ident=f'physics-wave-motion-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-wave-motion','section':'ex2','sourcePdf':PDF,'sourcePage':12,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.12 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':12,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED WAVE MOTION EXERCISE II PDF P.12 Q1–8; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[12],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':12,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Oscillations','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-wave-motion','sourceLabel':'ALLEN PDF · Wave Motion (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Wave Motion Exercise II p.12: eight source-reviewed cards; production unverified')
if __name__=='__main__':main()
