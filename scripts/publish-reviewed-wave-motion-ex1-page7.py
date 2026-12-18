#!/usr/bin/env python3
"""Review rendered Wave Motion Exercise I p.7 Q53–63; source-check beats and stationary-wave modes."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - WAVE MOTION (1).pdf'
REVIEW='pdf-wave-motion-ex1-page7-source-review.json';MANIFEST='pdf-wave-motion-ex1-page7-chapter-manifest.json'
CHAPTERS={'Waves':'physics-waves-allen-pdf-wave-motion-ex1z06.json'}
CODES={53:'WM0054',54:'WM0099',55:'WM0056',56:'WM0057',57:'WM0058',58:'WM0059',59:'WM0060',60:'WM0061',61:'WM0065',62:'WM0066',63:'WM0074'}
FIGURES={}
def fig(name):return f'pdf-figures/physics-wave-motion-ex1-{name}.png'
HELD={}
CARDS={
53:('Two equal-amplitude, nearly equal-frequency progressive waves produce beats. What is maximum intensity divided by intensity of either single wave?',
 ['3','1','4','2'],3,'At constructive maximum amplitudes sum to 2a, so intensity is (2a)²/a²=4 times single-wave intensity.'),
54:('Waves x₁=10sin(404πt−5πx) and x₂=10sin(400πt−5πx) sound together. What beat rate results?',
 ['4/s','1/s','3/s','2/s'],4,'Their frequencies are 202 Hz and 200 Hz, so beat frequency is 2 Hz.'),
55:('Two equal-amplitude, equal-frequency waves have a resultant with the same amplitude as either constituent. What is their phase difference among the choices?',
 ['π/6','2π/3','3π/4','π/4'],2,'Resultant amplitude=2a|cos(Δφ/2)|=a; Δφ=2π/3 is the listed solution.'),
56:('Two sources oscillate at 256 Hz and 258 Hz. What is the time between successive beat maxima?',
 ['1 s','0.5 s','2 ms','None'],2,'Beat frequency is |258−256|=2 Hz; adjacent major maxima are 1/2 s apart.'),
57:('Waves Y₁=4sin(500πt), Y₂=2sin(506πt) superpose. How many beats occur each minute?',
 ['3','360','180','60'],3,'Frequencies are 250 and 253 Hz, yielding 3 beats/s, or 180 beats/min.'),
58:('When two progressive waves destructively interfere at a point, which features coincide?',
 ['Crest with crest','Trough of one with crest of the other','Resultant intensity equals the difference of individual intensities','Resultant amplitude is the sum of individual amplitudes'],2,'A crest meeting a trough gives opposing displacements and destructive interference.'),
59:('A uniform string of length L and mass M fixed at both ends is under tension T. What is its fundamental frequency?',
 ['(1/2)√(T/(ML))','(1/(2L))√(T/M)','(1/2)√(T/M)','(1/2)√(M/(LT))'],1,'Linear density μ=M/L, so f=(1/(2L))√(T/μ)=(1/2)√(T/(ML)).'),
60:('Transverse speed on a string is 700 cm/s. For a 2 m length fixed at both ends, what is fundamental resonance frequency?',
 ['7/2 Hz','7/4 Hz','14 Hz','2/7 Hz'],2,'v=7 m/s and f=v/(2L)=7/(2×2)=7/4 Hz.'),
61:('A wave y=a cos(ωt−kx) is superposed with another wave to form a standing wave with a node at x=0. Which is the other wave?',
 ['a sin(ωt+kx)','−a cos(ωt−kx)','−a cos(ωt+kx)','−a sin(ωt−kx)'],3,'A counterpropagating wave −a cos(ωt+kx) cancels the incident displacement at x=0 for all t.'),
62:('For y=5sin(πx/2)cos(4πt), with x measured in centimetres, what is distance between consecutive nodes?',
 ['2 cm','4 cm','8 cm','16 cm'],1,'sin(πx/2)=0 at x=2n cm, so adjacent nodes differ by 2 cm.'),
63:('A 100 Hz wave reflects from a fixed string end. The next standing-wave node is 10 cm from the end. What is wave speed?',
 ['5 m/s','10 m/s','20 m/s','40 m/s'],3,'Node separation λ/2=10 cm, hence λ=0.2 m and v=fλ=20 m/s.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-motion-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==100
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==335 and idx['chapterCounts']['Physics|Waves']==99
 assert set(CODES)==set(range(53,64))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[6].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
   'c':chapter,'source':'allen-pdf-wave-motion','section':'ex1','sourcePdf':PDF,'sourcePage':7,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.7 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':7,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED WAVE MOTION EXERCISE I PDF P.7 Q53–63; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[7],
  'printed_key_pdf_page':11,'questions':review,'held_source_questions':{str(n):{'pdf_page':7,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Wave Motion Exercise I p.7: eleven cards, beats and standing waves; production unverified')
if __name__=='__main__':main()
