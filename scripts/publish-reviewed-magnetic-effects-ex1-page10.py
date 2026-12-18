#!/usr/bin/env python3
"""Review rendered Magnetic Effects Exercise I p.10 Q82–94; split to Magnetism and Matter; Q92/Q93 holds."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page10-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page10-chapter-manifest.json'
CHAPTERS={'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex1z01.json'}
# Independently read from the rendered Exercise I p.13 printed grid.
PRINT_KEYS_82_TO_94=[2,4,1,4,1,4,4,2,2,2,2,2,1]
CODES=dict(zip(range(82,95),'MG0086 MG0087 MG0093 MG0094 MG0095 MG0096 MG0097 MG0098 MG0099 MG0100 MG0101 MG0102 MG0103'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-magnetism-and-matter-ex1-{name}.png'
HELD={
92:'The stem asks for the magnetic moment of paramagnetic materials without specifying atomic versus bulk moment or whether an external field is applied. Atomic moments are nonzero (as Q88 itself states); an unmagnetized bulk sample can have zero net moment while an applied field gives a nonzero moment. The printed zero choice cannot be unique without scale and field conditions.',
93:'The printed key selects electron excess and spin motion (choice 2), but unpaired electrons (choice 1) also give the permanent atomic moments responsible for paramagnetism. The alternatives overlap rather than partition causes; no unique choice is source-locked.'}
CARDS={
82:('A bar magnet with dipole moment M initially aligned with a uniform external field B is rotated by 90°. How many times the work to rotate it through 60° is required?',
 ['1/2','2','1/4','1'],2,'Rotation from alignment through θ changes potential energy by MB(1−cosθ). W90=MB and W60=MB/2, giving ratio 2.'),
83:('Where do magnetic field lines of a bar magnet intersect one another?',
 ['at neutral points','near its poles','on its equatorial axis','nowhere'],4,'A single-valued magnetic-field direction cannot have two different tangents at the same point; field lines do not intersect.'),
84:('To shield a magnetic needle from external magnetic disturbances, which container is preferable?',
 ['an iron box','a wooden box','an unspecified metallic box','none of these'],1,'A high-permeability iron enclosure diverts much of an external magnetic flux around the interior; wood and an unspecified metal do not provide comparable magnetic shielding.'),
85:('Which listed material is weakly repelled by an external magnetic field?',
 ['iron','cobalt','steel','copper'],4,'Copper is diamagnetic and is weakly repelled by an inhomogeneous magnetic field; iron, cobalt and ordinary steel are ferromagnetic.'),
86:('A diamagnetic material is put in an applied magnetic field. Compared with the field outside, what is its magnetic flux density inside?',
 ['slightly less','slightly more','very much more','the same'],1,'Diamagnetic susceptibility is small and negative, so the field inside is slightly reduced relative to the externally applied field under the usual sample comparison.'),
87:('Which enclosure material best shields a sensitive instrument from external magnetic disturbances?',
 ['nonmagnetic','diamagnetic','paramagnetic','ferromagnetic'],4,'High-permeability ferromagnetic material redirects external magnetic flux around the protected interior.'),
88:('Which classes of substances can have nonzero magnetic moments in their individual atoms?',
 ['diamagnetic','ferromagnetic','paramagnetic','both ferromagnetic and paramagnetic'],4,'Atoms with unpaired electrons can have permanent moments. Both para- and ferromagnetic classes involve such atomic moments; ideal diamagnetic atoms have no permanent net moment.'),
89:('A material has magnetic susceptibility that depends substantially on both temperature and magnetizing-field strength. Which class best fits?',
 ['diamagnetic','ferromagnetic','paramagnetic','superconductor'],2,'Ferromagnetic susceptibility is strongly temperature dependent and nonlinear in applied magnetizing field, unlike an ordinary weak-field linear paramagnet.'),
90:('Which listed property is characteristic of a ferromagnetic substance rather than the other listed ordinary material classes?',
 ['attraction to a magnet','hysteresis','temperature-independent susceptibility','directionality'],2,'Ferromagnetic domains give history-dependent magnetization and hysteresis; attraction and directional effects alone are not unique.'),
91:('What kind of hysteresis loop characterizes a hard ferromagnetic material?',
 ['narrow','broad','high mechanical hardness throughout','only a mechanically hard surface'],2,'Hard ferromagnets have large coercivity and remanence, represented by a broad hysteresis loop; mechanical hardness is not the defining magnetic property.'),
94:('Which microscopic effect is directly responsible for induced diamagnetic response to an applied field?',
 ['orbital motion of electrons','electron spin motion','mere pairing of electrons','none of these'],1,'An applied field induces changes in electron orbital motion, producing an opposing magnetic moment (Lenz response). Pairing can cancel permanent spin moments, but is not the induced-current mechanism itself.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][81:94]==PRINT_KEYS_82_TO_94 and sec['candidate_key_cells']==124
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==402 and idx['chapterCounts']['Physics|Magnetism and Matter']==0
 assert set(CODES)==set(range(82,95))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[9].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Magnetism and Matter'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==PRINT_KEYS_82_TO_94[n-82] and check
  ident=f'physics-magnetism-and-matter-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex1','sourcePdf':PDF,'sourcePage':10,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.10 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':10,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE I PDF P.10 Q82–94; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[10],
  'printed_key_pdf_page':13,'questions':review,'held_source_questions':{str(n):{'pdf_page':10,'publisher_code':CODES[n],
   'printed_key':PRINT_KEYS_82_TO_94[n-82],'chapter':'Magnetism and Matter','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise I p.10: eleven split-chapter cards, Q92/Q93 held; production unverified')
if __name__=='__main__':main()
