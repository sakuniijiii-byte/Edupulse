#!/usr/bin/env python3
"""Review rendered Magnetic Effects Exercise I p.13 final Q122–124 and full printed key."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page13-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page13-chapter-manifest.json'
CHAPTERS={'Magnetism and Matter':'physics-magnetism-and-matter-allen-pdf-magnetism-ex1z04.json'}
# Independently read from the rendered Exercise I PDF p.13 printed grid.
PRINT_KEYS_122_TO_124=[1,1,1]
CODES={122:'MG0132',123:'MG0133',124:'MG0134'}
FIGURES={}
def fig(name):return f'pdf-figures/physics-magnetism-and-matter-ex1-{name}.png'
HELD={}
CARDS={
122:('Why is soft iron suitable as the core of a transformer?',
 ['low coercivity and low retentivity','low coercivity and high retentivity','high coercivity and high retentivity','high coercivity and low retentivity'],1,'A transformer core should magnetize and demagnetize easily with little residual magnetization and low hysteresis loss. Soft iron has low coercivity and retentivity.'),
123:('Above its Curie temperature, what class does an ordinary ferromagnet become?',
 ['paramagnetic','diamagnetic','ferromagnetic','nonmagnetic'],1,'Heating beyond the Curie point destroys long-range ferromagnetic order while individual moments remain, giving paramagnetic behavior.'),
124:('How are relative magnetic permeability μᵣ and magnetic susceptibility χ related in a linear isotropic material?',
 ['μᵣ=1+χ','χ=μᵣ+1','χ=μ₀/μ','χ=μ₀μᵣ'],1,'Using B=μ₀(H+M) and M=χH gives B=μ₀(1+χ)H, hence μᵣ=1+χ.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][121:124]==PRINT_KEYS_122_TO_124 and sec['candidate_key_cells']==124
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==405 and idx['chapterCounts']['Physics|Magnetism and Matter']==35
 assert set(CODES)==set(range(122,125))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[12].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==PRINT_KEYS_122_TO_124[n-122] and check
  ident=f'physics-magnetism-and-matter-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex1','sourcePdf':PDF,'sourcePage':13,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.13 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':13,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE I PDF P.13 Q122–124; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[13],
  'printed_key_pdf_page':13,'questions':review,'held_source_questions':{str(n):{'pdf_page':13,'publisher_code':CODES[n],
   'printed_key':PRINT_KEYS_122_TO_124[n-122],'chapter':'Magnetism and Matter','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise I p.13: three final Magnetism and Matter cards, complete 124-cell key; production unverified')
if __name__=='__main__':main()
