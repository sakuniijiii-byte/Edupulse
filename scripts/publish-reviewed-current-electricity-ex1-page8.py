#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise I p.8 Q55–60; six source bridge and switch diagrams preserved."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page8-source-review.json';MANIFEST='pdf-current-electricity-ex1-page8-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z07.json'}
CODES=dict(zip(range(55,61),'CE0057 CE0058 CE0059 CE0060 CE0061 CE0062'.split()))
FIGURES={'q55-switches':((81,151,250,261),'06f78f8cdded490705301f8a688b849f0f62c2db62202cbf6e62b91b331fbbf3'),
'q56-bridge-switch':((95,366,260,464),'a96cf5659a24a0998fff165edafa40dd22d93f1581890f71167751e322e9b444'),
'q57-six-ten-ohm':((84,631,274,724),'3ab9bb4881b993ffb02af8009551e429a8dd37fbcc74037df55c038dcd71a8db'),
'q58-five-r-network':((442,157,550,278),'ca97a47f56cac03064d628ab96496dbb369e26529a3b3cb8666a5079f19d9fa7'),
'q59-bridge-balance':((332,367,532,445),'b9648af764d2f82e177422d676b1bb47889f0b14c1682b560f64d41f66bad3c6'),
'q60-seven-resistors':((345,659,521,730),'2dced5fa662b5b15c276e3dc67e6f72f84a9f8e93856a1ea40c0473102f6b570')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex1-{name}.png'
HELD={}
CARDS={
55:('In the pictured circuit a series R feeds branches 6R with switch S₁ and 12R with switch S₂. Ammeter readings are I₁ with only S₁ closed, I₂ with only S₂ closed and I₃ with both closed. Order the readings.',
 ['I₁>I₂>I₃','I₂>I₃>I₁','I₃>I₂>I₁','I₃>I₁>I₂'],4,'Total resistance is R+6R with only S₁, R+12R with only S₂, and R+(6R∥12R)=R+4R with both. At fixed E, currents are inversely ordered: I₃>I₁>I₂.'),
56:('In the pictured two-branch network the top arm is R then 2R and bottom arm 2R then R. What happens to the ideal ammeter reading when the key joining the two midpoints is closed?',
 ['increases','decreases','remains the same','information insufficient'],1,'With the key open each arm is 3R, giving 3R/2 equivalent. Closing it makes the left segment R∥2R=2R/3 and the right segment 2R∥R=2R/3 in series: 4R/3, lower than 3R/2. Battery current therefore increases.'),
57:('Six 10 Ω resistors form the pictured X–Y network: top left-to-right, two across the middle with a center node, and three vertical resistors to the bottom bus. What is the equivalent resistance?',
 ['20 Ω','5 Ω','25/3 Ω','10 Ω'],2,'The center and right nodes are symmetric and each settles at half the X voltage. Current from X through its direct 10 Ω vertical is V/10; along the middle-left and top resistors it is V/20 each. Total V/5 gives equivalent 5 Ω.'),
58:('In the pictured five-equal-R network, a battery of voltage V is connected between A at F and B at E. What is the current flowing along the indicated path A→F→C→E→B?',
 ['V/R','V/(2R)','2V/R','3V/R'],2,'By symmetry of C and D, their potentials are equal; the C–D resistor carries zero current. The F–C–E and F–D–E arms each have 2R across V, so the current in path AFCEB is V/(2R).'),
59:('For the pictured Wheatstone bridge, successive arms A=10 Ω, B=5 Ω, C=4 Ω and D=4 Ω surround the galvanometer. Which adjustments can balance it? (a) add 10 Ω parallel to A; (b) add 10 Ω series with A; (c) add 5 Ω series with B; (d) add 5 Ω parallel to B.',
 ['a, b','b, c','a, c','all'],3,'Balance requires A/D=B/C. Initially 10/4≠5/4. Option (a) makes A=10∥10=5 Ω, matching B=5 Ω; option (c) makes B=10 Ω, matching A=10 Ω. (b) and (d) do not balance.'),
60:('What is the equivalent resistance between A and B of the pictured seven-resistor network: two parallel 10 Ω from A to a junction, a 5 Ω shunt at A, 8 Ω shunt at the junction, 3 Ω in series to B, and two 6 Ω shunts at B?',
 ['3 Ω','4 Ω','4.5 Ω','5 Ω'],2,'The parallel 10 Ω pair is 5 Ω and parallel 6 Ω pair is 3 Ω. Thus the two paths A→junction→B and A→bottom→B have respective series 5+3=8 Ω; the central 8 Ω rung joins equipotential nodes and carries zero current. The two 8 Ω paths in parallel give 4 Ω.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==104
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==387 and idx['chapterCounts']['Physics|Current Electricity']==130
 assert set(CODES)==set(range(55,61))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[7].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[fig({55:'q55-switches',56:'q56-bridge-switch',57:'q57-six-ten-ohm',58:'q58-five-r-network',59:'q59-bridge-balance',60:'q60-seven-resistors'}[n])]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex1','sourcePdf':PDF,'sourcePage':8,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.8 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':8,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE I PDF P.8 Q55–60; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[8],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':8,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise I p.8: six cards, six source circuits; production unverified')
if __name__=='__main__':main()
