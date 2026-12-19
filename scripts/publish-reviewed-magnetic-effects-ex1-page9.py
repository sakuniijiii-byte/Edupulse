#!/usr/bin/env python3
"""Review rendered Magnetic Effects Exercise I p.9 Q70–81; Q77 turn-count hold."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page9-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page9-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z08.json'}
# Independently read from the rendered Exercise I p.13 printed key grid.
PRINT_KEYS_70_TO_81=[2,4,3,1,2,3,2,1,3,1,2,1]
CODES=dict(zip(range(70,82),'MG0073 MG0074 MG0075 MG0076 MG0077 MG0078 MG0079 MG0080 MG0081 MG0082 MG0084 MG0085'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex1-{name}.png'
HELD={77:'The printed key selects I=M/A, valid for a single turn, but the stem says only a current-carrying coil, area A and magnetic moment M. It does not specify turn count; in general M=nIA, so I=M/(nA). Withhold the unstated single-turn premise.'}
CARDS={
70:('A single circular loop of radius R produces a magnetic field B at its centre. What is the magnitude of its magnetic dipole moment?',
 ['BR³/(2πμ₀)','2πBR³/μ₀','BR²/(2πμ₀)','2πBR²/μ₀'],2,'Since B=μ₀I/(2R), I=2BR/μ₀. The loop moment is IπR²=2πBR³/μ₀.'),
71:('A circular single-turn loop of radius 5 cm carries 0.1 A. What is its magnetic dipole moment?',
 ['1.32×10⁻⁴ A·m²','2.62×10⁻⁴ A·m²','5.25×10⁻⁴ A·m²','7.85×10⁻⁴ A·m²'],4,'M=IπR²=0.1×π×(0.05)²≈7.85×10⁻⁴ A·m².'),
72:('An electron revolves 6.8×10¹⁵ times per second in a circular orbit of radius 5.1×10⁻¹¹ m. Approximately what is the equivalent current magnitude?',
 ['5.1×10⁻³ A','6.8×10⁻³ A','1.1×10⁻³ A','2.2×10⁻³ A'],3,'One electron charge passes a point every revolution; I=ef=(1.6×10⁻¹⁹)(6.8×10¹⁵)≈1.1×10⁻³ A.'),
73:('A coil has n turns, area A per turn and current i. What is its magnetic dipole moment?',
 ['niA','n²iA','niA²','ni/√A'],1,'Dipole moment magnitude is number of turns times current times area per turn: M=niA.'),
74:('An electron orbit of radius 1 Å gives a magnetic field of 16 T at its centre. What is its angular frequency? Take e=1.6×10⁻¹⁹ C and μ₀=4π×10⁻⁷ N/A².',
 ['20π×10¹⁶ rad/s','10×10¹⁶ rad/s','[5/(2π)]×10¹⁶ rad/s','[5/(4π)]×10¹⁶ rad/s'],2,'I=eω/(2π) and B=μ₀I/(2R)=μ₀eω/(4πR). Thus ω=4πRB/(μ₀e)=10¹⁷ rad/s=10×10¹⁶ rad/s.'),
75:('A circular conducting loop carries current I and is placed in a uniform magnetic field B perpendicular to its plane. What is the resultant magnetic force on the complete loop?',
 ['IRB','2πIRB','zero','πIRB'],3,'In a uniform field the vector sum around a closed loop is I∮dℓ×B=0. Individual elements experience forces, but net translational force is zero.'),
76:('What is the SI unit of magnetic dipole moment of a current loop?',
 ['A/m','A·m²','T·m/A','T·m/A²'],2,'M=IA, with current in amperes and area in square metres, so the unit is A·m².'),
78:('An electron revolves 6.6×10¹⁵ times per second in a hydrogen orbit of radius 0.53 Å. What is the approximate magnetic-field magnitude at the centre? Take e=1.6×10⁻¹⁹ C.',
 ['0.125 T','1.25 T','12.5 T','125 T'],3,'B=μ₀ef/(2R)=(4π×10⁻⁷)(1.6×10⁻¹⁹)(6.6×10¹⁵)/(2×0.53×10⁻¹⁰)≈12.5 T.'),
79:('A current loop of area 0.01 m² carrying 10 A is held with its plane perpendicular to a uniform magnetic field of 0.1 T. What torque acts on it?',
 ['0 N·m','0.001 N·m','0.01 N·m','1.1 N·m'],1,'The loop normal and dipole moment are parallel to B when its plane is perpendicular to B; τ=M×B=0.'),
80:('For a current-carrying coil in a uniform magnetic field B, when is the torque magnitude maximum?',
 ['when its plane is perpendicular to B','when its plane is parallel to B','when its plane is at 45° to B','when its plane is at 60° to B'],2,'Torque τ=MB sinθ is maximum when the dipole moment (normal to the coil plane) is perpendicular to B, i.e. the plane is parallel to B.'),
81:('If a magnetic field lies parallel to the plane of a current-carrying coil, what is the magnitude of its magnetic torque?',
 ['maximum','minimum','zero','none of these'],1,'The coil moment is normal to its plane and therefore perpendicular to B, giving maximum τ=MB.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][69:81]==PRINT_KEYS_70_TO_81 and sec['candidate_key_cells']==124
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==401 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==64
 assert set(CODES)==set(range(70,82))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[8].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==PRINT_KEYS_70_TO_81[n-70] and check
  ident=f'physics-moving-charges-and-magnetism-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex1','sourcePdf':PDF,'sourcePage':9,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.9 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':9,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE I PDF P.9 Q70–81; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[9],
  'printed_key_pdf_page':13,'questions':review,'held_source_questions':{str(n):{'pdf_page':9,'publisher_code':CODES[n],
   'printed_key':PRINT_KEYS_70_TO_81[n-70],'chapter':'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise I p.9: eleven cards, Q77 turn-count hold; production unverified')
if __name__=='__main__':main()
