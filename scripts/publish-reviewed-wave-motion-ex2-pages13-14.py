#!/usr/bin/env python3
"""Review rendered Wave Motion Exercise II pp.13–14 Q9–21; source-read resonance and string fundamentals."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - WAVE MOTION (1).pdf'
REVIEW='pdf-wave-motion-ex2-pages13-14-source-review.json';MANIFEST='pdf-wave-motion-ex2-pages13-14-chapter-manifest.json'
CHAPTERS={'Waves':'physics-waves-allen-pdf-wave-motion-ex2z02.json'}
CODES=dict(zip(range(9,22),'WM0170 WM0173 WM0174 WM0251 WM0252 WM0253 WM0254 WM0255 WM0256 WM0257 WM0258 WM0259 WM0260'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-wave-motion-ex2-{name}.png'
HELD={}
CARDS={
9:('A closed–open tube has nearest harmonics at 220 and 260 Hz. What is its fundamental?',
 ['20 Hz','30 Hz','40 Hz','10 Hz'],1,'Adjacent odd harmonics are separated by twice the fundamental, so f₀=(260−220)/2=20 Hz.'),
10:('A variable-length closed air column resonates with a 320 Hz fork at successive lengths 20 cm and 73 cm. What is sound speed?',
 ['330 m/s','339 m/s','350 m/s','300 m/s'],2,'Length difference=53 cm=λ/2, so λ=1.06 m and v=320×1.06≈339 m/s.'),
11:('The fundamental of an open–open pipe equals the third harmonic of a closed pipe of length 20 cm. What is the open pipe length?',
 ['13.2 cm','8 cm','12.5 cm','16 cm'],1,'v/(2Lopen)=3v/(4×0.2); Lopen≈0.133 m, nearest 13.2 cm.'),
12:('An 800 Hz fork resonates in a closed water-column tube at successive lengths 9.75 cm, 31.25 cm and 52.75 cm. What is sound speed?',
 ['500 m/s','156 m/s','344 m/s','172 m/s'],3,'Adjacent length difference=21.5 cm=λ/2; λ=43 cm and v=800×0.43=344 m/s.'),
13:('Strings A and B give six beats/s. When B’s tension is decreased slightly, beats increase to seven. If A is 530 Hz, what was B’s initial frequency?',
 ['537 Hz','523 Hz','524 Hz','536 Hz'],3,'B was already below A so lowering its pitch increases the beat count. B=530−6=524 Hz.'),
14:('A 90 cm string has fundamental frequency 120 Hz. To obtain fundamental 180 Hz at fixed tension, to what length should it be pressed?',
 ['75 cm','60 cm','45 cm','80 cm'],2,'Fundamental frequency inversely scales with vibrating length: Lnew=90×120/180=60 cm.'),
15:('Same-material strings A and B have lengths 2L and 3L, radii 3r and 2r and the same tension. A vibrates at its fundamental, B at its second overtone. What is fA:fB?',
 ['1:2','1:3','1:4','2:3'],2,'Wave speeds are inversely proportional to radii, so vA/vB=2/3. fA=vA/(4L) and fB=3vB/(6L)=vB/(2L), yielding 1:3.'),
16:('A pipe produces notes at 255, 425 and 595 Hz. What is its fundamental and pipe type?',
 ['85 Hz, open','17 Hz, closed','51 Hz, open','85 Hz, closed'],4,'The notes are the third, fifth and seventh odd harmonics of 85 Hz, characteristic of a closed pipe.'),
17:('If a string’s tension doubles, what is its initial-to-final transverse-wave speed ratio?',
 ['√2:1','1:√2','1:2','1:1'],2,'String wave speed v=√(T/μ); doubling tension multiplies speed by √2.'),
18:('A string of length L fixed at both ends vibrates in its second harmonic. If antinode amplitude is 2 mm, what is the particle amplitude at L/8 from one fixed end?',
 ['4 mm','√2 mm','2√3 mm','2√2 mm'],2,'Second-harmonic envelope is 2 mm×|sin(2πx/L)|. At x=L/8 the sine is √2/2, giving √2 mm.'),
19:('An organ pipe with the same gas has fundamental 400 Hz at 27°C. What is its fundamental at 90°C?',
 ['420 Hz','440 Hz','484 Hz','512 Hz'],2,'Sound speed varies as √absolute temperature. 400√(363/300)≈440 Hz.'),
20:('What is the ratio of fundamental frequencies of equal-length open and closed pipes?',
 ['2:1','1:3','3:1','1:2'],1,'Open f₀=v/(2L), closed f₀=v/(4L); open:closed=2:1.'),
21:('The fourth overtone of a closed pipe matches the third overtone of an open pipe. What is closed-pipe length divided by open-pipe length?',
 ['8:9','9:7','9:8','7:9'],3,'Closed fourth overtone=9v/(4Lc); open third overtone=4v/(2Lo)=2v/Lo. Equating gives Lc/Lo=9/8.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-motion-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==21
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==329 and idx['chapterCounts']['Physics|Waves']==35
 assert set(CODES)==set(range(9,22))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
   'c':chapter,'source':'allen-pdf-wave-motion','section':'ex2','sourcePdf':PDF,'sourcePage':13 if n<=17 else 14,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.{13 if n<=17 else 14} · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':13 if n<=17 else 14,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED WAVE MOTION EXERCISE II PDF PP.13–14 Q9–21; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[13,14],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':13 if n<=17 else 14,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Wave Motion Exercise II pp.13–14: thirteen source-reviewed cards; Exercise II reviewed; production unverified')
if __name__=='__main__':main()
