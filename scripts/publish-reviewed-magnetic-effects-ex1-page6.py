#!/usr/bin/env python3
"""Review rendered Magnetic Effects Exercise I p.6 Q39–48; source-locked particle motion."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page6-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page6-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z05.json'}
# Independently read from the rendered Exercise I p.13 printed key grid.
PRINT_KEYS_39_TO_48=[1,1,4,2,1,3,3,4,4,4]
CODES={39:'MG0040',40:'MG0041',41:'MG0042',42:'MG0043',43:'MG0044',44:'MG0045',45:'MG0046',46:'MG0047',47:'MG0048',48:'MG0049'}
FIGURES={}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex1-{name}.png'
HELD={}
CARDS={
39:('Two particles with the same charge start at rest and are accelerated through the same potential V. They enter the same transverse magnetic field and follow circles of radii r₁ and r₂. What is their mass ratio m₁/m₂?',
 ['(r₁/r₂)²','(r₂/r₁)²','r₁/r₂','r₂/r₁'],1,'qV=mv²/2 and r=mv/(|q|B) imply r²=2mV/(|q|B²). With equal q, V and B, mass is proportional to r².'),
40:('An alpha particle moving perpendicular to a 0.2 T magnetic field experiences a force of 3.84×10⁻¹⁴ N. What is its speed? Take its charge magnitude as 3.2×10⁻¹⁹ C.',
 ['6.0×10⁵ m/s','5.0×10⁵ m/s','1.2×10⁶ m/s','3.8×10⁶ m/s'],1,'F=|q|vB gives v=3.84×10⁻¹⁴/(3.2×10⁻¹⁹×0.2)=6.0×10⁵ m/s.'),
41:('An electron enters a uniform magnetic field with velocity parallel to and in the same direction as the field. What happens to its velocity due to the magnetic field?',
 ['it turns right','it turns left','its speed increases','it remains unchanged'],4,'The Lorentz magnetic force q(v×B)=0 for parallel vectors, independent of the sign of charge.'),
42:('A particle has |q|/m=10⁸ C/kg and speed 3×10⁵ m/s. It enters a uniform 0.3 T magnetic field at 30° to the field. What is the radius of its helical path?',
 ['0.01 cm','0.5 cm','1 cm','2 cm'],2,'Only the perpendicular speed v sin30°=1.5×10⁵ m/s sets the radius. r=v⊥/[(|q|/m)B]=1.5×10⁵/(10⁸×0.3)=0.005 m=0.5 cm.'),
43:('When a charged particle enters a time-independent uniform magnetic field, what happens to its kinetic energy under magnetic force alone?',
 ['it remains constant','it increases','it decreases','it becomes zero'],1,'Magnetic force is perpendicular to velocity and does no work, so kinetic energy remains constant.'),
44:('Two particles have equal charge magnitudes and equal kinetic energy. In the same uniform magnetic field they describe circular paths with radii r₁ and r₂. What is m₁/m₂?',
 ['r₁/r₂','(r₁/r₂)^(1/2)','(r₁/r₂)²','r₂/r₁'],3,'r=p/(|q|B)=√(2mK)/(|q|B), so with equal kinetic energy K and charge, m∝r².'),
45:('An electron of mass m and kinetic energy E enters perpendicular to a uniform magnetic field B. What is its frequency of circular motion?',
 ['eE/(qVB)','2πm/(eB)','eB/(2πm)','2m/(eBE)'],3,'The nonrelativistic cyclotron frequency is f=|q|B/(2πm)=eB/(2πm), independent of kinetic energy E.'),
46:('In a mass spectrograph, ion A has mass number 24 and charge +e, ion B has mass number 22 and charge +2e. They enter the same transverse field with equal speed. What is r_A/r_B?',
 ['11/24','12/11','11/22','24/11'],4,'r=mv/(|q|B). Therefore r_A/r_B=(24/e)/(22/(2e))=24/11.'),
47:('A charged particle moves exactly along the direction of a magnetic field. What magnetic force acts on it?',
 ['along its velocity','opposite to its velocity','perpendicular to its velocity','zero'],4,'F=q(v×B)=0 because v and B are parallel.'),
48:('An electron of kinetic energy 7.2×10⁻¹⁸ J follows a circular path perpendicular to a 9×10⁻⁵ T magnetic field. Approximately what is its orbital radius? Use mₑ=9.1×10⁻³¹ kg and e=1.6×10⁻¹⁹ C.',
 ['1.25 cm','2.5 m','2.5 cm','25.0 cm'],4,'r=√(2mₑK)/(eB)≈√(2×9.1×10⁻³¹×7.2×10⁻¹⁸)/(1.6×10⁻¹⁹×9×10⁻⁵)≈0.251 m≈25.0 cm.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][38:48]==PRINT_KEYS_39_TO_48 and sec['candidate_key_cells']==124
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==398 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==37
 assert set(CODES)==set(range(39,49))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[5].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==PRINT_KEYS_39_TO_48[n-39] and check
  ident=f'physics-moving-charges-and-magnetism-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex1','sourcePdf':PDF,'sourcePage':6,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.6 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':6,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE I PDF P.6 Q39–48; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[6],
  'printed_key_pdf_page':13,'questions':review,'held_source_questions':{str(n):{'pdf_page':6,'publisher_code':CODES[n],
   'printed_key':PRINT_KEYS_39_TO_48[n-39],'chapter':'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise I p.6: ten cards, no source figures; production unverified')
if __name__=='__main__':main()
