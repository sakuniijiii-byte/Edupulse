#!/usr/bin/env python3
"""One-shot rendered-print review of Thermal Physics Exercise I PDF p.16, Q152–163."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-kinetic-theory-of-gases-allen-pdf-thermal-ex1z05.json'
REVIEW='pdf-thermal-physics-ex1-page16-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page16-chapter-manifest.json'
CODES={152:'HT0179',153:'HT0180',154:'HT0185',155:'HT0195',156:'HT0202',157:'HT0203',158:'HT0211',159:'HT0210',160:'HT0181',161:'HT0183',162:'HT0184',163:'HT0186'}
HELD={
154:'The printed option (2) gives PA=√(mA/mB) PB for a characteristic thermal momentum such as rms momentum, but the stem asks for the momentum of molecules in two containers without specifying average magnitude, rms momentum or individual momentum. Individual molecules at the same temperature have a distribution of momenta and cannot be assigned this unique ratio. Preserve printed key 2 and HT0185 without publishing.',
155:'The printed key (4) says the kinetic energy of molecules becomes exactly zero at absolute zero. Classical mean translational kinetic energy extrapolates to zero, but the unqualified claim about all molecular kinetic energy is not generally true because of quantum zero-point motion. The stem does not restrict itself to classical translational energy. Preserve printed key 4 and HT0195 without publishing.',
158:'The printed key (3) assigns five degrees of freedom to any diatomic molecule, requiring vibrational modes to be inactive and two rotations to be available (the usual ordinary-temperature rigid-rotor approximation). The stem supplies no temperature or rigid-molecule approximation; vibrational modes can contribute at higher temperatures. Preserve printed key 3 and HT0211 without publishing.',
160:'The printed ratio 3/2 requires three active translational and two active rotational degrees of freedom in the classical rigid-diatomic equipartition regime. The stem gives temperature T without specifying the regime; at sufficiently low T rotations can freeze out. Preserve printed key 4 and HT0181 without publishing.'}
CARDS={
152:('The root mean square and most probable speed of the molecules in a gas are :',['same','different','cannot say','depends on nature of the gas'],2,'For Maxwell-Boltzmann gas speeds, v_mp=√(2kT/m) whereas v_rms=√(3kT/m).'),
153:(r"According to Maxwell's law of distribution of velocites of molecules, the most probable velocity is :-",['greater than the mean speed','equal to the mean speed','equal to the root mean square speed','less than the root mean square speed'],4,'The Maxwellian most probable speed is lower than rms speed.'),
156:('Which of the following statement is true according to kinetic theory of gases ?',['The collision between two molecules is inelastic and the time between two collisions is less than the time taken during the collision.','There is a force of attraction between the molecules','All the molecules of a gas move with same velocity','The average of the distances travelled between two successive collisions is mean free path.'],4,'Mean free path is the average distance traveled between successive collisions; source wording retained.'),
157:('Gas exerts pressure on the walls of container because the molecules-',['Are loosing their Kinetic energy','Are getting stuck to the walls','Are transferring their momentum to walls','Are accelerated towards walls.'],3,'Elastic collisions transfer momentum to container walls; option 1 source spelling retained.'),
159:(r'The average kinetic energy of the molecules of a monoatomic gas at temperature $T$ is :- ($K$ = Boltzmann constant)',[r'$\frac12 kT$',r'$kT$',r'$\frac32 kT$',r'$\frac52 kT$'],3,'Three translational degrees contribute 3kT/2 for a classical monatomic gas.'),
161:(r'A gas mixture consists of 2 moles of oxygen and 4 moles of argon at temperature $T$. Neglecting all vibrational modes, the total internal energy of the system is',['4 RT','15 RT','9 RT','11 RT'],4,'Diatomic O₂: 2×5RT/2=5RT; monatomic Ar: 4×3RT/2=6RT; total 11RT.'),
162:(r'The average kinetic energy of a gas molecule at 27°C is $6.21\times10^{-21}$ J. Its average kinetic energy at 227°C will be',[r'$52.2\times10^{-21}$ J',r'$5.22\times10^{-21}$ J',r'$10.35\times10^{-21}$ J',r'$11.35\times10^{-21}$ J'],3,'Mean translational kinetic energy ∝ absolute T; 6.21×(500/300)=10.35 in units 10⁻²¹ J.'),
163:(r'A cylinder of 200 litre capacity is containing $H_2$. The total translational kinetic energy of molecules is $1.52\times10^5$ J. The pressure of $H_2$ in the cylinder will be in $\mathrm{N\,m^{-2}}$ :-',[r'$2\times10^5$',r'$3\times10^5$',r'$4\times10^5$',r'$5\times10^5$'],4,'For translational energy E=(3/2)PV and V=0.2 m³, P=2×1.52×10⁵/(3×0.2)=5.07×10⁵ Pa.')
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(x for x in src['sections'] if x['exercise']=='ex1');assert len(g.PRINTED_KEYS[PDF])==245 and g.PRINTED_KEYS[PDF]==sec['text_layer_key_candidate']
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==255 and idx['chapterCounts']['Physics|Kinetic Theory of Gases']==42
 assert all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST)) and BANK not in idx['files']
 assert set(CODES)==set(range(152,164))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in doc)==1,(n,code)
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 cards=[];reviews=[]
 for n,(stem,options,answer,check) in sorted(CARDS.items()):
  assert len(options)==len(set(options))==4 and answer==g.PRINTED_KEYS[PDF][n-1] and check
  ident=f'physics-thermal-physics-pdf-ex1-q{n:03}';assert ident not in ids
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Kinetic Theory of Gases','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':16,'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.16 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':16,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':'Kinetic Theory of Gases','stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':[],
   'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Kinetic Theory of Gases',
  'subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED KINETIC THEORY PDF P.16 EXCEPT FOUR HELD QUESTIONS; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[16],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{str(n):{'pdf_page':16,'publisher_code':CODES[n],
   'printed_key':g.PRINTED_KEYS[PDF][n-1],'chapter':'Kinetic Theory of Gases','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Kinetic Theory of Gases',
  'bank_file':BANK,'bank_files':[BANK],'new_questions':len(cards),'new_ordered_choices':len(cards)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Kinetic Theory of Gases']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print(f'LOCALLY PUBLISHED Kinetic Theory I p.16: {len(cards)} cards; four held; production unverified')
if __name__=='__main__':main()
