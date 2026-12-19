#!/usr/bin/env python3
"""Review rendered Wave Motion Exercise I pp.10–11 Q88–100; finish source checking open and closed pipes."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - WAVE MOTION (1).pdf'
REVIEW='pdf-wave-motion-ex1-pages10-11-source-review.json';MANIFEST='pdf-wave-motion-ex1-pages10-11-chapter-manifest.json'
CHAPTERS={'Waves':'physics-waves-allen-pdf-wave-motion-ex1z09.json'}
CODES=dict(zip(range(88,101),'WM0072 WM0082 WM0088 WM0091 WM0092 WM0097 WM0055 WM0100 WM0101 WM0102 WM0103 WM0105 WM0106'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-wave-motion-ex1-{name}.png'
HELD={}
CARDS={
88:('At sound speed 330 m/s, what is fundamental of an open–open organ pipe 0.3 m long?',
 ['200 Hz','550 Hz','300 Hz','275 Hz'],2,'f₀=v/(2L)=330/0.6=550 Hz.'),
89:('A one-end-closed air column has shortest resonance length 50 cm. What is its next resonant length, neglecting end correction?',
 ['250 cm','200 cm','150 cm','100 cm'],3,'Next closed-pipe resonance is three times the first length: 150 cm.'),
90:('A closed pipe resonates with a 260 Hz fork at sound speed 330 m/s. Which listed air-column length is the first resonance?',
 ['35.7 cm','31.7 cm','12.5 cm','62.5 cm'],2,'First closed-pipe length v/(4f)=330/1040≈31.7 cm.'),
91:('A 330 Hz sound wave reflects normally at a rigid wall, with speed 330 m/s. What minimum distance from the wall has maximum air-particle motion?',
 ['0.25 m','0.125 m','1 m','0.5 m'],1,'Rigid wall is a displacement node; first displacement antinode is λ/4=(330/330)/4=0.25 m away.'),
92:('An open organ pipe 33 cm long resonates at 1000 Hz with sound speed 330 m/s. Which mode is it?',
 ['Fundamental','First overtone','Second overtone','Fourth overtone'],2,'Open-pipe fundamental v/(2L)=330/(0.66)=500 Hz. 1000 Hz is its second harmonic, the first overtone.'),
93:('For sound speed V, what is shortest length of a one-end-closed pipe resonating at frequency n?',
 ['V/(2n)','V/(4n)','4n/V','2n/V'],2,'Closed-pipe fundamental has wavelength 4L, so L=V/(4n).'),
94:('Two closed organ pipes of lengths 0.750 m and 0.770 m produce 3 beats/s at their fundamentals. What sound speed follows?',
 ['350.5 m/s','335.5 m/s','346.5 m/s','None'],3,'3=(v/4)(1/0.750−1/0.770), yielding v≈346.5 m/s.'),
95:('At sound speed 350 m/s, what shortest open–open tube length resonates with a 350 Hz fork?',
 ['50 cm','100 cm','75 cm','25 cm'],1,'For the open-pipe fundamental L=v/(2f)=350/700=0.50 m.'),
96:('A 60 kHz underwater sonar beam transmits sound into air of speed 330 m/s. What frequency and wavelength does the sound have in air?',
 ['5.5 mm, 60 kHz','3.30 m, 60 kHz','5.5 mm, 30 kHz','5.5 mm, 80 kHz'],1,'Frequency remains 60 kHz at the boundary; λair=330/60000 m=5.5 mm.'),
97:('A one-end-closed organ pipe has fundamental 1500 Hz. Assuming normal human hearing extends to 20 kHz, how many overtones can be heard?',
 ['14','13','6','9'],3,'Closed pipe odd harmonics 3,5,7,9,11,13 times 1500 Hz are at most 19500 Hz. These are six overtones above the fundamental.'),
98:('A 1 m closed organ pipe has sound speed 320 m/s. Which listed frequency does NOT resonate?',
 ['80 Hz','240 Hz','300 Hz','400 Hz'],3,'Fundamental f₀=320/(4×1)=80 Hz; only odd multiples such as 80,240,400 resonate, not 300.'),
99:('An open–open resonant tube has fundamental n. If half its length is dipped into water, what is the new air-column fundamental?',
 ['n','n/2','2n','3n/2'],1,'Remaining air column is half as long and closed by water: f=v/[4(L/2)]=v/(2L)=original n.'),
100:('For an organ pipe closed at one end and open at the other, where is the displacement antinode near the open end?',
 ['A node slightly above the opening','A node slightly below the opening','An antinode slightly above the opening','An antinode slightly below the opening'],3,'Open-end correction places the effective displacement antinode slightly outside the physical opening.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-motion-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==100
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==338 and idx['chapterCounts']['Physics|Waves']==133
 assert set(CODES)==set(range(88,101))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[9].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
   'c':chapter,'source':'allen-pdf-wave-motion','section':'ex1','sourcePdf':PDF,'sourcePage':10 if n<=98 else 11,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.{10 if n<=98 else 11} · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':10 if n<=98 else 11,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED WAVE MOTION EXERCISE I PDF PP.10–11 Q88–100; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[10,11],
  'printed_key_pdf_page':11,'questions':review,'held_source_questions':{str(n):{'pdf_page':10 if n<=98 else 11,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Wave Motion Exercise I pp.10–11: thirteen cards; Exercise I reviewed; production unverified')
if __name__=='__main__':main()
