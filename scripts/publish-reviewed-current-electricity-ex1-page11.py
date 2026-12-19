#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise I p.11 Q79–85; three complete printed four-circuit panels preserved."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page11-source-review.json';MANIFEST='pdf-current-electricity-ex1-page11-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z10.json'}
CODES=dict(zip(range(79,86),'CE0080 CE0081 CE0082 CE0083 CE0084 CE0085 CE0087'.split()))
FIGURES={'q79-four-circuits':((69,142,289,293),'9876c3bf42096848d93a6755e292b686f808a289a5fc3210a8e0f4dbb286d15d'),
'q80-four-arrangements':((73,390,283,510),'e191f8ef297abfb8e7b249b117e20acd6e117471456e36cd98865d6080fc0f54'),
'q84-four-supply-circuits':((328,471,542,617),'f73eabdf44698eda2c7d2882ae276a6b260b1478c0e01944848524593b850040')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex1-{name}.png'
HELD={81:'Printed bulb-fusing claim assumes rated resistance and a fusing threshold remain predictive after two real filaments heat differently at 400 V. Neither temperature-dependent resistances nor failure thresholds are provided; the exact unique outcome cannot be source-locked without the unstated idealized model.',
83:'Printed brightness proportional to the square of marked voltage assumes both operating resistances equal their rated V²/P values at the shared series current. Real bulbs change filament temperature/resistance at off-rating operation; the proportionality is not uniquely established by the source statement.'}
CARDS={
79:('With ideal sources of equal emf E and identical resistors R, which of the four pictured circuits dissipates the greatest total resistor power?',
 ['circuit (1): two R in parallel','circuit (2): two R in series','circuit (3): (R∥R)+R','circuit (4): (R+R)∥R'],1,'Equivalent loads are R/2, 2R, 3R/2 and 2R/3 respectively. At the same ideal emf, total power E²/Req is largest for circuit (1), with the least Req=R/2.'),
80:('For the pictured four arrangements I–IV of three equal resistors R, each carrying the same supplied total current i, which printed ordering has increasing total power dissipation?',
 ['III < II < IV < I','II < III < IV < I','I < IV < III < II','I < III < II < IV'],1,'At fixed total i, power is i²Req. Arrangement III is three parallel R/3; II is (2R)∥R=2R/3; IV is (R∥R)+R=3R/2; I is three in series 3R. Thus III<II<IV<I.'),
82:('You have 48 identical cells, each emf 2 V and internal resistance 4 Ω. Using all cells to supply an external 12 Ω resistance, what is the greatest possible load current?',
 ['1 A','1.2 A','0.96 A','1.08 A'],1,'For n series cells per branch and 48/n parallel branches, equivalent emf=2n and internal resistance=4n²/48=n²/12 Ω. Current I=2n/(12+n²/12)=24n/(144+n²), maximized at n=12 (a divisor of 48), giving I=1 A.'),
84:('Four pictured circuits use the same ideal battery voltage V and identical resistors R. In which circuit does the battery deliver the most power?',
 ['circuit (1)','circuit (2)','circuit (3)','circuit (4)'],2,'In circuit (2) the load is R∥(R+R)=2R/3, lower than in (1) [R+(R∥2R)=5R/3], (3) [2R] or (4) [R+(R∥R)=3R/2]. Battery power V²/Req is greatest in (2).'),
85:('Two identical cells, each emf E and internal resistance r, are connected in parallel across a variable resistor R. For what R is load power maximum?',
 ['R=r','R=2r','R=3r/2','R=r/2'],4,'The parallel cell pair has Thevenin emf E and internal resistance r/2. Maximum power transfer occurs when R=r/2.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==104
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==390 and idx['chapterCounts']['Physics|Current Electricity']==153
 assert set(CODES)==set(range(79,86))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
  chapter='Current Electricity'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-current-electricity-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({79:'q79-four-circuits',80:'q80-four-arrangements',84:'q84-four-supply-circuits'}[n])] if n in (79,80,84) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex1','sourcePdf':PDF,'sourcePage':11,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.11 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':11,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE I PDF P.11 Q79–85 (Q81/Q83 held); PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[11],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':11,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise I p.11: five cards, Q81/Q83 held, three complete four-choice panels; production unverified')
if __name__=='__main__':main()
