#!/usr/bin/env python3
"""Review rendered Magnetic Effects Exercise I p.12 Q109–121 magnetic material properties."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page12-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page12-chapter-manifest.json'
CHAPTERS={'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex1z03.json'}
# Independently read from the rendered Exercise I p.13 printed grid.
PRINT_KEYS_109_TO_121=[2,3,1,3,1,1,1,3,4,4,1,1,2]
CODES={n:(f'MG{n+9:04}' if n<121 else 'MG0131') for n in range(109,122)}
FIGURES={}
def fig(name):return f'pdf-figures/physics-magnetism-and-matter-ex1-{name}.png'
HELD={}
CARDS={
109:('A diamagnetic solution fills a U-tube. One arm has its meniscus within a stronger magnetic field between magnet poles. How does its level in that arm change?',
 ['rises','falls','oscillates slowly','remains unchanged'],2,'Diamagnetic liquid is repelled from the stronger-field region. The liquid level in the arm placed between the poles falls relative to the other arm.'),
110:('Which listed magnetic material class can have the greatest magnetic permeability?',
 ['diamagnetic','paramagnetic','ferromagnetic','all are equally permeable'],3,'Ferromagnets can have relative permeability far above unity; ordinary paramagnets are only slightly above one and diamagnets slightly below.'),
111:('Which listed element is ferromagnetic near room temperature?',
 ['cobalt (Co)','zinc (Zn)','mercury (Hg)','platinum (Pt)'],1,'Cobalt is ferromagnetic at ordinary temperatures; the other listed elements are not.'),
112:('For an ordinary paramagnetic material obeying Curie’s law, how does magnetic susceptibility depend on absolute temperature T?',
 ['proportional to T²','proportional to T','proportional to T⁻¹','proportional to T⁻²'],3,'Curie’s law gives χ=C/T in the paramagnetic regime.'),
113:('According to Curie’s law, what temperature dependence does paramagnetic susceptibility have?',
 ['1/T','T','1/T²','T²'],1,'For a Curie-law paramagnet χ=C/T, with T in kelvin.'),
114:('In a nonuniform magnetic field, which way does a diamagnetic material tend to move?',
 ['from stronger to weaker field','from weaker to stronger field','necessarily perpendicular to the local field','none of these'],1,'Negative magnetic susceptibility produces a force toward weaker magnetic-field regions.'),
115:('What is the sign and typical magnitude of magnetic susceptibility for an ordinary diamagnetic substance?',
 ['small and negative','small and positive','large and negative','large and positive'],1,'Diamagnets have weak negative magnetic susceptibility.'),
116:('How does the susceptibility of an ordinary diamagnetic substance vary approximately with absolute temperature?',
 ['directly as T','inversely as T','approximately unchanged with T','decreases exponentially'],3,'Ordinary diamagnetic susceptibility is largely temperature independent because it arises from induced orbital response rather than thermal alignment of permanent dipoles.'),
117:('What magnetic properties are desired in a material for a strong permanent magnet?',
 ['high retentivity and low coercivity','low retentivity and high coercivity','low retentivity and low coercivity','high retentivity and high coercivity'],4,'A permanent magnet should retain strong magnetization and resist demagnetization, requiring high remanence/retentivity and high coercivity.'),
118:('Which listed material class characteristically exhibits a hysteresis loop?',
 ['paramagnetic and diamagnetic','diamagnetic','paramagnetic','ferromagnetic'],4,'Domain rearrangements in ferromagnets produce history-dependent magnetization and a hysteresis loop.'),
119:('Which statement about magnetic susceptibility is correct?',
 ['it is negative for a diamagnet','it is positive for both diamagnets and paramagnets','it is negative for diamagnets and zero for paramagnets','it is zero for paramagnets and positive for ferromagnets'],1,'Diamagnetic susceptibility is negative; ordinary paramagnetic susceptibility is positive, so only the first statement is correct.'),
120:('In the ordinary atomic model of ideal diamagnetic substances, which statement about permanent atomic magnetic moments is true?',
 ['the net permanent atomic moment of a diamagnet is zero','the atomic moment of a paramagnet is zero','the atomic moment of a ferromagnet is zero','a ferromagnet rapidly demagnetizes as soon as an applied field is removed'],1,'Paired-electron moments cancel in the ideal diamagnetic atom, leaving no permanent atomic dipole; the other classes have unpaired moments.'),
121:('What electronic feature is characteristic of ordinary ferromagnetic elements such as iron, cobalt and nickel?',
 ['an entirely empty subshell','a partially filled subshell','only fully filled subshells','none of these'],2,'Unpaired electrons in partially filled d subshells supply atomic magnetic moments that can order ferromagnetically.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][108:121]==PRINT_KEYS_109_TO_121 and sec['candidate_key_cells']==124
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==404 and idx['chapterCounts']['Physics|Magnetism and Matter']==22
 assert set(CODES)==set(range(109,122))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
  chapter='Magnetism and Matter'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==PRINT_KEYS_109_TO_121[n-109] and check
  ident=f'physics-magnetism-and-matter-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex1','sourcePdf':PDF,'sourcePage':12,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.12 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':12,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE I PDF P.12 Q109–121; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[12],
  'printed_key_pdf_page':13,'questions':review,'held_source_questions':{str(n):{'pdf_page':12,'publisher_code':CODES[n],
   'printed_key':PRINT_KEYS_109_TO_121[n-109],'chapter':'Magnetism and Matter','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-magnetic-effects','sourceLabel':'ALLEN PDF · Magnetic Effects (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Magnetic Effects Exercise I p.12: thirteen Magnetism and Matter cards, no new figures; production unverified')
if __name__=='__main__':main()
