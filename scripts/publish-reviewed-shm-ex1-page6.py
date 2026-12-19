#!/usr/bin/env python3
"""Review rendered SHM Exercise I p.6 Q52–66; retain preceding page shared graph legend and check energy math."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex1-page6-source-review.json';MANIFEST='pdf-shm-ex1-page6-chapter-manifest.json'
CHAPTERS={'Oscillations':'physics-oscillations-allen-pdf-shm-ex1z05.json'}
CODES=dict(zip(range(52,67),'SH0054 SH0055 SH0056 SH0058 SH0059 SH0060 SH0061 SH0062 SH0063 SH0064 SH0065 SH0066 SH0067 SH0068 SH0069'.split()))
# Q52–54 refer back to the six-graph legend physically printed on PDF p.6.
FIGURES={'q45-51-graph-legend':((338,234,532,330),'7bb57a7495928ef9e61bcae51475ae93ca11e9ec85c20c9f9da249bececa1db8')}
def fig(name):return f'pdf-figures/physics-shm-ex1-{name}.png'
HELD={}
CARDS={
52:('For the preceding displacement x=a cosωt and shared source graph legend, which graph shows acceleration versus time?',
 ['A','B','C','D'],4,'Acceleration is −aω²cosωt and starts at a negative extreme, matching source graph D.'),
53:('For displacement x=a cosωt and the shared source graph legend, which graph shows kinetic energy versus time?',
 ['A','B','E','F'],3,'Kinetic energy is proportional to sin²ωt, which starts at zero: graph E.'),
54:('For displacement x=a cosωt and the shared source graph legend, which graph shows potential energy versus time?',
 ['A','B','E','F'],4,'Potential energy is proportional to cos²ωt and starts at its maximum: graph F.'),
55:('For fixed oscillator mass and angular frequency, total SHM energy is directly proportional to the square of what?',
 ['Acceleration','Amplitude','Time period','Mass'],2,'E=(1/2)mω²A², hence E is proportional to amplitude squared.'),
56:('An SHM particle has energy E. If both its amplitude and time period double with mass fixed, what is its new energy?',
 ['16E','8E','4E','E'],4,'E∝A²/T² at fixed mass. Doubling both A and T leaves E unchanged.'),
57:('At half the amplitude from equilibrium, what fraction of total SHM energy E is kinetic?',
 ['E/2','E/3','E/4','3E/4'],4,'Potential energy at x=A/2 is E(x/A)²=E/4. Kinetic energy is 3E/4.'),
58:('At displacement equal to half the amplitude, what is the SHM potential energy if total energy is E?',
 ['E/2','E/4','3E/4','E/8'],2,'Potential energy is E(x/A)²=E/4 at x=A/2.'),
59:('An oscillator moves along a line 8 cm long. At what displacement magnitude from the mean are kinetic and potential energy equal?',
 ['4 cm','2 cm','2√2 cm','√2 cm'],3,'Amplitude is half of the 8 cm full path, A=4 cm. Equal energies occur at A/√2=2√2 cm.'),
60:('What is the time-average potential energy of a spring oscillator with stiffness k and amplitude a?',
 ['(1/2)ka²','(1/4)ka²','ka²','Zero'],2,'Average of x²=a²cos²ωt is a²/2; average PE=(1/2)k(a²/2)=ka²/4.'),
61:('For ideal SHM, what is the total mechanical energy over time?',
 ['Always constant','Depends on time','(1/2)kA²cos²(ωt+φ)','(1/2)mA²cos²(ωt+φ)'],1,'Kinetic and potential energies exchange but their sum remains constant.'),
62:('A spring oscillator has maximum kinetic energy 5 J and amplitude 10 cm. What is the spring force constant?',
 ['100 N/m','1000 N·m','1000 N/m','1000 W'],3,'Maximum KE equals E=(1/2)kA², so k=2×5/(0.1)²=1000 N/m.'),
63:('In cgs units a 4 g mass has potential energy U=8x², with x in cm. What force acts at x=−2 cm?',
 ['8 dyne','4 dyne','16 dyne','32 dyne'],4,'Force F=−dU/dx=−16x. At x=−2 cm, F=+32 dyne.'),
64:('What is the signed displacement from a position of maximum potential energy to the mean position of maximum kinetic energy for SHM amplitude a?',
 ['±a/2','+a','±a','−1'],3,'Maximum PE occurs at either extreme x=±a while maximum KE is at x=0; the change is ∓a, hence ±a.'),
65:('At what displacement magnitude is SHM potential energy one fourth of its maximum for amplitude a?',
 ['a/4','a/3','a/2','2a/3'],3,'U/Umax=(x/a)²=1/4 gives |x|=a/2.'),
66:('What is kinetic energy at the mean divided by kinetic energy at displacement a/2?',
 ['1/3','2/3','4/3','3/2'],3,'At the mean K=E and at x=a/2, K=E−E/4=3E/4, giving ratio 4/3.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==101
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==322 and idx['chapterCounts']['Physics|Oscillations']==89
 assert set(CODES)==set(range(52,67))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[4].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Oscillations'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-shm-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig('q45-51-graph-legend')] if n<=54 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-shm','section':'ex1','sourcePdf':PDF,'sourcePage':6,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.6 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':6,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED SHM EXERCISE I PDF P.6 Q52–66; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[6],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':6,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Oscillations','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'source_figure_pdf_page':5,'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-shm','sourceLabel':'ALLEN PDF · SHM (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED SHM Exercise I p.6: fifteen cards, shared source graph legend and energy math; production unverified')
if __name__=='__main__':main()
