#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise I p.10 Q76–78; hold finite-dipole scaling, keep shell curves."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex1-page10-source-review.json';MANIFEST='pdf-electrostatics-ex1-page10-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex1z09.json',
 'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex1z09.json'}
CODES=dict(zip(range(76,79),'ES0090 ES0093 ES0098'.split()))
FIGURES={'q78-shell-graphs':((320,218,550,384),'5025a9ae87c807a6e6a3b8e7143a7245e67ec8b71ffb22ab3223f76961980b6b')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex1-{name}.png'
HELD={76:'The force on an axial test charge is only exactly proportional to 1/r³ for an ideal point dipole or in the far-field approximation. The stem specifies neither a short dipole nor r much greater than charge separation. For a finite dipole, Eaxis=kq[(r−d/2)⁻²−(r+d/2)⁻²], whose value at 2r is not generally F/8. The printed key (4) presumes an unstated approximation.'}
CARDS={
77:('Two conductors of equal shape and size, one copper and the other less-conducting aluminium, are placed separately in the same uniform electric field. How does the induced charge in aluminium compare at electrostatic equilibrium?',
 ['less than in copper','more than in copper','equal to that in copper','cannot be compared'],3,'For ideal conductors at electrostatic equilibrium, shape and external field determine the induced surface-charge distribution. Conductivity affects relaxation time, not final static induced charge.'),
78:('Which of the four source graphs correctly shows electric-field magnitude E(r) (solid) and potential V(r) (dotted) for a uniformly positively charged conducting spherical shell of radius R?',
 ['graph (1)','graph (2)','graph (3)','graph (4)'],4,'Inside the conducting shell E=0 and V is constant; outside E=kQ/r² and V=kQ/r. E jumps at the surface, while V is continuous: graph (4).')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==78
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==367 and idx['chapterCounts']['Physics|Electric Charges and Fields']==79 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==52
 assert set(CODES)==set(range(76,79))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[9].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Electric Charges and Fields' if n==77 else 'Electrostatic Potential and Capacitance'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig('q78-shell-graphs')] if n==78 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex1','sourcePdf':PDF,'sourcePage':10,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.10 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':10,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE I PDF P.10 EXCEPT Q76 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[10],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':10,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Electric Charges and Fields','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-electrostatics','sourceLabel':'ALLEN PDF · Electrostatics (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Electrostatics Exercise I p.10: two cards, one source graph, Q76 held; production unverified')
if __name__=='__main__':main()
