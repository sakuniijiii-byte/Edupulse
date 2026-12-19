#!/usr/bin/env python3
"""Review rendered Magnetic Effects Exercise I p.7 Q49–59; Q56/Q58 ambiguity holds."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page7-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page7-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z06.json'}
# Independently read from the rendered Exercise I PDF p.13 key grid.
PRINT_KEYS_49_TO_59=[1,1,1,3,1,3,1,3,2,3,3]
CODES={n:('MG0135' if n==56 else f'MG{n+1:04}') for n in range(49,60)}
FIGURES={'q54-wire-force':((129,630,259,727),'5e2076ef67af5d9be5705e6ce214be350fb9c3ed562ef90a56aef954ef5bd6fb')}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex1-{name}.png'
HELD={
56:'The printed question asks which angle condition nonzero magnetic force implies. Choice 3 excludes 0° and 180°, but choice 2 (the angle can differ from 90°) is also true for any nonparallel angle such as 30°. The modal wording does not make the printed key uniquely correct; withhold both-true alternatives.',
58:'Choice 3 gives mutually perpendicular E, B and v with v=E/B, but these conditions do not fix the handedness. For a proton, E=-v×B is additionally required for zero total force; the stated triple could instead have E parallel to v×B and double the force. Withhold the unstated orientation.'}
CARDS={
49:('An electron moves at speed v on a circle of radius r in a uniform transverse magnetic field B. What is its charge-to-mass magnitude e/m?',
 ['v/(Br)','B/(rv)','Bvr','vr/B'],1,'From evB=mv²/r, e/m=v/(Br).'),
50:('A proton, deuteron and alpha particle are accelerated through the same potential, then enter the same transverse magnetic field. What is the ratio of their orbit radii?',
 ['1:√2:√2','2:2:1','1:2:1','1:1:1'],1,'r=√(2mV/(|q|B²)). Relative m/|q| values are 1,2,4/2=2, so radii are 1:√2:√2.'),
51:('A charged particle travels perpendicular to a uniform magnetic field. Which property remains constant under magnetic force alone?',
 ['its speed','the direction of its motion','its acceleration vector','its velocity vector'],1,'Magnetic force is perpendicular to velocity, so it changes direction but does no work; speed remains constant.'),
52:('When does a magnetic field exert force on a charged particle?',
 ['always','never','when the particle moves across magnetic-field lines','when it moves exactly along magnetic-field lines'],3,'F=q(v×B) is nonzero when the charged particle has a nonzero velocity component across the field lines; it vanishes for parallel motion.'),
53:('A proton and an alpha particle enter the same transverse magnetic field at equal speeds. What is the ratio of proton to alpha circular orbit radii?',
 ['1:2','1:4','1:16','4:1'],1,'r=mv/(|q|B). Alpha mass is approximately 4 times proton mass while its charge magnitude is 2 times; therefore alpha radius is twice proton radius.'),
54:('In the pictured arrangement, current I flows up a very long straight wire. At point P to its right, a positive charge Q moves right along +x. What is the direction of its magnetic force?',
 ['along +x','along −y','along +y','along −x'],3,'At P, the upward-current wire produces B into the page (−z). For positive Q moving along +x, F=Qv×B points +x×(−z)=+y.'),
55:('In a Thomson velocity selector with mutually perpendicular electric and magnetic fields E and B, what is the speed of an undeflected electron beam when the fields oppose in force?',
 ['|E|/|B|','|E×B|','|B|/|E|','E²/B²'],1,'For a particle passing straight through crossed fields with opposite electric and magnetic forces, |q|E=|q|vB and v=|E|/|B|.'),
57:('A charge q moving at velocity v in both an electric field E and a magnetic field B experiences which total Lorentz force?',
 ['q(v×B)','qE+q(v×B)','qE+q(B×v)','qB+q(E×v)'],2,'The Lorentz force is F=q(E+v×B); the cross-product order is v×B.'),
59:('A charged particle is released from rest in a region with constant uniform electric and magnetic fields parallel to one another. What path does it follow?',
 ['circular','helical','straight','elliptical'],3,'Electric force accelerates the particle along E, parallel to B. Velocity remains parallel to B, so the magnetic part q(v×B)=0 at all times and the path is a straight line.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][48:59]==PRINT_KEYS_49_TO_59 and sec['candidate_key_cells']==124
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==399 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==47
 assert set(CODES)==set(range(49,60))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
  chapter='Moving Charges and Magnetism'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==PRINT_KEYS_49_TO_59[n-49] and check
  ident=f'physics-moving-charges-and-magnetism-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig('q54-wire-force')] if n==54 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex1','sourcePdf':PDF,'sourcePage':7,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.7 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':7,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE I PDF P.7 Q49–59; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[7],
  'printed_key_pdf_page':13,'questions':review,'held_source_questions':{str(n):{'pdf_page':7,'publisher_code':CODES[n],
   'printed_key':PRINT_KEYS_49_TO_59[n-49],'chapter':'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise I p.7: nine cards, Q56/Q58 held, one original diagram; production unverified')
if __name__=='__main__':main()
