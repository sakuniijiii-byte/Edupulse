#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise II p.16 Q9–16; reviewed four-choice diagrams and circuits."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex2-page16-source-review.json';MANIFEST='pdf-current-electricity-ex2-page16-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex2z02.json'}
CODES=dict(zip(range(9,17),'CE0169 CE0173 CE0177 CE0178 CE0180 CE0247 CE0248 CE0249'.split()))
FIGURES={'q12-short-circuit-graphs':((81,550,293,750),'6903611146a412738d0e5ef9d1de1d437eb5c2f519d8af55d8bd9c0ba97dcfc5'),
'q14-bulb-sections':((385,305,482,426),'934740c1bfa5313cb1ab2a0e4bbcba4f79a4f0cc53b45bbca364e9b485f80536'),
'q16-meter-circuits':((326,575,549,687),'149c380fecb1264f4f46ca4f4b523d1e7ca36b2429e723071b18a00536fdb83f')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex2-{name}.png'
HELD={}
CARDS={
9:('A filament bulb rated 500 W at 100 V is used on 230 V mains. What series resistance allows it to operate at its rated 500 W?',
 ['26 Ω','13 Ω','230 Ω','46 Ω'],1,'At rating, I=P/V=5 A. The resistor must drop 230−100=130 V; R=130/5=26 Ω.'),
10:('A wire of resistance R is melted and stretched to n times its original length, with material volume unchanged. What is its new resistance?',
 ['R/n','n²R','R/n²','nR'],2,'Volume AL stays fixed, so length nL implies cross-section A/n. Thus R′=ρ(nL)/(A/n)=n²R.'),
11:('n equal resistors of value R are first in series with a battery of emf E and internal resistance R, drawing current I. When the n resistors are put in parallel across the same battery, current becomes 10I. What is n?',
 ['10','11','20','9'],1,'Series current E/((n+1)R); parallel current E/((1+1/n)R)=nE/((n+1)R). Their ratio is n=10.'),
12:('A battery has n identical cells in series, each with internal resistance r. Its terminals are short-circuited. Which pictured graph gives short-circuit current I versus n?',
 ['graph (1): constant nonzero I','graph (2): I rises linearly','graph (3): I rises and saturates','graph (4): I rises with increasing slope'],1,'Total emf nE and internal resistance nr imply I=nE/(nr)=E/r independent of n; the horizontal graph (1) applies.'),
13:('A moving-coil galvanometer has current sensitivity 5 divisions per mA and voltage sensitivity 20 divisions per V. What is its resistance?',
 ['40 Ω','25 Ω','250 Ω','500 Ω'],3,'Current sensitivity is 5 div/mA=5000 div/A. Voltage sensitivity equals current sensitivity divided by coil resistance; R=5000/20=250 Ω.'),
14:('Six identical bulbs are wired as in the pictured network across an ideal emf E. Compare total bulb power when (i) all glow and (ii) only two in section A and one in section B glow. Find ratio (i):(ii).',
 ['4 : 9','9 : 4','1 : 2','2 : 1'],2,'Three parallel bulbs in A and three in B give series equivalent 2r/3. With two A and one B, equivalent r/2+r=3r/2. At fixed E, power ratio is (3r/2)/(2r/3)=9/4.'),
15:('Which is a circuit-protection device?',
 ['conductor','inductor','switch','fuse'],4,'A fuse interrupts an overcurrent by melting; the other listed components do not provide that protection.'),
16:('Compare the voltmeter readings V1, V2 and ammeter currents i1, i2 in the pictured 10 V circuits, assuming ideal meters.',
 ['V2 > V1 and i1 = i2','V1 = V2 and i1 > i2','V1 = V2 and i1 = i2','V2 > V1 and i1 > i2'],3,'Ideal voltmeters draw no current. In circuit 2 the second 10 Ω branch contains an ideal voltmeter in series and is open. Both circuits therefore have 10 V across the active 10 Ω resistor and 1 A total current.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==48
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==375 and idx['chapterCounts']['Physics|Current Electricity']==38
 assert set(CODES)==set(range(9,17))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[15].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  ident=f'physics-current-electricity-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[fig({12:'q12-short-circuit-graphs',14:'q14-bulb-sections',16:'q16-meter-circuits'}[n])] if n in (12,14,16) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex2','sourcePdf':PDF,'sourcePage':16,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.16 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':16,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE II PDF P.16 Q9–16; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[16],
  'printed_key_pdf_page':21,'questions':review,'held_source_questions':{str(n):{'pdf_page':16,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Current Electricity','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-current-electricity','sourceLabel':'ALLEN PDF · Current Electricity (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Current Electricity Exercise II p.16: eight cards, three source diagram sets; production unverified')
if __name__=='__main__':main()
