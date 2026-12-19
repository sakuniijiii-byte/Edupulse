#!/usr/bin/env python3
"""One-shot rendered-print review of Thermal Physics I PDF p.20, Q200–207, with ordered graph options."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermodynamics-allen-pdf-thermal-ex1z03.json'
REVIEW='pdf-thermal-physics-ex1-page20-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page20-chapter-manifest.json'
CODES={200:'HT0231',201:'HT0260',202:'HT0262',203:'HT0268',204:'HT0270',205:'HT0242',206:'HT0246',207:'HT0248'}
FIGURES={
'q200-cycles':((72,131,174,444),'c18e95d79489db0546df7cb810a62b5200bef39b4501a4044f9eaef95d82f83b'),
'q201-pv':((119,570,225,657),'621b03af6baeee60ec07f3eb7a6366f6a4beb36ce040a345ce58d42956c930f7'),
'q203-opt1':((330,86,427,153),'a160f83836aa3e254837c5e3286c8babd17cc7d1d2bbc967c1dc6c21287dd78f'),
'q203-opt2':((330,154,427,220),'588276ec7c52c52baf14d6fe1c094eb6b7c3a479d41fe1a6e127b07d53a3bc03'),
'q203-opt3':((330,221,427,288),'926c9f0880afcd99306ed012b6bc29e728c1491ff800abb6b2b6020b05ef9ca3'),
'q203-opt4':((330,289,427,352),'4ad1e760e5c99b39b50bd841811fc73bca98e051d75d919628661a97ef9b7059')}
CARDS={
200:('In the diagrams (i) to (iv) of variation of volume with changing pressure is shown. A gas is taken along the path ABCDA. The change in internal energy of the gas will be:-',['Positive in all cases (i) to (iv)','Positive in cases (i), (ii) and (iii) but zero in case (iv)','Negative in cases (i), (ii) and (iii) but zero in case (iv)','Zero in all the four cases'],4,'Internal energy is a state function; every illustrated ABCDA path returns to A, so ΔU=0 for each cycle.'),
201:(r'An ideal gas is taken round the cycle ABCA. In the cycle the amount of work done involved is :–',[r'$12P_1V_1$',r'$6P_1V_1$',r'$3P_1V_1$',r'$P_1V_1$'],3,'Triangular PV area = (1/2)(4P₁−P₁)(3V₁−V₁)=3P₁V₁.'),
202:(r'In an isometric change :',[r'$\delta Q=dU$',r'$\delta W=dU$',r'$\delta Q+\delta W=dU$','None of these'],1,'Isometric here means isochoric; no PV work, so heat added equals change in internal energy.'),
203:('Graph of isometric process is :-',['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],3,'For an ideal gas at fixed volume P=nRT/V is proportional to absolute T; the line through the origin is graph (3).'),
204:('300 calories of heat is supplied to raise the temperature of 50 gm of air from 20°C to 30°C without any change in its volume. Change in internal energy per gram of air is',['zero','0.6 calories','1.2 calories','6.0 calories'],4,'At fixed volume W=0 and total ΔU=Q=300 cal, giving 300/50=6 cal per gram.'),
205:(r'A gas for which $\gamma=5/3$ is heated at constant pressure. The percentage of total heat given that will be used for external work is :',['40%','30%','60%','20%'],1,'W/Q=R/Cp=(Cp−Cv)/Cp=1−1/γ=1−3/5=40%.'),
206:('A vessel contains an ideal monoatomic gas which expands at constant pressure, when heat Q is given to it. Then the work done in expansion is :',[r'$Q$',r'$3Q/5$',r'$2Q/5$',r'$2Q/3$'],3,'At constant P, W/Q=R/Cp=R/(5R/2)=2/5 for monatomic ideal gas.'),
207:('When an ideal diatomic gas is heated at constant pressure, the fraction of the heat energy supplied which increases the internal energy of the gas is -',[r'$2/5$',r'$3/5$',r'$3/7$',r'$5/7$'],4,'For a conventional rigid diatomic gas Cv/Cp=(5R/2)/(7R/2)=5/7.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def ref(name):return 'pdf-figures/physics-thermodynamics-ex1-'+name+'.png'
def main():
 source=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==source['sha256']
 spec=importlib.util.spec_from_file_location('grid',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(s for s in source['sections'] if s['exercise']=='ex1');assert len(g.PRINTED_KEYS[PDF])==245 and g.PRINTED_KEYS[PDF]==sec['text_layer_key_candidate']
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==260 and idx['chapterCounts']['Physics|Thermodynamics']==15
 assert set(CODES)==set(CARDS)==set(range(200,208)) and not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in doc)==1,(n,code)
 for name,(box,figdigest) in FIGURES.items():
  raw=doc[19].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==figdigest and (R/'images'/ref(name)).read_bytes()==raw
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
  figs=[ref(f'q{n}-cycles' if n==200 else f'q{n}-pv')] if n in (200,201) else []
  opts=[[ref(f'q203-opt{i}')] for i in range(1,5)] if n==203 else [[],[],[],[]]
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Thermodynamics','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':20,'lockOrder':True,'img':figs,'optionImages':opts,
   'note':f'Exercise 1 · Q{n} · PDF p.20 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':20,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':'Thermodynamics','stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':figs,
   'ordered_option_figures':opts,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Thermodynamics',
  'subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED THERMODYNAMICS PDF P.20; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[20],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{},
  'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:d for name,(_,d) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Thermodynamics',
  'bank_file':BANK,'bank_files':[BANK],'new_questions':len(cards),'new_ordered_choices':len(cards)*4,
  'held_questions':[],'source_review_file':'data/'+REVIEW,
  'figure_files':{name:ref(name) for name in FIGURES},'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Thermodynamics']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Thermodynamics I p.20: eight cards, two stem diagrams, four ordered graph options; production unverified')
if __name__=='__main__':main()
