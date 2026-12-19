#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise I p.12 Q86–94; two source circuit diagrams preserved."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page12-source-review.json';MANIFEST='pdf-current-electricity-ex1-page12-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z11.json'}
CODES=dict(zip(range(86,95),'CE0090 CE0135 CE0140 CE0152 CE0091 CE0092 CE0093 CE0094 CE0095'.split()))
FIGURES={'q86-variable-load':((110,120,218,183),'2e368fa033391374690100466d622c875c076ade3110bb0df168a60523e1ba8c'),
'q88-parallel-loop':((125,495,228,594),'82372ccd77d23ded3c988f9d62167798a4607934d9c496bee85b0caffaf3d510')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex1-{name}.png'
HELD={}
CARDS={
86:('A 4 V ideal cell drives a variable load R in series with a fixed 1 Ω resistor, as pictured. Which of the indicated power values for R are impossible: (a) 2 W, (b) 5 W, (c) 8 W, (d) 4 W?',
 ['only c','b and c','a, b and c','all'],2,'Load power is P=I²R=16R/(1+R)² W, with maximum E²/(4×1 Ω)=4 W at R=1 Ω. Thus 5 W and 8 W are impossible; 2 W and 4 W are possible.'),
87:('For a cell of emf ε and internal resistance r, a student plots terminal voltage V versus output current I. What are the slope and V-axis intercept, respectively?',
 ['−ε and r','ε and −r','−r and ε','r and −ε'],3,'During discharge V=ε−Ir. The V-versus-I slope is −r and the vertical intercept at I=0 is ε.'),
88:('In the pictured circuit, 9 Ω and 6 Ω are in parallel and a 2 Ω resistor is in series with the source. If the 9 Ω resistor dissipates 36 W, what is the potential difference across the 2 Ω resistor?',
 ['4 V','8 V','10 V','2 V'],3,'Parallel voltage is √(P×R)=√(36×9)=18 V. Currents through 9 Ω and 6 Ω are 2 A and 3 A; series current 5 A makes the 2 Ω drop 10 V.'),
89:('A 2.1 V cell supplies 0.2 A through a 10 Ω external resistor. What is its internal resistance?',
 ['1.0 Ω','0.2 Ω','0.5 Ω','0.8 Ω'],3,'E/I=2.1/0.2=10.5 Ω total. Subtract external 10 Ω to get r=0.5 Ω.'),
90:('An ammeter and a voltmeter are initially joined in series across a cell, reading A and V. A resistance is now joined in parallel with the voltmeter. How do the meter readings change?',
 ['both A and V decrease','both A and V increase','A increases; V decreases','A decreases; V increases'],3,'The shunt lowers effective voltmeter-branch resistance; total cell load falls and ammeter current rises. The branch drop across the shunted voltmeter falls because voltage division assigns less potential to that branch.'),
91:('A 100 Ω galvanometer reaches full-scale at 10 mA. What shunt resistance converts it to measure total current up to 100 mA?',
 ['11.11 Ω','9.9 Ω','1.11 Ω','4.4 Ω'],1,'The shunt carries 100−10=90 mA at full scale, while the galvanometer drop is 0.01 A×100 Ω=1 V. S=1/0.09=11.11 Ω.'),
92:('A galvanometer of resistance G is used as a voltmeter with range V. What extra series resistance expands the range to nV?',
 ['(n−1)G','G/n','nG','G/(n−1)'],1,'Its original full-scale range V=IgG. For nV, required total resistance is nG; extra series resistance nG−G=(n−1)G.'),
93:('A meter bridge with gap resistors 10 Ω and 30 Ω first balances along a 100 cm wire. If the gap resistances are interchanged, by how far does its balance point shift?',
 ['33.3 cm','66.67 cm','25 cm','50 cm'],4,'The initial left balance length is 100×10/(10+30)=25 cm. After interchange it is 100×30/(30+10)=75 cm, a 50 cm shift.'),
94:('For a galvanometer to act as a voltmeter, which modification is used?',
 ['a high resistance in series with its coil','a low resistance in parallel with its coil','a low resistance in series with its coil','a high resistance in parallel with its coil'],1,'A large series resistance limits galvanometer current and lets the instrument measure voltage without appreciably loading the measured circuit.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==104
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==391 and idx['chapterCounts']['Physics|Current Electricity']==158
 assert set(CODES)==set(range(86,95))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
  chapter='Current Electricity'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-current-electricity-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({86:'q86-variable-load',88:'q88-parallel-loop'}[n])] if n in (86,88) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex1','sourcePdf':PDF,'sourcePage':12,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.12 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':12,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE I PDF P.12 Q86–94; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[12],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':12,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Current Electricity','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-current-electricity','sourceLabel':'ALLEN PDF · Current Electricity (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Current Electricity Exercise I p.12: nine cards, two source diagrams; production unverified')
if __name__=='__main__':main()
