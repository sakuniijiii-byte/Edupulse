#!/usr/bin/env python3
"""Review rendered SHM Exercise II pp.13–14 Q17–24, preserving source matching table and x–t graph."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex2-pages13-14-source-review.json';MANIFEST='pdf-shm-ex2-pages13-14-chapter-manifest.json'
CHAPTERS={'Oscillations':'physics-oscillations-allen-pdf-shm-ex2z03.json'}
CODES=dict(zip(range(17,25),'SH0179 SH0180 SH0181 SH0182 SH0183 SH0184 SH0185 SH0186'.split()))
FIGURES={'q22-match-table':((325,261,551,620),'925d884239d1de1381d43aff8086b5930396fb39007c592598f8a56df7b50273'),
 'q23-position':((93,140,232,228),'493739d730cbc7dadd2fd33e0bbdf08cff7b27ee9f85e8b6e2537ff321a82461')}
def fig(name):return f'pdf-figures/physics-shm-ex2-{name}.png'
HELD={}
CARDS={
17:('A 10 N force stretches a spring 5 cm. What is its period when a 2 kg mass hangs from it?',
 ['0.0628 s','6.28 s','3.14 s','0.628 s'],4,'k=10/0.05=200 N/m and T=2π√(m/k)=2π√(2/200)=0.628 s.'),
18:('A mass m hangs from a spring and oscillates at frequency f. The spring is cut into equal halves, reconnected in parallel, and mass 4m hangs from them. What is the new frequency?',
 ['f','2f','3f','4f'],1,'Each half has stiffness 2k, combined parallel stiffness 4k. With mass 4m the ratio k/m and frequency are unchanged.'),
19:('Pendulums of lengths 121 cm and 100 cm start together at the mean position in the same phase. What is the minimum number of vibrations the shorter pendulum makes before both are again in phase at the mean?',
 ['9','10','8','11'],4,'Their periods are in ratio 11:10. Eleven short-pendulum periods coincide with ten long-pendulum periods, the first common mean-position return.'),
20:('For a simple harmonic oscillator, what form does its mechanical energy have at an extreme position?',
 ['Always zero','Purely kinetic','Purely potential','Both kinetic and potential'],3,'At a turning point velocity is zero, hence kinetic energy zero and oscillation energy stored as potential energy.'),
21:('Which function describes non-periodic motion?',
 ['e^(−ωt)','sinωt','sinωt+cosωt','sin(ωt+π/4)'],1,'A decaying exponential does not repeat; the other functions are sinusoidal and periodic.'),
22:('Match the four source x–y graphs (a)–(d) in List I with the physical situations (i) energy conserved, (ii) undamped pendulum, (iii) spring restoring force, (iv) damped pendulum. Which ordered matching is correct?',
 ['(a)–(iv), (b)–(ii), (c)–(iii), (d)–(i)','(a)–(iv), (b)–(iii), (c)–(ii), (d)–(i)','(a)–(i), (b)–(iv), (c)–(iii), (d)–(ii)','(a)–(iii), (b)–(ii), (c)–(i), (d)–(iv)'],2,'Graph a decays with damping, b is the negative-slope restoring-force graph, c oscillates without damping, d is a closed conservative phase trajectory.'),
23:('From the shown x–t graph of an SHM particle, find its acceleration at t=2 s in m/s².',
 ['−π²/8','π²/16','−π²/16','π²/8'],3,'At t=2 s displacement x=+1 m. The graph repeats after T=8 s, ω=π/4 rad/s and a=−ω²x=−π²/16 m/s².'),
24:('A pendulum has period √3 s in air. Immersing it completely in a nonviscous liquid of density one-quarter the bob’s density gives what new period?',
 ['2√3 s','2/√3 s','2 s','√3/2 s'],3,'Buoyancy reduces effective gravity to g(1−1/4)=3g/4. Period grows by √(4/3), so √3×√(4/3)=2 s.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==24
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==317 and idx['chapterCounts']['Physics|Oscillations']==34
 assert set(CODES)==set(range(17,25))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[13 if name=='q23-position' else 12].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  ident=f'physics-shm-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[fig('q22-match-table')] if n==22 else [fig('q23-position')] if n==23 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-shm','section':'ex2','sourcePdf':PDF,'sourcePage':13 if n<=22 else 14,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.{13 if n<=22 else 14} · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':13 if n<=22 else 14,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED SHM EXERCISE II PDF PP.13–14 Q17–24; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[13,14],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':13 if n<=22 else 14,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Oscillations','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-shm','sourceLabel':'ALLEN PDF · SHM (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED SHM Exercise II pp.13–14: eight cards, source match table and x–t graph; Exercise II reviewed; production unverified')
if __name__=='__main__':main()
