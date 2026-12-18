#!/usr/bin/env python3
"""Review rendered Wave Motion Exercise II p.5 Q30–40; source-read sound speed, echo and beats."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - WAVE MOTION (1).pdf'
REVIEW='pdf-wave-motion-ex1-page5-source-review.json';MANIFEST='pdf-wave-motion-ex1-page5-chapter-manifest.json'
CHAPTERS={'Waves':'physics-waves-allen-pdf-wave-motion-ex1z04.json'}
CODES={n:f'WM{n+1:04}' for n in range(30,41)}
FIGURES={}
def fig(name):return f'pdf-figures/physics-wave-motion-ex1-{name}.png'
HELD={}
CARDS={
30:('When a sound wave passes from air into water, which wave quantity stays constant?',
 ['Wavelength','Speed','Frequency','Intensity'],3,'Boundary conditions preserve oscillation frequency, while speed and wavelength change.'),
31:('What is Newton’s isothermal formula for sound speed in a gas at pressure p and density ρ?',
 ['√(2p/ρ)','√(p/ρ)','√(ρ/p)','(3/2)√(p/ρ)'],2,'Newton used isothermal bulk modulus B=p, so v=√(B/ρ)=√(p/ρ).'),
32:('A sound has intensity level 30 dB relative to reference I₀. What is I/I₀?',
 ['1000','3000','300','30'],1,'β=10log₁₀(I/I₀), so I/I₀=10^(30/10)=1000.'),
33:('At the same temperature how does sound speed in moist air vₘ compare with dry air vᵈ?',
 ['vₘ<vᵈ','vₘ>vᵈ','vᵈ≫vₘ','vₘ=vᵈ'],2,'Replacing some heavier dry-air molecules by lighter water vapor reduces mean molar mass and raises sound speed.'),
34:('A sine wave has amplitude A, wavelength λ and wave speed V. Under what condition does V equal maximum transverse particle speed?',
 ['A=λ/(2π)','Never','λ=3A/(2π)','A=2πλ'],1,'Wave speed V=ωλ/(2π); particle vmax=Aω. Equality requires A=λ/(2π).'),
35:('Two singers are modeled as oscillators with the same energy and mass; B’s frequency is one eighth A’s. If A has displacement amplitude a, what is B’s amplitude?',
 ['2a','8a','4a','a'],2,'Equal oscillator energies E∝ω²A² require amplitude inversely proportional to frequency, so B has 8a.'),
36:('At equal pressure, two monatomic gases have densities ρ₁/ρ₂=4. What is their sound-speed ratio v₁/v₂?',
 ['1/4','1/2','2','4'],2,'Both have equal γ, and v=√(γp/ρ). Thus v₁/v₂=√(ρ₂/ρ₁)=1/2.'),
37:('An SHM particle has period 12 s. What phase difference accumulates between times 3 and 4 s?',
 ['π/4','3π/5','π/6','π/2'],3,'Δφ=ωΔt=(2π/12)×1=π/6 radians.'),
38:('A sound wave has speed V in a medium. If density doubles while its elastic modulus is kept fixed, what is the new speed?',
 ['√2 V','V','V/√2','2V'],3,'At fixed elasticity v=√(B/ρ); doubled density reduces v by √2.'),
39:('A man on a cliff hears an echo from another mountain one second after clapping. At sound speed 340 m/s, how far is the reflector?',
 ['680 m','340 m','170 m','85 m'],3,'The one-second interval covers the round trip, so distance=340×1/2=170 m.'),
40:('Two same-direction SHM displacements are y₁=a₁sinωt and y₂=a₂sin(ωt+φ). What is resultant amplitude?',
 ['a₁²+a₂²+2a₁a₂cosφ','√(a₁²+a₂²+2a₁a₂cosφ)','√(a₁²+a₂²−2a₁a₂cosφ)','a₁²+a₂²−2a₁a₂cosφ'],2,'Vector addition of two same-frequency oscillations gives amplitude squared a₁²+a₂²+2a₁a₂cosφ.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-motion-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==100
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==333 and idx['chapterCounts']['Physics|Waves']==76
 assert set(CODES)==set(range(30,41))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
  chapter='Waves'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-wave-motion-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-wave-motion','section':'ex1','sourcePdf':PDF,'sourcePage':5,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.5 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':5,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED WAVE MOTION EXERCISE I PDF P.5 Q30–40; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[5],
  'printed_key_pdf_page':11,'questions':review,'held_source_questions':{str(n):{'pdf_page':5,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Oscillations','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-wave-motion','sourceLabel':'ALLEN PDF · Wave Motion (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Wave Motion Exercise I p.5: eleven cards, sound, echoes and phase; production unverified')
if __name__=='__main__':main()
