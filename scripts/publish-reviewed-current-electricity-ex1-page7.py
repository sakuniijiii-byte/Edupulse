#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise I p.7 Q48–54; seven source circuit diagrams and directed cell polarities preserved."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page7-source-review.json';MANIFEST='pdf-current-electricity-ex1-page7-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z06.json'}
CODES=dict(zip(range(48,55),'CE0050 CE0051 CE0052 CE0053 CE0054 CE0055 CE0056'.split()))
FIGURES={'q48-parallel-box':((90,126,240,205),'894993e9e75d4481a5f75853a7e122e65ce175428f3d830386ee051d894f76c9'),
'q49-kirchhoff-loops':((73,325,280,458),'d4701f46d178571e83c292608058d9b91aa2f33ab472632237b2b5d0380f3dfa'),
'q50-branch-bd':((80,655,274,733),'4076c653f7143347f48bff36d532376077c5ec1a288294e32d94421831d86834'),
'q51-midpoint-voltmeter':((348,105,481,180),'e752bdfdb4f8cd39d16a55cc27e2ea75bd58d0ffe96c706f020295c0de53a0b1'),
'q52-divider-jg':((412,242,531,337),'89682eac6c864d71913958c78ae67e64b5e87096c5c72eee19e6b28e38e76c51'),
'q53-six-parallel-resistors':((318,374,547,538),'576dc451acd53d3c04fc72549b1c58392ba63ab0c3ebd620ea030e180246682c'),
'q54-two-r-paths':((410,638,550,730),'2502e58ae4e83fc534d40d69472573dc48b1ab23dec6a72eacc820665a6b8923')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex1-{name}.png'
HELD={}
CARDS={
48:('In the pictured circuit 2 A enters at A; 6 Ω, 6 Ω and 3 Ω are in parallel inside the box, followed by 2.5 Ω in series to B. What are the equivalent resistance between A and B and the potential difference VA−VB, respectively?',
 ['4 Ω, 8 V','8 Ω, 4 V','2 Ω, 2 V','16 Ω, 8 V'],1,'The box is 6∥6∥3=1.5 Ω. Including the 2.5 Ω series resistor gives 4 Ω. Voltage from A to B is IR=2×4=8 V.'),
49:('For the pictured circuit with 30 Ω top, 40 Ω and 1 Ω middle, 1 Ω bottom and 20 Ω right resistors and 45 V/80 V cells, which paired Kirchhoff equations hold for directed loops A→H→D→C→B→A and A→H→D→E→F→G→A?',
 ['−30I₁−41I₃+45=0; −30I₁+21I₂−80=0','30I₁−41I₃+45=0; 30I₁−21I₂−80=0','30I₁+41I₃−45=0; −30I₁+21I₂+80=0','−30I₁−41I₃−45=0; −30I₁+21I₂−80=0'],4,'In AHDCBA, A→H drops 30I₁, D→C crosses the 45 V cell + to −, and C→B→A drops (1+40)I₃: −30I₁−41I₃−45=0. In AHDEFGA, D→E and E→F run opposite I₂ for +20I₂+1I₂, while F→G crosses the 80 V cell + to −: −30I₁+21I₂−80=0.'),
50:('In the pictured circuit, top nodes A and C are held at +15 V and +45 V relative to common bottom node D. The A–B and B–C resistors are each 6 Ω, and B–D is 3 Ω. What current flows through BD?',
 ['1 A','5 A','3 A','7 A'],2,'Apply KCL at B: (VB−15)/6+(VB−45)/6+VB/3=0. This gives VB=15 V and IBD=15/3=5 A.'),
51:('In the pictured balanced-topology rectangle, 2 A enters the left node. Its top branch is 4 Ω then 16 Ω and its bottom is 16 Ω then 4 Ω. What magnitude does the ideal voltmeter between branch midpoints read?',
 ['12 V','8 V','20 V','16 V'],1,'Both branches have 20 Ω, so each carries 1 A. The top midpoint is 4 V below the left node and the lower is 16 V below it. The voltmeter reads the 12 V difference.'),
52:('A 60 V source is applied across the pictured series 64 Ω and 32 Ω voltage divider, with G grounded at its lower end. What is the potential of midpoint J relative to G?',
 ['40 V','60 V','20 V','30 V'],3,'The 32 Ω lower resistor has 32/(64+32)=1/3 of the 60 V applied, so VJ−VG=20 V.'),
53:('In the pictured circuit 2 A passes through the 3 Ω lead into a six-branch parallel block of 48, 48, 24, 6, 4 and 2 Ω, then leaves through a 5 Ω lead. What is the voltage across the 24 Ω branch?',
 ['48 V','2 V','4 V','1 V'],2,'Sum of parallel conductances is 1/48+1/48+1/24+1/6+1/4+1/2=1 S. The block is 1 Ω, so every branch, including 24 Ω, has 2 A×1 Ω=2 V across it.'),
54:('In the pictured ideal-battery network, resistance R is in series with parallel 4R and 2R. What is the potential difference across the 2R branch for cell emf E?',
 ['2E','4E/7','E/7','E'],2,'The 4R∥2R equivalent is 4R/3. Total resistance is 7R/3, so the parallel section (and the 2R branch) receives E×(4R/3)/(7R/3)=4E/7.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==104
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==386 and idx['chapterCounts']['Physics|Current Electricity']==123
 assert set(CODES)==set(range(48,55))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
  chapter='Current Electricity'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-current-electricity-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({48:'q48-parallel-box',49:'q49-kirchhoff-loops',50:'q50-branch-bd',51:'q51-midpoint-voltmeter',52:'q52-divider-jg',53:'q53-six-parallel-resistors',54:'q54-two-r-paths'}[n])]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex1','sourcePdf':PDF,'sourcePage':7,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.7 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':7,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE I PDF P.7 Q48–54; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[7],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':7,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise I p.7: seven cards, seven source circuits; production unverified')
if __name__=='__main__':main()
