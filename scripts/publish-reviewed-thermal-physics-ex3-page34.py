#!/usr/bin/env python3
"""Review rendered Thermal Exercise III p.34 Q1–10; hold Q5/Q7/Q9/Q10."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex3-page34-source-review.json';MANIFEST='pdf-thermal-physics-ex3-page34-chapter-manifest.json'
CHAPTERS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex3z01.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex3z01.json'}
CODES=dict(zip(range(1,11),'HT0395 HT0396 HT0397 HT0398 HT0400 HT0401 HT0402 HT0403 HT0404 HT0405'.split()))
HELD={
 5:'The spheres are said to have the same material and mass but Q has three times P’s radius. With identical heat capacity per unit mass and same surface temperature, P has one ninth Q’s surface area, so Newton/radiative cooling rates dT/dt have magnitude ratio 1/9, not the keyed 3. The conditions may also contradict uniformly constructed equal-density solid spheres. No printed alternative matches that model. Preserve key 3 and HT0400 without publishing.',
 7:'The source repeats Exercise II Q33: black-body peak wavelength changed to 3/4 of its original value; power ratio 256/81. Only the option order is changed. Preserve printed key 4 and HT0402 without publishing a duplicate.',
 9:'Both balls have the same outer diameter and initial temperature, but are described only as “metal balls”; surface emissivity/finish and convection coefficients are unspecified. Equal radiative/convective heat-loss rates do not follow from size and temperature alone, even though the key selects (3) Same for both. Preserve key 3 and HT0404 without publishing.',
 10:'The printed key 320 W uses the net-radiation ratio (1500⁴−500⁴)/(1000⁴−500⁴). But the stem asks for the black body’s “radiating power”, whose total emission scales as T⁴ and gives 60×(1500/1000)⁴≈304 W, printed choice (1). Surroundings are specified but the stem never says “net power lost”. Both 304 W and 320 W are defensible interpretations; preserve key 2 and HT0405 without publishing.'}
CARDS={
 1:(r'Two rods, aluminium of length $l_1$ and coefficient $\\alpha_a$ and steel of length $l_2$ and coefficient $\\alpha_s$, are joined end to end. Their expansions are equal on a temperature change. What is $l_1/(l_1+l_2)$?',
 [r'$\\alpha_s/(\\alpha_a+\\alpha_s)$',r'$\\alpha_s/(\\alpha_a-\\alpha_s)$',r'$(\\alpha_a+\\alpha_s)/\\alpha_s$','None of these'],1,'Thermal Properties of Matter','Equal elongations require αa l₁=αs l₂, so l₁/(l₁+l₂)=αs/(αa+αs).'),
 2:(r'An ideal gas expands such that $PT^2=\\mathrm{constant}$. Its coefficient of volume expansion is:',
 [r'$1/T$',r'$2/T$',r'$3/T$',r'$4/T$'],3,'Thermodynamics','From PV=nRT and P∝T⁻², V∝T³. At fixed process condition, β=(1/V)dV/dT=3/T.'),
 3:('Steam at 100°C is slowly added to 1400 g of water at 16°C until the water reaches 80°C. The mass of steam required is: (latent heat of vaporisation = 540 cal/g)',
 ['160 g','125 g','250 g','320 g'],1,'Thermal Properties of Matter','Water gains 1400(80−16)=89600 cal; each gram steam gives 540+20=560 cal condensing and cooling to 80°C, so m=160 g.'),
 4:('50 g of ice at 0°C is mixed with 50 g of water at 100°C. The final temperature of the mixture is:',
 ['0°C','Between 0°C and 20°C','20°C','Above 20°C'],2,'Thermal Properties of Matter','Using standard latent heat of ice 80 cal/g: hot water can yield 5000 cal down to 0°C; melting 50 g ice needs 4000 cal, leaving 1000 cal to warm 100 g water by 10°C.'),
 6:('A sphere, cube and thin circular plate of the same substance and mass are heated to 200°C and placed in a room. Then:',
 ['Temperature of sphere drops to room temperature last','Temperature of cube drops to room temperature last','Temperature of thin circular plate drops to room temperature last','All three drop to room temperature at the same time'],1,'Thermal Properties of Matter','With equal volume/mass, heat capacity and surface properties, the sphere has least surface area and smallest heat-loss rate per degree of cooling, hence approaches room temperature slowest.'),
 8:('A slab has two layers of copper and brass of equal thickness, with thermal conductivities in the ratio 1:4. The free brass face is at 100°C, the copper face at 0°C. What is the interface temperature?',
 ['80°C','20°C','60°C','40°C'],1,'Thermal Properties of Matter','The series steady heat fluxes match: 4k(100−Ti)=k(Ti−0), so Ti=80°C.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==23
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==288 and idx['chapterCounts']['Physics|Thermodynamics']==78
 assert set(CODES)==set(range(1,11))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,chapter,check) in sorted(CARDS.items()):
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-thermal-physics-pdf-ex3-q{n:03}';assert ident not in ids
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-thermal-physics','section':'ex3','sourcePdf':PDF,'sourcePage':34,
   'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],'note':f'Exercise 3 · Q{n} · PDF p.34 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':34,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':[],
   'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED THERMAL EXERCISE III PDF P.34 EXCEPT FOUR HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[34],
  'printed_key_pdf_page':36,'questions':review,'held_source_questions':{str(n):{'pdf_page':34,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Thermal Properties of Matter','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise III partial)',
   'exercise':'ex3','exerciseLabel':'Exercise 3 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Thermal Exercise III p.34: six cards, four holds; production unverified')
if __name__=='__main__':main()
