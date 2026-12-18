#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise II p.15 Q31–36; complete NEET review and answer grid."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex2-page15-source-review.json';MANIFEST='pdf-electrostatics-ex2-page15-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex2z05.json',
 'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex2z05.json'}
CODES=dict(zip(range(31,37),'ES0248 ES0249 ES0250 ES0251 ES0252 ES0253'.split()))
FIGURES={'q33-dipole-P':((79,365,268,434),'6d81e688187b96f768aabe3651639cbcf3e7f0732daf72290400313a8676759f')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex2-{name}.png'
HELD={}
CARDS={
31:('A dipole of length 2 cm in an electric field 2×10⁵ N/C makes an angle 30° and experiences torque 4 N m. What is the charge magnitude on either end?',
 ['6 mC','4 mC','2 mC','8 mC'],3,'τ=qLEsinθ. Thus q=4/(0.02·2×10⁵·½)=2×10⁻³ C=2 mC. This is a separately printed 2023 question with different options from Exercise II Q5.'),
32:('If the net electric flux ∮E⃗·dS⃗ through a closed surface is zero, which statement necessarily follows?',
 ['the electric-field magnitude on the surface is constant','all charges must be inside the surface','the field inside must be uniform','the number of field lines entering equals the number leaving'],4,'Zero net flux means as much outward as inward flux across the surface. It does not imply zero field or any particular interior charge arrangement.'),
33:('The pictured dipole has −q and +q at x=−3 cm and x=+3 cm. Point P lies at x=+5 cm. What is its electric potential in units of 10² V if k=1/(4πε₀)?',
 ['(5/8)qk','(8/5)qk','(8/3)qk','(3/8)qk'],4,'P is 2 cm from +q and 8 cm from −q. V=kq(1/0.02−1/0.08)=37.5kq V=(3/8)kq×10² V.'),
34:('By Gauss’s electrostatic law, on what does the total electric flux through a closed surface depend?',
 ['area of the surface','quantity of charges enclosed by the surface','shape of the surface','volume enclosed by the surface'],2,'Gauss’s law is Φ=Qenclosed/ε₀, independent of area, shape or volume.'),
35:('Charge Q μC is placed at the centre of a cube. What flux in SI units emerges from any one face?',
 ['Q×10⁻⁶/ε₀','2Q×10⁻³/(3ε₀)','Q×10⁻³/(6ε₀)','Q×10⁻⁶/(6ε₀)'],4,'Total enclosed charge is Q×10⁻⁶ C, giving total flux Q×10⁻⁶/ε₀. Symmetry shares it equally among six faces.'),
36:('A conducting sphere of radius R is charged. What is the electric field magnitude at r>R if its surface potential is V?',
 ['rV/R²','R²V/r³','RV/r²','V/r'],3,'V=kQ/R and exterior E=kQ/r², so E=RV/r².')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==36
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==354 and idx['chapterCounts']['Physics|Electric Charges and Fields']==25 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==26
 assert set(CODES)==set(range(31,37))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
  chapter='Electrostatic Potential and Capacitance' if n in (33,36) else 'Electric Charges and Fields'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[fig('q33-dipole-P')] if n==33 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex2','sourcePdf':PDF,'sourcePage':15,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.15 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':15,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE II PDF P.15 Q31–36; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[15],
  'printed_key_pdf_page':15,'questions':review,'held_source_questions':{str(n):{'pdf_page':15,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Electrostatics Exercise II p.15: six cards, one source diagram; production unverified')
if __name__=='__main__':main()
