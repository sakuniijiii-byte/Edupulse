#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise I p.4 Q21–30; source diagram axes and conductor dimensions retained."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page4-source-review.json';MANIFEST='pdf-current-electricity-ex1-page4-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z03.json'}
CODES=dict(zip(range(21,31),'CE0023 CE0024 CE0025 CE0026 CE0027 CE0028 CE0029 CE0030 CE0031 CE0032'.split()))
FIGURES={'q21-rectangular-conductor':((97,131,251,206),'36871abf3e31f30a708420309d11557a54b654e03b6e08882acffe2156851560'),
'q24-metal-iv-lines':((222,540,296,630),'e96b8aaf95acbf4c51098b83a27ca46f0b04f75934f7ac95ca66b6a4fdf9a677')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex1-{name}.png'
HELD={}
CARDS={
21:('A uniform rectangular conductor in the pictured orientation has mutually perpendicular dimensions 4a along AB, a along CD and 2a along EF. If its resistance between AB, CD and EF is x, y and z respectively, how are x, y and z ordered?',
 ['x=y=z','x>y>z','y>x>z','x>z>y'],4,'For a uniform block with dimensions 4a×a×2a and current along dimension d, R=ρd²/(8a³). AB length 4a is greatest, EF length 2a is intermediate and CD length a is least: x>z>y.'),
22:('For an ordinary metallic conductor, which listed change increases its specific resistance (resistivity)?',
 ['increase in temperature','increase in cross-sectional area','increase in cross-sectional area and decrease in length','decrease in cross-sectional area'],1,'Resistivity is a material property independent of specimen dimensions; metallic resistivity usually increases with temperature.'),
23:('A wire has temperature coefficient 0.00125 °C⁻¹ referenced to 0 °C. Its resistance is 1 Ω at 300 K. At which listed temperature is its resistance 2 Ω?',
 ['1154 K','1127 K','600 K','1400 K'],2,'Take 300 K≈27 °C. With R(T)=R0(1+αT), doubling relative to 27 °C requires 1+αT=2(1+α×27), hence T≈854 °C=1127 K.'),
24:('The pictured I-versus-V graph for a metallic conductor has a steeper line at T₁ than at T₂. How do the temperatures compare?',
 ['T₁>T₂','T₁=T₂','nothing can be said about T₁ and T₂','T₁<T₂'],4,'Slope of I against V is conductance 1/R; the steeper line has lower R. For a metal, resistance rises with temperature, so T₁<T₂.'),
25:('Two wires in parallel have equivalent resistance 6/5 Ω. When one wire breaks, the remaining equivalent resistance is 2 Ω. What was the resistance of the broken wire?',
 ['3/5 Ω','2 Ω','6/5 Ω','3 Ω'],4,'Let the intact wire be 2 Ω and the broken wire R. Then 2R/(2+R)=6/5, which gives R=3 Ω.'),
26:('A copper wire has temperature coefficient of resistance 4×10⁻³ °C⁻¹ at 0 °C. At what temperature does its resistance become three times its 0 °C value?',
 ['400 °C','450 °C','500 °C','600 °C'],3,'R(T)=R0(1+αT); setting 1+0.004T=3 gives T=500 °C.'),
27:('Copper and silicon are cooled from 300 K to 60 K. In which direction do their specific resistances typically change?',
 ['decreases in copper but increases in silicon','increases in copper but decreases in silicon','increases in both','decreases in both'],1,'Metallic copper loses lattice scattering when cooled, reducing resistivity; semiconductor silicon loses thermally generated carriers and its resistivity increases.'),
28:('Two unlike resistances R₁ and R₂ have temperature coefficients α and −β, respectively. Their series resistance is independent of temperature. What is R₁/R₂ at 0 °C?',
 ['α/β','(α+β)/(α−β)','(α²+β²)/(αβ)','β/α'],4,'The net first-order temperature term must cancel: αR₁−βR₂=0, so R₁/R₂=β/α.'),
29:('A metal wire of resistance R is cut into three equal lengths, which are then joined side by side to form a wire of one-third the original length. What is its resistance?',
 ['R','3R','R/9','R/3'],3,'Each of the three pieces has resistance R/3. In parallel their equivalent is (R/3)/3=R/9.'),
30:('How can resistors of 2 Ω, 3 Ω and 6 Ω be connected to give 4 Ω equivalent resistance?',
 ['3 Ω in series with 2 Ω∥6 Ω','6 Ω in series with 2 Ω∥3 Ω','2 Ω in series with 3 Ω∥6 Ω','2 Ω in parallel with 3 Ω∥6 Ω'],3,'3 Ω∥6 Ω=2 Ω; place the given 2 Ω resistor in series to get 4 Ω.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==104
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==383 and idx['chapterCounts']['Physics|Current Electricity']==96
 assert set(CODES)==set(range(21,31))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[3].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[fig({21:'q21-rectangular-conductor',24:'q24-metal-iv-lines'}[n])] if n in (21,24) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex1','sourcePdf':PDF,'sourcePage':4,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.4 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':4,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE I PDF P.4 Q21–30; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[4],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':4,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise I p.4: ten cards, two source figures; production unverified')
if __name__=='__main__':main()
