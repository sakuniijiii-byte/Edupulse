#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise I p.9 Q61–68; four source bridge and cell diagrams preserved."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page9-source-review.json';MANIFEST='pdf-current-electricity-ex1-page9-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z08.json'}
CODES=dict(zip(range(61,69),'CE0063 CE0064 CE0065 CE0066 CE0138 CE0067 CE0068 CE0069'.split()))
FIGURES={'q61-bridge-x':((92,112,236,252),'b56789b88dacc627ae1fcbca4a47937b683ff9ba722fff47ccb3276bed031c77'),
'q62-bridge-y':((94,343,237,477),'32018e64acffa58fc6f197478d82439d5ce1ba8963c24ca2f5225e1ac640faea'),
'q64-resistor-network':((174,646,286,735),'7ed9659312436868534e1d084f611e82dd5723292eb6d468cea5a55a6a0ba430'),
'q66-two-cells':((447,415,547,482),'9b5ae9ada209b581bcb7f1ea8cd27e6bd3adcea00450959dc8839947b2e0dcfd')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex1-{name}.png'
HELD={}
CARDS={
61:('In the pictured balanced resistor bridge, what value must X have so that the potential difference between junctions B and D is zero?',
 ['4 Ω','6 Ω','8 Ω','9 Ω'],3,'AB=15+6=21 Ω; BC=(X∥8)+3 Ω; AD=15+(6∥6)=18 Ω; DC=4+(4∥4)=6 Ω. At balance AB/BC=AD/DC=3, so BC=7 Ω and X∥8=4 Ω. Hence X=8 Ω.'),
62:('In the pictured bridge with A–B resistances 12 Ω and 4 Ω in series, A–D resistances 1 Ω and 3 Ω in series, and two 1 Ω resistors in parallel between D and C, what must X between B and C be for VB=VD?',
 ['4 Ω','3 Ω','2 Ω','1 Ω'],3,'AB=16 Ω, AD=4 Ω and DC=1∥1=0.5 Ω. Balance gives AB/X=AD/DC=8, so X=16/8=2 Ω.'),
63:('All four arms of a Wheatstone bridge have resistance 10 Ω, and another 10 Ω resistance is connected in series with its galvanometer. What equivalent resistance does the battery see?',
 ['10 Ω','15 Ω','20 Ω','40 Ω'],1,'The bridge is balanced, so no current flows through the galvanometer branch despite its extra series 10 Ω. The two side routes are 20 Ω each in parallel: 10 Ω.'),
64:('In the pictured four-node resistor network, left-to-top is 4 Ω, top-to-right 2 Ω, left-to-middle 6 Ω, middle-to-right 3 Ω and top-to-middle 4 Ω. A cell of emf V drives current i between the left and right nodes. What is i?',
 ['18V/5','5V/9','9V/35','5V/18'],4,'The 4/2 and 6/3 arm ratios agree, so the 4 Ω top–middle bridge carries no current. Paths of 4+2=6 Ω and 6+3=9 Ω are parallel, giving 18/5 Ω total. Thus i=V/(18/5 Ω)=5V/(18 Ω).'),
65:('Two statements: (A) Kirchhoff’s junction law follows from conservation of charge. (B) Kirchhoff’s loop law follows from conservation of energy. Which is correct?',
 ['both (A) and (B) are correct','both (A) and (B) are wrong','(A) is correct and (B) is wrong','(A) is wrong and (B) is correct'],1,'The current balance at a junction conserves charge; the signed potential changes around a loop conserve energy.'),
66:('In the pictured 10 Ω loop, cells X (6 V, internal resistance 2 Ω) and Y (4 V, internal resistance 8 Ω) aid one another with their positive plates on the left. What is the terminal voltage of cell Y?',
 ['zero','2 V','4 V','10 V'],1,'The loop current is (6+4)/(2+8+10)=0.5 A. Cell Y delivers current, and its terminal voltage is E−Ir=4−0.5×8=0 V.'),
67:('A battery of emf 4 V drives 1 A through an external 2 Ω resistor. What current flows when its terminals are connected directly, assuming the same internal resistance?',
 ['1 A','2 A','4 A','infinite'],2,'1=4/(2+r) gives r=2 Ω. Short-circuit current is E/r=4/2=2 A.'),
68:('On which listed factors does the internal resistance of a primary cell depend?',
 ['nature of electrolyte','area of plates immersed in electrolyte','electrolyte concentration and plate separation','all the above'],4,'Electrolyte conductivity depends on its nature and concentration, while geometrical resistance depends on wetted area and plate separation. All listed factors matter.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==104
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==388 and idx['chapterCounts']['Physics|Current Electricity']==136
 assert set(CODES)==set(range(61,69))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
  chapter='Current Electricity'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-current-electricity-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({61:'q61-bridge-x',62:'q62-bridge-y',64:'q64-resistor-network',66:'q66-two-cells'}[n])] if n in (61,62,64,66) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex1','sourcePdf':PDF,'sourcePage':9,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.9 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':9,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE I PDF P.9 Q61–68; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[9],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':9,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise I p.9: eight cards, four source figures; production unverified')
if __name__=='__main__':main()
