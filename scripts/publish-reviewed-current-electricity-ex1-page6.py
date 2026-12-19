#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise I p.6 Q39–47; nine source circuit diagrams preserved."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page6-source-review.json';MANIFEST='pdf-current-electricity-ex1-page6-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z05.json'}
CODES=dict(zip(range(39,48),'CE0041 CE0042 CE0043 CE0044 CE0045 CE0046 CE0047 CE0048 CE0049'.split()))
FIGURES={'q39-unequal-ladder':((86,117,258,187),'25c4dddd6e46ed5fb759888f39b6038d929d4de860bdb6c65dc862e25c7c928f'),
'q40-short-circuit-chain':((72,277,286,318),'93ab72bbb0a81ced7841e429655966c0b2cf996ffac4bb082dbc3f4314b44189'),
'q41-resistor-network':((108,433,232,554),'1657ce4200ce865c747da9517b81eef889b4d87737aef08d33d650fddb7d9d09'),
'q42-parallel-choice':((118,667,217,716),'5d2b07bf072378731af9cab80b350122d9854828098edd020b738ee01463a1fe'),
'q43-directed-diamond':((378,91,473,164),'bc7831f96c6026c598bfb08b913fa829850d6cea544d0c53011eb9d574fe8893'),
'q44-diamond-xy':((367,244,515,335),'de7211a4d8fe3efcbdff82efdd79d6a8e1fdb17a728c37abbab6992230192d03'),
'q45-branch-ammeter':((345,412,520,461),'7f5aca76fc53f97fd0cf617a318c0fc31a3f2cf76d08af6029bc673f6a994769'),
'q46-parallel-resistors':((361,513,528,585),'4c95043ab1e1a342dd9ab51ef1ddd38de6096f57ddc56a67d1c05106b523ed74'),
'q47-battery-resistors':((365,653,528,724),'e2f41d3ed4335e8bb201d049d15fa57a99796d5d3cf14e0201849dd860b5de29')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex1-{name}.png'
HELD={}
CARDS={
39:('What is the equivalent resistance between A and B of the pictured two-row ladder: top resistors 5, 10, 15 Ω, bottom 10, 20, 30 Ω, with a 10 Ω vertical resistor at each intermediate junction?',
 ['20 Ω','30 Ω','90 Ω','110 Ω'],1,'The upper row totals 30 Ω and lower 60 Ω, with corresponding segment ratios 1:2. Their intermediate nodes have identical potentials, so each vertical 10 Ω carries zero current. Parallel row equivalents give 30∥60=20 Ω.'),
40:('In the pictured six-R chain between A and B, what is the equivalent resistance after accounting for the drawn ideal short wires?',
 ['R','2R/5','R/3','2R'],1,'The lower shorts merge the A-side node with the nodes after the third and fifth resistors, and the upper short merges the node after the first with the one after the fifth. The first five R resistors therefore form no path from A to B; the last R alone connects to B.'),
41:('For the pictured resistor network, what is the total resistance between a and b? Use the numerical resistance labels in ohms.',
 ['12 Ω','24 Ω','15 Ω','6 Ω'],4,'The top a-to-upper-right routes are 20 Ω and 2+3=5 Ω, equivalent 4 Ω; then add 16 Ω to b for 20 Ω. The bottom-left to b routes are 20 Ω and 50+30=80 Ω, equivalent 16 Ω; then add 4 Ω to a for another 20 Ω. Both paths parallel the central 15 Ω: 20∥20∥15=6 Ω.'),
42:('Two resistors R₁ and R₂ in the pictured parallel circuit have equivalent resistance 6 Ω. Which listed value could be R₁?',
 ['1 Ω','5 Ω','8 Ω','4 Ω'],3,'The equivalent of two finite positive parallel resistances must be smaller than each one. Only 8 Ω exceeds 6 Ω; it permits R₂=24 Ω.'),
43:('In the pictured directed-current diamond, 10 A enters from the left, 1 A enters from the top, 2 A enters from the bottom, and an internal 6 A branch is marked. What is the outward current i to the right?',
 ['13 A','12 A','9 A','none of the above'],1,'By charge conservation for the entire diamond, total entering current 10+1+2=13 A exits as i; internal 6 A does not alter the external balance.'),
44:('In the pictured symmetric diamond, 2 A enters from the left and exits to the right. Top branch resistors are 2 Ω and 3 Ω; bottom branch resistors are 3 Ω and 2 Ω. What is VX−VY in volts?',
 ['1','−1','2','−2'],1,'Both paths have 5 Ω, so the 2 A splits 1 A in each. Relative to the left node, upper X drops 2 V while lower Y drops 3 V: VX−VY=+1 V.'),
45:('In the pictured 9 V source circuit, each vertical resistance is 9 Ω; four branches are on the left of the ideal ammeter and five on its right. What current does the ammeter read?',
 ['5 A','8 A','2 A','9 A'],1,'Each parallel branch has current 9/9=1 A. The ammeter in the lower bus sits between the two groups and carries the return current from the five branches on its right: 5 A.'),
46:('For the pictured 12 V circuit, current through the series resistor R is i=0.25 A. The remaining network is 60 Ω, 20 Ω and 10 Ω in parallel. Find R.',
 ['48 Ω','12 Ω','120 Ω','42 Ω'],4,'Total resistance is 12/0.25=48 Ω. The parallel 60∥20∥10 equivalent is 6 Ω, so R=48−6=42 Ω.'),
47:('In the pictured 6 V circuit, the ideal ammeter reads 2 A. A 3 Ω and 6 Ω parallel pair is in series with R. Find R.',
 ['1 Ω','2 Ω','3 Ω','4 Ω'],1,'The total resistance is 6/2=3 Ω; the 3 Ω∥6 Ω pair is 2 Ω. Thus R=3−2=1 Ω.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==104
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==385 and idx['chapterCounts']['Physics|Current Electricity']==114
 assert set(CODES)==set(range(39,48))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[5].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[fig({39:'q39-unequal-ladder',40:'q40-short-circuit-chain',41:'q41-resistor-network',42:'q42-parallel-choice',43:'q43-directed-diamond',44:'q44-diamond-xy',45:'q45-branch-ammeter',46:'q46-parallel-resistors',47:'q47-battery-resistors'}[n])]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex1','sourcePdf':PDF,'sourcePage':6,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.6 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':6,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE I PDF P.6 Q39–47; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[6],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':6,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise I p.6: nine cards, nine source circuits; production unverified')
if __name__=='__main__':main()
