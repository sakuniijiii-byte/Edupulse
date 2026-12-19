#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise II p.21 Q44–48 and independently checked printed key."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex2-page21-source-review.json';MANIFEST='pdf-current-electricity-ex2-page21-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex2z07.json'}
CODES=dict(zip(range(44,49),'CE0282 CE0283 CE0284 CE0285 CE0286'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-current-electricity-ex2-{name}.png'
HELD={}
CARDS={
44:('A platinum wire has resistance 2 Ω at 0 °C and 6.8 Ω at 80 °C. What is its temperature coefficient of resistance referenced to 0 °C?',
 ['3×10⁻³ °C⁻¹','3×10⁻² °C⁻¹','3×10⁻¹ °C⁻¹','3×10⁻⁴ °C⁻¹'],2,'R80=R0(1+α×80), so α=(6.8−2)/(2×80)=0.03 °C⁻¹=3×10⁻² °C⁻¹.'),
45:('Ten identical resistors of resistance R are first connected in series to an ideal battery of emf E and then in parallel to the same battery. By what factor does battery current increase?',
 ['100','1','1000','10'],1,'Series equivalent is 10R and parallel equivalent R/10. At the same emf, current ratio (E/(R/10))/(E/(10R))=100.'),
46:('Among germanium, silver, glass and silicon, which has the smallest resistivity under ordinary conditions?',
 ['germanium','silver','glass','silicon'],2,'Silver is a metal and an excellent electrical conductor; the other listed substances have much greater resistivity.'),
47:('Wire A has resistance 81 Ω. Wire B is of the same material and length but has three times A’s diameter. What is the resistance of B?',
 ['81 Ω','9 Ω','729 Ω','243 Ω'],2,'Cross-sectional area scales with diameter squared. B has nine times A’s area, so RB=81/9=9 Ω.'),
48:('A copper wire of radius 1 mm has free electron number density 10²² m⁻³. What is the electron drift speed when current is 10 A? Use electron charge magnitude 1.6×10⁻¹⁹ C.',
 ['(6.25×10⁴/π) m/s','(6.25×10³/π) m/s','(6.25/π) m/s','(6.25×10⁻⁵/π) m/s'],2,'I=neAvd. A=π(10⁻³ m)²=π×10⁻⁶ m², so vd=10/(10²²×1.6×10⁻¹⁹×π×10⁻⁶)=6.25×10³/π m/s. The printed density 10²² m⁻³ is used verbatim.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==48
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==380 and idx['chapterCounts']['Physics|Current Electricity']==72
 assert set(CODES)==set(range(44,49))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[20].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  ident=f'physics-current-electricity-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex2','sourcePdf':PDF,'sourcePage':21,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.21 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':21,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE II PDF P.21 Q44–48; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[21],
  'printed_key_pdf_page':21,'questions':review,'held_source_questions':{str(n):{'pdf_page':21,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Current Electricity','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-current-electricity','sourceLabel':'ALLEN PDF · Current Electricity (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Current Electricity Exercise II p.21: five cards, printed key cross-checked; production unverified')
if __name__=='__main__':main()
