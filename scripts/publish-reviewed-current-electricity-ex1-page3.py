#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise I p.3 Q12–20; retained complete current-time graph."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page3-source-review.json';MANIFEST='pdf-current-electricity-ex1-page3-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z02.json'}
CODES=dict(zip(range(12,21),'CE0014 CE0015 CE0016 CE0017 CE0018 CE0019 CE0020 CE0021 CE0022'.split()))
FIGURES={'q12-current-graph':((95,130,237,228),'fb15a7498559d4fac3cb382a94c74e26b0ae66357764c5d2348f9acf9aeb37d5')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex1-{name}.png'
HELD={}
CARDS={
12:('In the pictured current-versus-time graph, find the ratio of charges crossing the wire during the three marked nonzero intervals (t=1–2 s, t=3–5 s and t=6–8 s).',
 ['2 : 1 : 2','1 : 3 : 3','1 : 1 : 1','2 : 3 : 4'],3,'Each charge is the area under I(t): 2 A×1 s=2 C; 1 A×2 s=2 C; triangular area ½×2 s×2 A=2 C. Ratio 1:1:1.'),
13:('Three copper wires have (length, area) pairs (ℓ,A), (2ℓ,A/2) and (ℓ/2,2A). Which wire has the least resistance?',
 ['wire of area A/2','wire of area A','wire of area 2A','all three have equal resistance'],3,'R=ρℓ/A for the first wire; the second has 4R and the third R/4. The 2A wire is least.'),
14:('A uniform wire of total resistance R is bent into a complete circle. What is the resistance between diametrically opposite points?',
 ['R/2','R/4','R/8','4R'],2,'Each semicircle has resistance R/2, and the two semicircles are parallel; equivalent (R/2)∥(R/2)=R/4.'),
15:('A wire of iron has resistance R. Its length and radius are both doubled without changing the material. What happens to its resistance and resistivity?',
 ['resistance halves and resistivity stays unchanged','resistance halves and resistivity doubles','resistance and resistivity both stay unchanged','resistance doubles and resistivity halves'],1,'Length doubles but area grows by factor four; R′=ρ(2L)/(4A)=R/2. Material resistivity is unchanged at fixed temperature.'),
16:('A finite aluminium wire is drawn until its diameter is half its original value, conserving wire volume. What factor multiplies its resistance?',
 ['2','4','8','16'],4,'Area becomes one quarter, length grows fourfold by constant volume, and R=ρL/A grows by 4/(1/4)=16.'),
17:('As the temperature of a metallic resistor increases, what happens to the product of its resistivity and conductivity?',
 ['increases','decreases','may increase or decrease','remains constant'],4,'Electrical conductivity σ is the reciprocal of resistivity ρ, so ρσ=1 at every temperature.'),
18:('A wire is stretched to a length 20% greater than its initial length with unchanged volume and resistivity. What is the percentage increase in its resistance?',
 ['40%','10%','44%','25%'],3,'For constant volume R∝L². Increasing L by 20% makes R′/R=(1.2)²=1.44, a 44% increase.'),
19:('A cylindrical wire is stretched so its length increases by 100%, with volume conserved. By what percentage does its resistance change?',
 ['300%','200%','100%','50%'],1,'Doubling length halves area, so resistance quadruples. Relative increase=(4R−R)/R=300%.'),
20:('On increasing temperature, how do the specific resistances of a metallic conductor and a semiconductor typically change, respectively?',
 ['both increase','both decrease','metal increases; semiconductor decreases','metal decreases; semiconductor increases'],3,'Metal resistivity usually rises with greater lattice scattering. Semiconductor resistivity usually falls as the population of free charge carriers grows.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==104
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==382 and idx['chapterCounts']['Physics|Current Electricity']==87
 assert set(CODES)==set(range(12,21))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[2].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[fig('q12-current-graph')] if n==12 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex1','sourcePdf':PDF,'sourcePage':3,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.3 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':3,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE I PDF P.3 Q12–20; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[3],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':3,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise I p.3: nine cards, complete source graph; production unverified')
if __name__=='__main__':main()
