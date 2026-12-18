#!/usr/bin/env python3
"""Review rendered SHM Exercise I p.7 Q67–76; retain four distinct source spring schematics."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex1-page7-source-review.json';MANIFEST='pdf-shm-ex1-page7-chapter-manifest.json'
CHAPTERS={'Oscillations':'physics-oscillations-allen-pdf-shm-ex1z06.json'}
CODES=dict(zip(range(67,77),'SH0070 SH0071 SH0072 SH0073 SH0074 SH0075 SH0076 SH0077 SH0078 SH0079'.split()))
FIGURES={
 'q72-double-spring':((105,664,231,720),'57d7472b5f1a53559e1843f846ba2b1f5eacb89059e6000b47a2926b12274207'),
 'q73-asymmetric-springs':((361,107,489,161),'3fc086e31ba18117e19c2ca0200b9a48a46d655c84796846d03a1b7ef1adba5a'),
 'q75-series-springs':((362,382,489,436),'62375f556c1081043fc8d775c958205dbf0bb641fdcfb98c3532cdb725ab4d03'),
 'q76-parallel-springs':((373,589,478,666),'4d6a95cc2568644c30279d696578271654a0835de13026d5e03d8aeb4f7b3bc0')}
def fig(name):return f'pdf-figures/physics-shm-ex1-{name}.png'
HELD={}
CARDS={
67:('When kinetic and potential energies of an SHM particle are equal, what is displacement magnitude divided by amplitude?',
 ['1/√2','√2','1/2','3/2'],1,'At equal energies, U/E=(x/A)²=1/2, hence |x|/A=1/√2.'),
68:('Which of velocity, acceleration, total energy and phase stays constant in ideal SHM?',
 ['Velocity','Acceleration','Total energy','Phase'],3,'Kinetic and potential forms exchange but their total mechanical energy stays constant.'),
69:('Over a complete SHM period, what is the relation between average kinetic energy ⟨K⟩ and average potential energy ⟨U⟩?',
 ['⟨K⟩=⟨U⟩','⟨K⟩=2⟨U⟩','⟨K⟩=−2⟨U⟩','⟨K⟩=−⟨U⟩'],1,'Sine-squared and cosine-squared have equal period averages of one half.'),
70:('If stretching a spring by 1 cm stores energy U, how much energy is stored when stretching it by 3 cm?',
 ['3U','U/3','9U','U/9'],3,'Spring potential energy ∝x²; tripling stretch multiplies it by nine.'),
71:('A spring has potential energy E when stretched distance x. What is its energy when stretched x/2?',
 ['E','E/2','E/4','E/6'],3,'U=(1/2)kx², so halving the extension gives E/4.'),
72:('A mass M on a single spring K oscillates at frequency f. In the source figure it is instead placed between two identical springs K attached to opposite walls. What is its new frequency?',
 ['f√2','f/√2','2f','f'],1,'Both springs restore the mass, so stiffness doubles to 2K and frequency multiplies by √2.'),
73:('For a mass M between two fixed-end springs K₁ and K₂ as shown, to what spring combination is the frequency proportional?',
 ['K₁K₂','K₁+K₂','√(K₁+K₂)','√(1/K₁+1/K₂)'],3,'Displacement extends one spring and compresses the other. Both forces restore, so keff=K₁+K₂ and f∝√keff.'),
74:('A mass on a spring oscillates at frequency ν. If the mass is quadrupled, what is the new frequency?',
 ['2ν','ν/2','ν','ν/4'],2,'For fixed stiffness frequency scales as m⁻¹/², so multiplying mass by four halves frequency.'),
75:('Two light springs K₁ and K₂ are connected in series between a wall and a block M as shown. What is their effective stiffness?',
 ['K₁K₂','K₁+K₂','1/K₁+1/K₂','K₁K₂/(K₁+K₂)'],4,'For springs in series their extensions add at common force: 1/keff=1/K₁+1/K₂.'),
76:('Two springs K₁ and K₂ support the same block M in parallel from the ceiling as shown. What is its oscillation period?',
 ['2π√(MK₁/K₂)','2π√(M/(K₁K₂))','2π√(M/(K₁−K₂))','2π√(M/(K₁+K₂))'],4,'Both spring forces act in parallel; keff=K₁+K₂, so T=2π√(M/keff).')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==101
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==323 and idx['chapterCounts']['Physics|Oscillations']==104
 assert set(CODES)==set(range(67,77))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
  chapter='Oscillations'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-shm-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({72:'q72-double-spring',73:'q73-asymmetric-springs',75:'q75-series-springs',76:'q76-parallel-springs'}[n])] if n in (72,73,75,76) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-shm','section':'ex1','sourcePdf':PDF,'sourcePage':7,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.7 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':7,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED SHM EXERCISE I PDF P.7 Q67–76; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[7],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':7,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Oscillations','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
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
 print('LOCALLY PUBLISHED SHM Exercise I p.7: ten cards, four source spring schematics; production unverified')
if __name__=='__main__':main()
