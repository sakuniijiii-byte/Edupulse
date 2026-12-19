#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise I p.10 Q69–78; two source cell and voltmeter diagrams preserved."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page10-source-review.json';MANIFEST='pdf-current-electricity-ex1-page10-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z09.json'}
CODES=dict(zip(range(69,79),'CE0070 CE0071 CE0072 CE0073 CE0074 CE0075 CE0076 CE0077 CE0078 CE0079'.split()))
FIGURES={'q71-opposed-cells':((167,354,280,423),'8e70f11c4b3cb47e0e738298dc008afe84e585e909f78de8116550f6c3e77f30'),
'q75-series-voltmeter':((363,153,503,205),'93feff21d2390ed6b71ade2ada6b3a660f16f6d79865c391b6515877533ea4d5')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex1-{name}.png'
HELD={78:'Printed question treats an electric bulb as if its resistance were unchanged when voltage changes. For a real filament bulb, operating temperature and resistance change with voltage; no constant-resistance assumption or temperature model is provided. The squared-voltage printed key is not source-locked as a unique physical answer.'}
CARDS={
69:('A cell’s terminal potential difference is 3 V when it is connected to an external resistance equal to its internal resistance. What is its emf?',
 ['3 V','6 V','1.5 V','4.5 V'],2,'For R=r, terminal voltage E×R/(R+r)=E/2=3 V. Hence E=6 V.'),
70:('A 2 A current flows inside a 5 V cell of internal resistance 0.5 Ω from its negative to its positive electrode. If the negative terminal is at 10 V, what is the positive-terminal potential?',
 ['5 V','14 V','15 V','16 V'],2,'Across a discharging cell, positive terminal is E−Ir above negative: 5−2×0.5=4 V. Absolute potential is 10+4=14 V.'),
71:('In the pictured two-branch loop between A and B, the upper branch has 10 Ω followed by a 5 V cell positive on the A side; the lower branch has a 2 V cell positive on the A side then X Ω. If VA−VB=4 V and no external current enters A or B, what is X?',
 ['5 Ω','10 Ω','15 Ω','20 Ω'],4,'A→B current in the upper branch is (4−5)/10=−0.1 A, so lower branch must carry +0.1 A. Its A→B current is (4−2)/X=2/X. Equating gives X=20 Ω.'),
72:('Electromotive force of a cell is basically a measure of which listed quantity per unit charge?',
 ['force','power','work','current capacity'],3,'Emf is work done by the source per unit charge; among the printed nouns the corresponding quantity is work.'),
73:('A cell has terminal voltage E/2 while delivering 2 A through an external 2 Ω resistance. What is its internal resistance?',
 ['1 Ω','2 Ω','3 Ω','4 Ω'],2,'External voltage is IR=2×2=4 V=E/2, hence E=8 V. Internal drop E−4=4 V at 2 A gives r=2 Ω.'),
74:('A cell drives 0.5 A through a 2 Ω resistor; after replacing it by 5 Ω the current is 0.25 A. What is the cell emf?',
 ['1.0 V','1.5 V','2.0 V','2.5 V'],2,'E=0.5(2+r)=0.25(5+r). Solving gives r=1 Ω and E=1.5 V.'),
75:('A 2 V ideal cell, voltmeter of resistance 80 Ω, R₁=40 Ω and R₂=80 Ω are all connected in series as pictured. What is the voltmeter reading?',
 ['1.78 V','1.60 V','0.80 V','1.33 V'],3,'Total series resistance is 80+40+80=200 Ω, so I=2/200=0.01 A. Voltmeter drop I×80=0.80 V.'),
76:('A cell supplies 0.9 A through a 2 Ω load and 0.3 A through a 7 Ω load. What is its internal resistance?',
 ['1.0 Ω','0.5 Ω','2.0 Ω','1.2 Ω'],2,'E=0.9(2+r)=0.3(7+r); hence 1.8+0.9r=2.1+0.3r and r=0.5 Ω.'),
77:('A 10 V battery of internal resistance 0.5 Ω powers a variable load R. For which R is the power delivered to the load maximum?',
 ['0.5 Ω','1 Ω','1.5 Ω','2 Ω'],1,'For a Thevenin source the load power E²R/(R+r)² is maximized at R=r=0.5 Ω.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==104
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==389 and idx['chapterCounts']['Physics|Current Electricity']==144
 assert set(CODES)==set(range(69,79))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
  chapter='Current Electricity'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-current-electricity-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({71:'q71-opposed-cells',75:'q75-series-voltmeter'}[n])] if n in (71,75) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex1','sourcePdf':PDF,'sourcePage':10,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.10 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':10,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE I PDF P.10 Q69–78 (Q78 held); PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[10],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':10,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise I p.10: nine cards, Q78 held, two source diagrams; production unverified')
if __name__=='__main__':main()
