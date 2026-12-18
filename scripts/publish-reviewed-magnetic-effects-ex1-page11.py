#!/usr/bin/env python3
"""Review rendered Magnetic Effects Exercise I p.11 Q95–108; Q95 held; watch-glass figure."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page11-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page11-chapter-manifest.json'
CHAPTERS={'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex1z02.json'}
# Independently read from rendered Exercise I p.13 printed grid.
PRINT_KEYS_95_TO_108=[2,4,2,2,4,2,1,2,1,3,2,3,2,3]
CODES={n:f'MG{n+9:04}' for n in range(95,109)}
FIGURES={'q98-watch-glass':((118,395,221,443),'92ae66717a148a029032e0fb83c239871f9123a604d18a915a49bb6c763be708')}
def fig(name):return f'pdf-figures/physics-magnetism-and-matter-ex1-{name}.png'
HELD={
95:'The stem asks for the magnetic moment of diamagnetic materials without specifying whether it means permanent atomic moment (zero for ideal paired-electron atoms), induced moment in an applied magnetic field (nonzero and opposite to B), or an unmagnetized bulk sample. Printed zero choice requires an unstated meaning and condition.',
102:'The printed answer grid marks choice 2, 1.04, for relative permeability of air. Air is approximately 1 (choice 4) to the supplied precision; μr≈1.00000037 under ordinary conditions, not 1.04. Withhold this incorrect printed key.',
107:'The stem says only magnetic substance, not ferromagnetic material or temperature relative to its Curie point. Diamagnetic susceptibility is nearly temperature independent (as Q96 states), while other magnetic classes respond differently. The printed universal claim that it loses magnetism on heating is not supported for every magnetic substance.'}
CARDS={
96:('Which set of statements describes an ordinary weak diamagnetic material: relative permeability μᵣ<1; susceptibility χ small and negative; and χ approximately independent of temperature?',
 ['only μᵣ<1','only χ is small and negative','only approximate temperature independence','all three'],4,'Ordinary weak diamagnets have χ<0 with |χ|≪1, μᵣ≈1+χ<1 and a susceptibility largely independent of temperature.'),
97:('How does the area enclosed by the B–H hysteresis loop of soft iron compare with that of ordinary hard steel?',
 ['greater','smaller','equal','none of these'],2,'Soft iron has low coercivity and a narrow hysteresis loop; hard steel has a broader loop, so the soft-iron area is smaller.'),
98:('In the pictured watch glass between N and S magnet poles, the liquid rises into a mound over the stronger-field gap. Which class of magnetic material is the liquid?',
 ['ferromagnetic','paramagnetic','diamagnetic','nonmagnetic'],2,'A paramagnetic liquid is weakly drawn toward the stronger magnetic field near the pole gap, raising its surface there; a diamagnetic liquid would be displaced away.'),
99:('Which listed alloy is used for powerful permanent magnets?',
 ['cobalt','aluminium','tin-coal','cobalt-steel'],4,'Cobalt steel is a hard ferromagnetic alloy with substantial coercivity and remanence, suitable for a strong permanent magnet.'),
100:('What happens to an ordinary ferromagnetic material above its Curie temperature?',
 ['it becomes diamagnetic','it becomes paramagnetic','its susceptibility becomes exactly zero','its magnetism is explained only by orbital motion'],2,'Long-range ferromagnetic domain order disappears above the Curie temperature; the material becomes paramagnetic with nonzero positive susceptibility.'),
101:('In the standard magnetization demonstration, a diamagnetic rod placed in a strong magnetic field aligns its long axis at right angles to the field. Which material class does that identify?',
 ['diamagnetic','paramagnetic','ferromagnetic','low ferromagnetic'],1,'In the intended rod-orientation demonstration, the weakly repelled diamagnetic rod lies across the applied field, unlike a paramagnetic rod that aligns along it.'),
103:('A magnetic material has susceptibility χ=−0.004. How is it classified?',
 ['diamagnetic','paramagnetic','ferromagnetic','nonmagnetic'],1,'A negative magnetic susceptibility signals diamagnetism.'),
104:('What is a direct measure of the magnetic hardness of a ferromagnetic material?',
 ['remanent magnetization','hysteresis energy loss','coercivity','Curie temperature'],3,'Magnetic hardness describes resistance to demagnetization, measured by the reverse field (coercivity) needed to bring magnetization toward zero.'),
105:('A material has relative permeability μᵣ=0.9999. Which magnetic class is it?',
 ['paramagnetic','diamagnetic','ferromagnetic','nonmagnetic'],2,'Since μᵣ<1, susceptibility χ≈μᵣ−1=−0.0001; the response is diamagnetic.'),
106:('A paramagnetic material has susceptibility 0.0075 at −73 °C. Assuming Curie’s law, what is χ at −173 °C?',
 ['0.0045','0.0030','0.015','0.0075'],3,'Convert temperatures to kelvin: T₁≈200 K, T₂≈100 K. Curie’s law χ∝1/T gives χ₂=0.0075×200/100=0.015.'),
108:('How does a diamagnetic substance respond to a magnet in a nonuniform field?',
 ['weakly attracted','strongly attracted','weakly repelled','strongly repelled'],3,'Diamagnets have small negative susceptibility and are weakly repelled from stronger-field regions.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][94:108]==PRINT_KEYS_95_TO_108 and sec['candidate_key_cells']==124
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==403 and idx['chapterCounts']['Physics|Magnetism and Matter']==11
 assert set(CODES)==set(range(95,109))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[10].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==PRINT_KEYS_95_TO_108[n-95] and check
  ident=f'physics-magnetism-and-matter-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig('q98-watch-glass')] if n==98 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex1','sourcePdf':PDF,'sourcePage':11,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.11 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':11,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE I PDF P.11 Q95–108; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[11],
  'printed_key_pdf_page':13,'questions':review,'held_source_questions':{str(n):{'pdf_page':11,'publisher_code':CODES[n],
   'printed_key':PRINT_KEYS_95_TO_108[n-95],'chapter':'Magnetism and Matter','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise I p.11: eleven Magnetism and Matter cards, Q95/Q102/Q107 held, one source figure; production unverified')
if __name__=='__main__':main()
