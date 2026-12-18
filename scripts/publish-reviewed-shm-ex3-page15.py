#!/usr/bin/env python3
"""Review rendered SHM Exercise III p.15 Q1–9, preserving source phase figure and holding bad energy key."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex3-page15-source-review.json';MANIFEST='pdf-shm-ex3-page15-chapter-manifest.json'
CHAPTERS={'Oscillations':'physics-oscillations-allen-pdf-shm-ex3z01.json'}
CODES=dict(zip(range(1,10),'SH0142 SH0144 SH0145 SH0146 SH0147 SH0148 SH0149 SH0150 SH0151'.split()))
FIGURES={'q1-phases':((78,165,265,260),'b26a6127ac72a64950fc4b5f439c9d62ea500faddd073a8e9429f0087e5e8030')}
def fig(name):return f'pdf-figures/physics-shm-ex3-{name}.png'
HELD={6:'The printed mean-position potential energy is 3 J and mean-position kinetic energy 4 J, so total energy is 7 J (option 1), but the printed grid keys option 4 (11 J). Do not teach the inconsistent key.'}
CARDS={
1:('Two equal-amplitude, equal-frequency SHM particles are at x=+A/2 and x=−A/2, each moving in the +x direction as shown. What is their phase difference?',
 ['11π/6','π','π/3','3π/5'],3,'For x=A sinφ with positive velocity, phases at +A/2 and −A/2 are π/6 and −π/6, differing by π/3.'),
2:('An SHM particle has period 8 s and starts at the mean position at t=0. What is distance in its first second divided by distance in its second second?',
 ['(√2−1)/√2','1/√2','1/(√2−1)','√2−1'],3,'For 0≤t≤2 s the motion is toward the turning point, with x(1)=A/√2 and x(2)=A; ratio is (A/√2)/(A−A/√2)=1/(√2−1).'),
3:('A man stands on a platform oscillating vertically with y=0.5 sin(2πft) metres. What minimum frequency f makes him weightless at the highest point?',
 ['g/(4π)','4πg','√(2g)/(2π)','2π√(2g)'],3,'At the highest point, platform downward acceleration is (2πf)²(0.5 m). Weightlessness first occurs when this equals g, yielding f=√(2g)/(2π) numerically with metre amplitude.'),
4:('Two SHMs are y₁=0.1sin(100πt+π/3) and y₂=0.1cos(100πt). What is the phase of velocity 1 relative to velocity 2?',
 ['−π/6','π/3','−π/3','π/6'],1,'v₁∝cos(100πt+π/3); v₂∝−sin(100πt)=cos(100πt+π/2). Difference π/3−π/2=−π/6.'),
5:('An SHM particle has x=x₀cos(ωt−π/4). If acceleration is a=Acos(ωt+δ), what are A and δ?',
 ['A=x₀, δ=−π/4','A=x₀ω², δ=π/4','A=x₀ω², δ=−π/4','A=x₀ω², δ=3π/4'],4,'a=−ω²x₀cos(ωt−π/4)=x₀ω²cos(ωt+3π/4).'),
7:('An oscillator has total energy 9 J and potential energy at its mean position 5 J. What is kinetic energy at that position?',
 ['9 J','14 J','4 J','11 J'],3,'E=K+U, so Kmean=9−5=4 J even if the potential zero is chosen elsewhere.'),
8:('A spring–mass oscillator of mass M passes its mean position, catches a small mass m, and both then move together. What is the ratio of frequencies before and after?',
 ['√(1+m/M)','1+m/M','√(M/(M+m))','M/(M+m)'],1,'The frequency is proportional to 1/√mass; fbefore/fafter=√((M+m)/M).'),
9:('Two equal-mass particles A and B hang from springs k₁ and k₂. If their maximum SHM speeds are equal, what is the ratio of amplitudes A/B?',
 ['√(k₁/k₂)','k₁/k₂','√(k₂/k₁)','k₂/k₁'],3,'vmax=Aω and ω=√(k/m); equal vmax implies AA/AB=ωB/ωA=√(k₂/k₁).')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==19
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==313 and idx['chapterCounts']['Physics|Oscillations']==0
 assert set(CODES)==set(range(1,10))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[14].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  ident=f'physics-shm-pdf-ex3-q{n:03}';assert ident not in ids
  imgs=[fig('q1-phases')] if n==1 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-shm','section':'ex3','sourcePdf':PDF,'sourcePage':15,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.15 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':15,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED SHM EXERCISE III PDF P.15 EXCEPT Q6 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[15],
  'printed_key_pdf_page':17,'questions':review,'held_source_questions':{str(n):{'pdf_page':15,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Oscillations','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-shm','sourceLabel':'ALLEN PDF · SHM (Exercise III partial)',
   'exercise':'ex3','exerciseLabel':'Exercise 3 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED SHM Exercise III p.15: eight cards, Q6 held; production unverified')
if __name__=='__main__':main()
