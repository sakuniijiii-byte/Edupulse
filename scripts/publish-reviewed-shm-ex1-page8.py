#!/usr/bin/env python3
"""Review rendered SHM Exercise I p.8 Q77–88; retain mixed spring diagram and review pendulum transition."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex1-page8-source-review.json';MANIFEST='pdf-shm-ex1-page8-chapter-manifest.json'
CHAPTERS={'Oscillations':'physics-oscillations-allen-pdf-shm-ex1z07.json'}
CODES=dict(zip(range(77,89),'SH0080 SH0082 SH0083 SH0084 SH0085 SH0086 SH0087 SH0088 SH0089 SH0090 SH0094 SH0095'.split()))
FIGURES={'q77-mixed-springs':((169,118,272,226),'9bee69917e5d0ccfd13316d28a36003ba71dacbee3728e0683e94fe55d403ae5')}
def fig(name):return f'pdf-figures/physics-shm-ex1-{name}.png'
HELD={}
CARDS={
77:('For the pictured system with two parallel upper springs K₁ followed in series by lower spring K₂, what is the effective stiffness?',
 ['K₁/2+K₂','[1/(2K₁)+1/K₂]⁻¹','1/(2K₁)+1/K₂','[2/K₁+1/K₂]⁻¹'],2,'The two K₁ springs act in parallel (2K₁) and that group is in series with K₂: 1/keff=1/(2K₁)+1/K₂.'),
78:('A spring oscillator has period 2 s with mass m. Adding 2 kg raises its period to 3 s. What was m?',
 ['2 kg','1 kg','0.5 kg','1.6 kg'],4,'T²∝m, so (m+2)/m=(3/2)²=9/4. Therefore m=8/5=1.6 kg.'),
79:('How does the period T of a mass–spring oscillator change when moved from Earth to the Moon?',
 ['Less than T','Equal to T','More than T','None of these'],2,'For a fixed mass and spring, T=2π√(m/k), independent of local gravity.'),
80:('A spring–mass oscillator has period T in a vertical plane. It is moved to a frictionless horizontal table. What is its new period?',
 ['T','2T','T/2','It will not execute SHM'],1,'Gravity changes only equilibrium position for a vertical spring, not stiffness or period 2π√(m/k).'),
81:('What form of energy is stored in a winding spring watch?',
 ['Kinetic energy','Potential energy','Electrical energy','None of these'],2,'Winding strains the spring and stores elastic potential energy.'),
82:('Which type of mechanical watch works inside an artificial satellite?',
 ['Spring watch','Pendulum watch','Both spring and pendulum watches','Neither'],1,'A spring oscillator works without effective gravity, unlike a simple-pendulum watch.'),
83:('A mass m has spring-oscillation frequency ν. The spring is cut into equal halves; the mass is suspended from one half. What is the new frequency?',
 ['2ν','√2ν','ν','ν/2'],2,'Halving an ideal spring length doubles its force constant; frequency grows by √2.'),
84:('Two springs K₁ and K₂ are stretched until they store equal potential energies. What is the ratio F₁:F₂ of applied forces?',
 ['K₁:K₂','K₂:K₁','√K₁:√K₂','√K₂:√K₁'],3,'U=F²/(2k). With equal U, F∝√k and F₁/F₂=√(K₁/K₂).'),
85:('A spring of constant K has one quarter of its length detached. What is the stiffness of the remaining three-quarter length?',
 ['3K/4','4K/3','K','4K'],2,'A uniform spring stiffness is inversely proportional to length, so kremaining=K/(3/4)=4K/3.'),
86:('A spring of stiffness K is divided into n equal parts. What is the stiffness of one part?',
 ['nK','K/n','nK/(n+1)','(n+1)K/n'],1,'Each segment has 1/n the original length, so its stiffness is nK.'),
87:('An oscillator with a 10 g mass on a spring has period 10 s. What is the period with 40 g on the same spring?',
 ['5 s','10 s','20 s','40 s'],3,'T∝√m, so quadrupling mass doubles the period to 20 s.'),
88:('How does halving a simple pendulum bob’s mass affect its period?',
 ['Decreases','Increases','Remains unchanged','None of these'],3,'At small amplitude T=2π√(L/g), independent of bob mass.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==101
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==324 and idx['chapterCounts']['Physics|Oscillations']==114
 assert set(CODES)==set(range(77,89))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[7].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[fig('q77-mixed-springs')] if n==77 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-shm','section':'ex1','sourcePdf':PDF,'sourcePage':8,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.8 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':8,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED SHM EXERCISE I PDF P.8 Q77–88; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[8],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':8,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED SHM Exercise I p.8: twelve cards, mixed spring schematic; production unverified')
if __name__=='__main__':main()
