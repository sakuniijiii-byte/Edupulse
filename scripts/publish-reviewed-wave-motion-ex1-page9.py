#!/usr/bin/env python3
"""Review rendered Wave Motion Exercise I p.9 Q75–87; hold underdetermined plucked-string mode."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - WAVE MOTION (1).pdf'
REVIEW='pdf-wave-motion-ex1-page9-source-review.json';MANIFEST='pdf-wave-motion-ex1-page9-chapter-manifest.json'
CHAPTERS={'Waves':'physics-waves-allen-pdf-wave-motion-ex1z08.json'}
CODES=dict(zip(range(75,88),'WM0090 WM0093 WM0094 WM0095 WM0096 WM0098 WM0062 WM0063 WM0067 WM0068 WM0069 WM0070 WM0071'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-wave-motion-ex1-{name}.png'
HELD={80:'The wire has fundamental 100 Hz, but merely plucking it 25 cm from an end excites multiple normal modes (including 100 and 200 Hz); the stem gives no constraint selecting the second harmonic as the sole emitted note. Printed key (3) 200 Hz is not uniquely determined by pluck position.'}
CARDS={
75:('A piano string is at 10 N tension. What tension doubles its fundamental frequency?',
 ['10 N','20 N','40 N','80 N'],3,'At fixed length and linear density, f∝√T; doubling f requires four times tension, 40 N.'),
76:('If length, tension and diameter of a fixed-material sonometer wire are each tripled, how does its fundamental frequency n change?',
 ['n/√3','n/3','n√3','n/(3√3)'],4,'f∝√T/(Ld). The change factor is √3/(3×3)=1/(3√3).'),
77:('A 50 cm string has fundamental frequency 800 Hz. At fixed tension and mass per length, what length produces 1000 Hz?',
 ['62.5 cm','50 cm','40 cm','37.5 cm'],3,'Frequency inversely scales with vibrating length, so Lnew=50×800/1000=40 cm.'),
78:('Four identical wires have tension ratio 1:4:9:16. What is the ratio of their fundamental frequencies?',
 ['1:2:3:4','16:9:4:1','1:4:9:16','4:3:2:1'],1,'Frequency scales as the square root of tension: 1:2:3:4.'),
79:('A transverse string displacement is y=cos(2πx/λ)cos(2πνt). What kind of wave is represented?',
 ['Transverse progressive','Longitudinal progressive','Longitudinal stationary','Transverse stationary'],4,'Separated spatial and temporal factors make fixed nodes and antinodes; y is transverse displacement, giving a transverse standing wave.'),
81:('At fixed organ-pipe length, what does increased air temperature do to its resonance frequency?',
 ['Increases','Decreases','Unchanged','Cannot say'],1,'Sound speed grows with √absolute temperature, so fixed-length pipe frequencies rise.'),
82:('As a vessel fills with water, what happens to the fundamental vibration frequency of its air column?',
 ['Decreases','Increases','Depends on water purity','Unchanged'],2,'The air-column length decreases, raising frequency for its corresponding resonant mode.'),
83:('A closed resonance tube has end correction 1 cm and lowest physical resonance length 15 cm. What is its next resonant physical length?',
 ['36 cm','45 cm','46 cm','47 cm'],4,'Effective first length 15+1=16 cm=λ/4. Effective second is 3×16=48 cm; subtract end correction to get 47 cm.'),
84:('A closed organ pipe has fundamental n. What ratio do its next three overtones have?',
 ['2:3:4','3:4:5','3:7:11','3:5:7'],4,'A closed pipe permits odd harmonics n,3n,5n,7n; the next three are 3:5:7.'),
85:('An organ pipe closed at one end has fundamental 512 Hz. If opened at both ends at the same length, what fundamental is possible?',
 ['1024 Hz','512 Hz','256 Hz','128 Hz'],1,'A closed pipe has f=v/(4L), open f=v/(2L), twice the original: 1024 Hz.'),
86:('What is the shortest length of a one-end-closed air column resonant at 264 Hz when sound speed is 330 m/s (neglect end correction)?',
 ['31.25 cm','62.50 cm','110 cm','125 cm'],1,'First closed-tube resonance L=v/(4f)=330/(4×264)=0.3125 m.'),
87:('An air pipe closed at one end has length 1 m and sound speed 320 m/s, neglecting end corrections. Which listed frequencies can resonate: a 80 Hz, b 240 Hz, c 500 Hz, d 400 Hz?',
 ['a','a,b','a,b,d','a,d'],3,'Fundamental v/(4L)=80 Hz; odd multiples 80,240,400... resonate, but 500 does not.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-motion-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==100
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==337 and idx['chapterCounts']['Physics|Waves']==121
 assert set(CODES)==set(range(75,88))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[8].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
   'c':chapter,'source':'allen-pdf-wave-motion','section':'ex1','sourcePdf':PDF,'sourcePage':9,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.9 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':9,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED WAVE MOTION EXERCISE I PDF P.9 Q75–87 EXCEPT Q80 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[9],
  'printed_key_pdf_page':11,'questions':review,'held_source_questions':{str(n):{'pdf_page':9,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Wave Motion Exercise I p.9: twelve cards, Q80 held for unspecified plucked modes; production unverified')
if __name__=='__main__':main()
