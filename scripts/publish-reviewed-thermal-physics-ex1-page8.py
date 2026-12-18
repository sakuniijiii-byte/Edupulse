#!/usr/bin/env python3
"""One-shot Thermal Physics Exercise I PDF p.8 Q58–68; hold Q68 absolute claim."""
from pathlib import Path
import hashlib,json,re,importlib.util
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z06.json'
REVIEW='pdf-thermal-physics-ex1-page8-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page8-chapter-manifest.json'
CODES={58:'HT0065',59:'HT0066',60:'HT0067',61:'HT0101',62:'HT0088',63:'HT0110',64:'HT0116',65:'HT0121',66:'HT0109',67:'HT0081',68:'HT0083'}
HELD={68:'The printed key says only the black utensil shines and its white carving does not. At sufficiently high temperature both surfaces emit thermal radiation and can glow visibly, albeit with different intensities and emissivities; the question says high temperature without specifying a visibility threshold. Hold the absolute "only" claim rather than inventing an exclusive answer.'}
CARDS={
58:('In which of the following phenomenon heat convection does not take place',['land and sea breeze','boiling of water','heating of glass surface due to filament of the bulb','air around the furnace'],3,'A lamp filament heats the glass predominantly by radiation; land/sea breezes, boiling water and furnace air involve bulk-fluid convection.'),
59:('In natural convection, a heated portion of a liquid moves because :',['Its molecular motion becomes aligned','Of molecular collisions within it','Its density is less than that of the surrounding fluid','Of currents of the surrounding fluid'],3,'The warmed portion becomes less dense and is buoyed upward by denser surrounding fluid.'),
60:('It is hotter at the same distance over the top of a fire than it is at the side of it, mainly because',['Air conducts heat upwards','Heat is radiated upwards','Convection takes more heat upwards','Convection, conduction and radiation all contribute significantly transferring heat upward'],3,'Hot air rises by natural convection, increasing heat transfer above the fire relative to its side.'),
61:('We consider the radiation emitted by the human body. Which of the following statements is true ?',['The radiation is emitted during the summers and absorbed during the winters','The radiation emitted lies in the ultraviolet region and hence is not visible','The radiation emitted is in the infra-red region','The radiation is emitted only during the day'],3,'A body near 300 K emits thermal radiation with peak wavelength in the infrared, day and night.'),
62:('The ideal black body is :',['Hot coal at high temperature','Surface of glass printed with coaltar','Metal surface','A hollow container painted with black colour'],4,'Among the printed models, a blackened hollow enclosure most closely approximates a cavity blackbody; a high-temperature coal, coated glass and exposed metal surface do not.'),
63:('Which of the following statement is correct for ideal black body :',['This absorbs visible radiation only.','This absorbs infrared radiation only','This absorbs half of radiation only and reflects the half','This totally absorbs heat radiation of all the wavelengths'],4,'An ideal blackbody has unit absorptivity for every incident wavelength.'),
64:('The spectrum from a black body radiation is a :',['line spectrum','band spectrum','continuous spectrum','line & band both'],3,'Thermal blackbody radiation has a continuous wavelength spectrum.'),
65:('The absorptive power of a perfectly black body is',['zero','infinity','1.5','1.0'],4,'Perfect absorption means the absorbed/incident energy fraction equals one.'),
66:('A body is in thermal equilibrium with the surrounding:',['It will stop emitting heat radiation','Amount of radiation emitted and absorbed by it will be equal','It will emit heat radiation at faster rate','It will emit heat radiation slowly'],2,'Radiative exchange is balanced at equilibrium; emission does not stop.'),
67:('There is a black spot on a body. If the body is heated and carried in a dark room then it glows more. This can be explained on the basis of –',["Newton's law of cooling","Wein's law","Kirchhoff's law","Stefan's law"],3,'Kirchhoff’s law relates high absorptivity of the black spot to high emissivity at thermal equilibrium, making it brighter at the same temperature.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 source=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==source['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/new-physics-200-print-keys.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
 sec=next(x for x in source['sections'] if x['exercise']=='ex1');assert g.PRINTED_KEYS[PDF][57:68]==sec['text_layer_key_candidate'][57:68]
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==246 and idx['chapterCounts']['Physics|Thermal Properties of Matter']==52
 assert all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST)) and BANK not in idx['files']
 assert set(CARDS)|set(HELD)==set(CODES)==set(range(58,69)) and not(set(CARDS)&set(HELD))
 from pymupdf import open as open_pdf
 doc=open_pdf(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in pg.get_text() for pg in doc)==1,(n,code)
 existing=set();ids=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
   if 'id' in q:ids.add(q['id'])
 assert all(norm(x[0]) not in existing for x in CARDS.values())
 cards=[];reviews=[]
 for n,(stem,options,answer,check) in sorted(CARDS.items()):
  assert answer==g.PRINTED_KEYS[PDF][n-1] and len(options)==len(set(options))==4 and check
  ident=f'physics-thermal-physics-pdf-ex1-q{n:03}';assert ident not in ids
  cards.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':'Thermal Properties of Matter','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,
   'sourcePage':8,'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.8 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':8,'publisher_code':CODES[n],'printed_key':answer,
   'chapter':'Thermal Properties of Matter','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in options],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]],
   'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Thermal Properties of Matter','subject':'Physics','sourcePdf':PDF,'questions':cards}
 audit={'status':'LOCALLY PUBLISHED THERMAL PHYSICS I PDF P.8 EXCEPT DISPUTED Q68; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[8],'printed_key_pdf_page':25,
  'questions':reviews,'held_source_questions':{str(n):{'pdf_page':8,'publisher_code':CODES[n],
  'printed_key':g.PRINTED_KEYS[PDF][n-1],'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(cards,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Thermal Properties of Matter','bank_file':BANK,'bank_files':[BANK],
  'new_questions':len(cards),'new_ordered_choices':len(cards)*4,'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Thermal Properties of Matter']+=len(cards)
 for f,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print(f'LOCALLY PUBLISHED Thermal Physics I p.8: {len(cards)} cards, Q68 held; production unverified')
if __name__=='__main__':main()
