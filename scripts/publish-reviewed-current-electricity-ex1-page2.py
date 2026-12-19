#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise I p.2 Q1–11; hold approximate electron-current cell."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page2-source-review.json';MANIFEST='pdf-current-electricity-ex1-page2-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z01.json'}
CODES=dict(zip(range(1,12),'CE0001 CE0002 CE0003 CE0005 CE0006 CE0007 CE0009 CE0010 CE0011 CE0012 CE0013'.split()))
FIGURES={'q11-tapered-wire':((364,667,462,720),'cbe9f295908921590cba8405cba7906d7c4e7abad01e2053fe7defa299ac958e')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex1-{name}.png'
HELD={3:'Printed Q3 provides 10,000 electrons per minute and no charge approximation. With e=1.6×10⁻¹⁹ C, I=2.667×10⁻¹⁷ A, whereas keyed choice (2) is 0.25×10⁻¹⁶=2.5×10⁻¹⁷ A; an unstated e≈1.5×10⁻¹⁹ C or approximation is needed for equality. Hold rather than source-lock an exact numeric mismatch.'}
CARDS={
1:('If 10⁶ electrons per second pass through a cross-sectional area of 10⁻⁴ m², what is the current magnitude?',
 ['1.6×10⁻⁷ A','1.6×10⁻¹³ A','1×10⁻⁶ A','1×10² A'],2,'I=Ne=(10⁶ s⁻¹)(1.6×10⁻¹⁹ C)=1.6×10⁻¹³ A; area does not change total current.'),
2:('A conductor carries time-dependent current I=(2t+3t²) A for t in seconds. What charge passes a cross-section from t=2 s to t=3 s?',
 ['10 C','24 C','33 C','44 C'],2,'Q=∫₂³(2t+3t²)dt=[t²+t³]₂³=(9+27)−(4+8)=24 C.'),
4:('A wire of cross-sectional area 10⁻⁶ m² carries 40 A. It has 10²⁹ free electrons per cubic metre. What is the drift speed (use e=1.6×10⁻¹⁹ C)?',
 ['1.25×10³ m/s','2.50×10⁻³ m/s','25.0×10⁻³ m/s','250×10⁻³ m/s'],2,'vd=I/(neA)=40/(10²⁹×1.6×10⁻¹⁹×10⁻⁶)=2.50×10⁻³ m/s.'),
5:('What is the SI unit of electric current?',
 ['C','A','A/s','N/s'],2,'Electric current has SI base unit ampere, symbol A.'),
6:('When no current flows through a conductor, which statement about its free electrons is true?',
 ['the free electrons do not move','the average speed of a free electron over a long time is zero','the average velocity of a free electron over a long time is zero','the average of squares of all free-electron velocities at an instant is zero'],3,'The electrons continue random thermal motion with nonzero speed, but in equilibrium their net drift and long-time average velocity vanish.'),
7:('There are about 2×10²¹ free electrons in a 10 mm length of an ordinary copper wire. Their average drift speed is 0.25 mm/s. What is the current?',
 ['0.8 A','8 A','80 A','5 A'],2,'The drift crosses 0.25/10 of that wire length per second, giving (2×10²¹)(0.025)=5×10¹⁹ electrons/s. Multiply by e=1.6×10⁻¹⁹ C for 8 A.'),
8:('In a neon discharge tube, 2.9×10¹⁸ Ne⁺ ions move right each second and 1.2×10¹⁸ electrons move left each second. What is the conventional current (|e|=1.6×10⁻¹⁹ C)?',
 ['1 A towards right','0.66 A towards right','0.66 A towards left','zero'],2,'Both positive ions moving right and negative electrons moving left contribute rightward conventional current. I=(2.9+1.2)×10¹⁸×1.6×10⁻¹⁹≈0.656 A≈0.66 A.'),
9:('Two equal-radius wires of different materials are connected in series; their free-carrier number densities are in ratio 1:4. What is the ratio of electron drift speeds in the wires?',
 ['1 : 2','2 : 1','4 : 1','1 : 4'],3,'The series current and cross-sectional area are the same. Since vd=I/(neA), speed is inversely proportional to number density: 4:1.'),
10:('A current I in a wire of diameter d gives electron drift speed v. What drift speed is required for the same current in a wire of the same material with diameter d/2?',
 ['v/4','v/2','2v','4v'],4,'Area falls by a factor of four on halving the diameter. At fixed I and material density, vd=I/(neA) rises to 4v.'),
11:('In the pictured tapered wire carrying steady current, section P is narrower than section Q. How do electron drift speeds vP and vQ compare?',
 ['vP=vQ','vP<vQ','vP>vQ','data is insufficient'],3,'Charge continuity fixes current through both sections. In the same wire vd=I/(neA); the smaller area at P gives vP>vQ.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==104
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==381 and idx['chapterCounts']['Physics|Current Electricity']==77
 assert set(CODES)==set(range(1,12))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[1].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[fig('q11-tapered-wire')] if n==11 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex1','sourcePdf':PDF,'sourcePage':2,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.2 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':2,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE I PDF P.2 Q1–11; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[2],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':2,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise I p.2: ten cards, Q3 held, one source figure; production unverified')
if __name__=='__main__':main()
