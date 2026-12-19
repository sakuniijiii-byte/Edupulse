#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise I p.5 Q31–38; seven source circuit diagrams preserved."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page5-source-review.json';MANIFEST='pdf-current-electricity-ex1-page5-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z04.json'}
CODES=dict(zip(range(31,39),'CE0033 CE0034 CE0035 CE0036 CE0037 CE0038 CE0039 CE0040'.split()))
FIGURES={'q31-open-ladder':((127,105,288,183),'16e21718ef1f90a06c8b0dfcab6cac75f9ac117b3d860375435a11643f9e7e74'),
'q32-parallel-unknown':((141,289,297,359),'598c90cd389e34e7af910cc4a71b0873261c024d3a7e68a9f87d0adfa1ff1d50'),
'q33-triangle-mesh':((147,419,297,542),'963e70669667f83ed245c12192e6c8c69255c5996eb31a0d6920a500bddb6736'),
'q34-hexagonal-mesh':((118,595,226,684),'849fbaa985440277eab3270057ce3582367dc3ebf2ecf05502e243a0ef021f9c'),
'q35-thirteen-resistors':((408,142,540,246),'3c5476b8207cc324ee049375e815202f607d2112876aa5a8cd6bf51f0d59d836'),
'q36-short-wires':((413,312,549,400),'fe8407848b22b471cbe54ea4cf334f676c6ac7d2a69fba848c83bd9bbd19682f'),
'q38-nested-network':((336,641,546,726),'cf59f36bd2fc35f1986697ffecf92b5a1576e74d6100cff137a0eef7c959ce36')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex1-{name}.png'
HELD={}
CARDS={
31:('What is the equivalent resistance between A and D of the pictured open-ended ladder of 10 Ω resistors?',
 ['10 Ω','20 Ω','30 Ω','40 Ω'],3,'The terminal B and C stubs are open, so their end resistors carry no current. Between the nodes after A’s first 10 Ω and before D’s final 10 Ω are two 20 Ω branches (vertical then bottom, or top then vertical) in parallel, giving 10 Ω. Total 10+10+10=30 Ω.'),
32:('In the pictured circuit, a 3 Ω resistor is in series with a 10 Ω∥(3 Ω+R) parallel network. If total resistance P to Q equals R, find R.',
 ['3 Ω','√39 Ω','√69 Ω','10 Ω'],3,'R=3+10(3+R)/(13+R). Multiplying out yields (R−3)(R+13)=10(R+3), or R²=69; positive R=√69 Ω.'),
33:('What is the equivalent resistance between P and Q of the pictured two nested triangles, all six resistors each of value R and corresponding A, B, C vertices wired together?',
 ['R/3','R/2','2R','6R'],1,'Outer and inner triangles are independent, identical networks between B=P and C=Q. Each triangle has direct R in parallel with two sides in series (2R), giving 2R/3. The two triangles in parallel yield R/3.'),
34:('What is the equivalent resistance between A and B of the pictured symmetric hexagonal network with every resistor equal to r?',
 ['r','0.5r','2r','3r'],2,'By top–bottom symmetry the central top and bottom vertices are equipotential with the center; their vertical r links carry zero current. The outer top/bottom A–B paths each have 2r, giving r in parallel; the central A–center pair is r∥r=r/2 and center–B similarly r/2, giving another r path. Thus RAB=r∥r=r/2.'),
35:('Thirteen identical resistors of value R are joined in the pictured symmetric bridge between A and B. What is the equivalent resistance?',
 ['4R/3','2R','R','2R/3'],4,'Reflection symmetry makes upper and lower central junctions equipotential, so the middle R carries zero current. From A to either junction, direct R is in parallel with two outer R in series, yielding 2R/3; junction to B is the same. Upper and lower routes of 4R/3 are parallel, so RAB=2R/3.'),
36:('Find the equivalent resistance between x and y of the pictured rectangular network with shorted left and right sides, two outer 4 Ω links, and 8 Ω, 2 Ω, 4 Ω, 6 Ω spokes.',
 ['1 Ω','4 Ω','4/3 Ω','2/3 Ω'],3,'The two left corners are x and the two right corners y. Center-left is 8∥2=8/5 Ω; center-right is 4∥6=12/5 Ω, hence the inner path is 4 Ω. It is in parallel with the top and bottom 4 Ω edges: 4∥4∥4=4/3 Ω.'),
37:('n wires each have resistance r. Their parallel equivalent is R. What is their series equivalent expressed in terms of R and n?',
 ['R/n','R/n²','nR','n²R'],4,'Rparallel=r/n implies r=nR. Series resistance is nr=n²R.'),
38:('In the pictured nested 10 Ω network, the equivalent resistance between A and B is 18 Ω. What is the unknown top-branch resistance R?',
 ['8 Ω','10 Ω','16 Ω','24 Ω'],3,'The leftmost 10 Ω is in series with the rest, which must be 8 Ω. From the internal middle node to A, a 10 Ω bottom resistor is in parallel with (10∥10)+10=5+10=15 Ω, giving 6 Ω. Add 10 Ω from the left junction to that middle node for 16 Ω; this is in parallel with the top unknown R. R∥16=8 gives R=16 Ω.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==104
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==384 and idx['chapterCounts']['Physics|Current Electricity']==106
 assert set(CODES)==set(range(31,39))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
  chapter='Current Electricity'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-current-electricity-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({31:'q31-open-ladder',32:'q32-parallel-unknown',33:'q33-triangle-mesh',34:'q34-hexagonal-mesh',35:'q35-thirteen-resistors',36:'q36-short-wires',38:'q38-nested-network'}[n])] if n in (31,32,33,34,35,36,38) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex1','sourcePdf':PDF,'sourcePage':5,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.5 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':5,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE I PDF P.5 Q31–38; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[5],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':5,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise I p.5: eight cards, seven source circuits; production unverified')
if __name__=='__main__':main()
