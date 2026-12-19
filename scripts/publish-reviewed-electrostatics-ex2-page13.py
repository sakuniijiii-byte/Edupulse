#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise II p.13 Q16–22; hold impossible uniform-field dipole translation."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex2-page13-source-review.json';MANIFEST='pdf-electrostatics-ex2-page13-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex2z03.json',
 'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex2z03.json'}
CODES=dict(zip(range(16,23),'ES0233 ES0234 ES0235 ES0236 ES0237 ES0238 ES0239'.split()))
FIGURES={'q18-shell-potential-graphs':((70,551,286,724),'f212a32148003fc6c468f455f59221ec950cba6ad5d06a33174da6e8a90b4f65')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex2-{name}.png'
HELD={19:'The printed +q-left/−q-right dipole is exactly antiparallel to the uniform rightward field. An ideal dipole in a uniform field has zero net translational force and zero torque when exactly antiparallel. The keyed choice (2) asserts it moves right as its potential energy decreases; neither translational motion nor a direction of spontaneous rotation follows without an unstated disturbance or nonuniform field.'}
CARDS={
16:('For a short dipole of moment p⃗, what is its electric field vector at distance r in its equatorial plane, with r much greater than charge separation?',
 ['p⃗/(4πε₀r³)','2p⃗/(4πε₀r³)','−p⃗/(4πε₀r²)','−p⃗/(4πε₀r³)'],4,'In the far-field equatorial plane E⃗ points opposite p⃗ and has magnitude kp/r³.'),
17:('What is the order of acceleration of an electron attracted to a proton 1.6 Å away? Use mₑ≈9×10⁻³¹ kg, e=1.6×10⁻¹⁹ C and k=9×10⁹ SI units.',
 ['10²⁴ m/s²','10²³ m/s²','10²² m/s²','10²⁵ m/s²'],3,'a=ke²/(mₑr²)=9×10⁹(1.6×10⁻¹⁹)²/[9×10⁻³¹(1.6×10⁻¹⁰)²]≈10²² m/s².'),
18:('Which of the four pictured V-versus-r graphs describes potential from the centre of a positively charged thin metallic spherical shell of radius R?',
 ['graph (1)','graph (2)','graph (3)','graph (4)'],2,'Inside and at the shell, V is constant kQ/R; outside, V=kQ/r decreases continuously. Only graph (2) shows both pieces.'),
20:('Two charged spherical conductors of radii R₁ and R₂ are joined by a wire. What is the ratio σ₁/σ₂ of their surface charge densities at equilibrium?',
 ['R₁/R₂','R₂/R₁','√(R₁/R₂)','R₁²/R₂²'],2,'Equal potentials imply Q₁/R₁=Q₂/R₂. As σ=Q/(4πR²), their surface-density ratio is R₂/R₁.'),
21:('Twenty-seven identical drops each at potential 220 V combine into one larger spherical drop. What is its potential?',
 ['660 V','1320 V','1520 V','1980 V'],4,'The merged radius is three times a small radius, while total charge is 27 times one drop’s charge; V scales by 27/3=9, giving 1980 V.'),
22:('Charges √3Q, −√3Q and √3Q occupy an equilateral triangle of side L. How much external work moves test charge q from the midpoint of the side joining the unlike charges to the triangle centre?',
 ['k√3Qq/L','kQq/(√3L)','k√2Qq/L','kQq/L'],4,'At the midpoint, the unlike pair cancels and the third charge contributes 2kQ/L. At the centre all three charges are at L/√3, giving 3kQ/L. Thus qΔV=kQq/L.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==36
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==350 and idx['chapterCounts']['Physics|Electric Charges and Fields']==19 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==18
 assert set(CODES)==set(range(16,23))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[12].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Electrostatic Potential and Capacitance' if n in (18,20,21,22) else 'Electric Charges and Fields'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[fig('q18-shell-potential-graphs')] if n==18 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex2','sourcePdf':PDF,'sourcePage':13,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.13 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':13,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE II PDF P.13 EXCEPT Q19 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[13],
  'printed_key_pdf_page':15,'questions':review,'held_source_questions':{str(n):{'pdf_page':13,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Electric Charges and Fields','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-electrostatics','sourceLabel':'ALLEN PDF · Electrostatics (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Electrostatics Exercise II p.13: six cards, one full four-choice graph, Q19 held; production unverified')
if __name__=='__main__':main()
