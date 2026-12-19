#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise II p.12 Q9–15; rendered NEET Gauss law and dipole questions."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex2-page12-source-review.json';MANIFEST='pdf-electrostatics-ex2-page12-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex2z02.json',
 'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex2z02.json'}
CODES=dict(zip(range(9,16),'ES0225 ES0226 ES0227 ES0228 ES0230 ES0231 ES0232'.split()))
FIGURES={}
def fig(name):return f'pdf-figures/physics-electrostatics-ex2-{name}.png'
HELD={}
CARDS={
9:('How does the electric field of a uniformly charged hollow metal sphere of radius R vary with distance r from its centre?',
 ['increases with r both for r<R and r>R','zero for r<R, decreases as r increases for r>R','zero for r<R, increases as r increases for r>R','decreases with r both for r<R and r>R'],2,'The field inside the conductor is zero. Outside it falls as kQ/r².'),
10:('Two parallel infinite line charges of linear charge density +λ and −λ are separated by 2R in free space. What is the electric field magnitude at the midpoint?',
 ['zero','2λ/(πε₀R) N/C','λ/(πε₀R) N/C','λ/(2πε₀R) N/C'],3,'At distance R each line produces λ/(2πε₀R). Their fields point in the same direction between unlike lines and add to λ/(πε₀R).'),
11:('Two charges +Q and −Q at fixed separation exert a force of magnitude F. If 25% of +Q is transferred to −Q, what is the new force magnitude?',
 ['F','9F/16','16F/9','4F/3'],2,'The charges become +3Q/4 and −3Q/4, so the magnitude of their product and the force are 9/16 of their former values.'),
12:('A sphere encloses both charges of an electric dipole, +3×10⁻⁶ C and −3×10⁻⁶ C. What is its total electric flux?',
 ['−3×10⁻⁶ N m²/C','zero','3×10⁻⁶ N m²/C','6×10⁻⁶ N m²/C'],2,'The total enclosed charge is zero. Gauss’s law gives zero net flux regardless of dipole orientation.'),
13:('A short dipole has moment 16×10⁻⁹ C m. What is its potential at distance 0.6 m at 60° to its axis? Take 1/(4πε₀)=9×10⁹ SI units.',
 ['zero','50 V','200 V','400 V'],3,'V=kp cosθ/r²=(9×10⁹)(16×10⁻⁹)(½)/(0.6²)=200 V.'),
14:('The electrostatic potential throughout a volume of 0.2 m³ is a constant 5 V. What is the electric field magnitude in that region?',
 ['5 N/C','zero','0.5 N/C','1 N/C'],2,'E⃗=−∇V=0 throughout any region of constant potential, regardless of the region’s volume.'),
15:('A spherical conductor of radius 10 cm has charge 3.2×10⁻⁷ C uniformly distributed. What is the electric field magnitude at 15 cm from its centre? Take k=9×10⁹ SI units.',
 ['1.28×10⁷ N/C','1.28×10⁴ N/C','1.28×10⁵ N/C','1.28×10⁶ N/C'],3,'Outside the conductor E=kQ/r²=9×10⁹×3.2×10⁻⁷/(0.15²)=1.28×10⁵ N/C.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==36
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==348 and idx['chapterCounts']['Physics|Electric Charges and Fields']==15 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==15
 assert set(CODES)==set(range(9,16))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[11].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Electrostatic Potential and Capacitance' if n in (11,13,14) else 'Electric Charges and Fields'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex2','sourcePdf':PDF,'sourcePage':12,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.12 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':12,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE II PDF P.12 Q9–15; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[12],
  'printed_key_pdf_page':15,'questions':review,'held_source_questions':{str(n):{'pdf_page':12,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Electrostatic Potential and Capacitance','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-electrostatics','sourceLabel':'ALLEN PDF · Electrostatics (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Electrostatics Exercise II p.12: seven cards, no source figures; production unverified')
if __name__=='__main__':main()
