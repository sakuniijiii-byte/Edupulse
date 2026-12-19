#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise III p.24 Q18–23; eel electroplaques, cell meters and bridge polarities."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex3-page24-source-review.json';MANIFEST='pdf-current-electricity-ex3-page24-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex3z03.json'}
CODES=dict(zip(range(18,24),'CE0215 CE0217 CE0218 CE0219 CE0004 CE0126'.split()))
FIGURES={'q20-eel-electroplaques':((346,78,545,222),'67fb8daf051551eb1586437cc63e7faa0864599e2a11df20e02a7e16048d1531'),
 'q21-parallel-cells':((380,329,489,397),'24fb4bfcb88e075eca4a626b8dd0bdae38e9144551d3eb668ddd32c7ed6a85eb'),
 'q23-bridge-circuit':((374,595,491,689),'865fc8feedb489ac7b74f406eea4ab9a7ef8cc2458c6631e657ab70a329e49c1')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex3-{name}.png'
HELD={}
CARDS={
18:('Two wires of resistances R₁ and R₂ at 0°C have temperature coefficients α₁ and α₂ respectively. They are connected in series. What is their effective temperature coefficient?',
 ['(α₁+α₂)/2','√(α₁α₂)','(α₁R₁+α₂R₂)/(R₁+R₂)','√(R₁R₂α₁α₂)/√(R₁²+R₂²)'],3,'Rtotal(T)=R₁(1+α₁T)+R₂(1+α₂T). Comparing to (R₁+R₂)(1+αeff T) yields the resistance-weighted mean.'),
19:('A 50 Ω galvanometer has 25 divisions; 4×10⁻⁴ A gives one-division deflection. What resistance must be added to make a 25 V voltmeter?',
 ['2450 Ω in parallel','2550 Ω in series','2450 Ω in series','2500 Ω in parallel'],3,'Full-scale current is 25×4×10⁻⁴=0.01 A, requiring total series resistance 25/0.01=2500 Ω. Add 2500−50=2450 Ω in series.'),
20:('As pictured, 100 parallel rows of eel electroplaques each contain 5000 elements in series, each of emf 0.15 V and internal resistance 0.25 Ω. Water between head and tail has 500 Ω resistance. About what current flows through the water?',
 ['1.5 A','3.0 A','15 A','30 A'],1,'Each series row has 750 V emf and 1250 Ω internal resistance. One hundred identical rows in parallel have 750 V and 12.5 Ω equivalent resistance. Load current=750/(500+12.5)≈1.46 A.'),
21:('Two cells of emf 18 V, resistance 2 Ω and emf 12 V, resistance 1 Ω are connected in parallel with like polarity, as pictured. What does the ideal voltmeter across their terminals read?',
 ['18 V','30 V','14 V','15 V'],3,'With no external load, net terminal current is zero and V=(18/2+12/1)/(1/2+1)=14 V. A circulating current flows between the unequal cells.'),
22:('Copper has 8.4×10²² free electrons per cm³. If a 1 mm² copper wire carries 0.21 A, what is electron drift speed? Take e=1.6×10⁻¹⁹ C.',
 ['2.12×10⁻⁵ m/s','0.78×10⁻⁵ m/s','1.56×10⁻⁵ m/s','none of these'],3,'n=8.4×10²⁸ m⁻³ and A=10⁻⁶ m². From I=neAvd, vd=0.21/(8.4×10²⁸×1.6×10⁻¹⁹×10⁻⁶)=1.5625×10⁻⁵ m/s.'),
23:('In the pictured bridge, upper arms are 4 Ω and 4 Ω, lower arms are 1 Ω and 3 Ω, and a cell has its positive terminal at the left. If a conducting wire joins A to B, which way does its current flow?',
 ['from A to B','direction depends on V','zero','from B to A'],4,'Without the link, relative to right potential zero and left potential V, VA=V/2 while VB=3V/4, so VB>VA. A short joining the nodes carries current from B to A.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==32
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==371 and idx['chapterCounts']['Physics|Current Electricity']==17
 assert set(CODES)==set(range(18,24))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[23].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  ident=f'physics-current-electricity-pdf-ex3-q{n:03}';assert ident not in ids
  imgs=[fig({20:'q20-eel-electroplaques',21:'q21-parallel-cells',23:'q23-bridge-circuit'}[n])] if n in (20,21,23) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex3','sourcePdf':PDF,'sourcePage':24,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.24 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':24,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE III PDF P.24 Q18–23; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[24],
  'printed_key_pdf_page':26,'questions':review,'held_source_questions':{str(n):{'pdf_page':24,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Current Electricity','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-current-electricity','sourceLabel':'ALLEN PDF · Current Electricity (Exercise III partial)',
   'exercise':'ex3','exerciseLabel':'Exercise 3 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Current Electricity Exercise III p.24: six cards, three source diagrams; production unverified')
if __name__=='__main__':main()
