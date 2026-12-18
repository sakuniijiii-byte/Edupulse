#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise I p.4 Q18–25; preserve four-hexagon and field diagrams."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex1-page4-source-review.json';MANIFEST='pdf-electrostatics-ex1-page4-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex1z03.json'}
CODES=dict(zip(range(18,26),'ES0020 ES0022 ES0024 ES0025 ES0026 ES0027 ES0028 ES0029'.split()))
FIGURES={'q20-hexagons':((75,561,288,735),'b4031780768396692d279b987479cd151305271ea5f7e022819b96a49a154fb1'),
 'q21-semicircle':((396,117,451,175),'1e893f4412e8f23069670778d69aca170c5ee1c1c3b38cfb0a7520a303df9eb2'),
 'q23-field-direction':((390,343,468,420),'56d246d822187ea98edd6a54ad4f85a92221cb2573eff139baa22e1823641e6e')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex1-{name}.png'
HELD={}
CARDS={
18:('Like point charges 9e and 3e are separated by r. How far from the 9e charge is the point of zero electric field?',
 ['r/(1+√3)','√3r/(√3+1)','r/(1−√3) from the 3e charge','√3r/(1+√3) from the 3e charge'],2,'Between charges, 9/x²=3/(r−x)² gives x=√3r/(1+√3) measured from 9e.'),
19:('Positive point charges 1 μC and 2 μC are 1 m apart. What is the electric field magnitude at their midpoint? Take k=9×10⁹ SI units.',
 ['10.8×10⁴ N/C','3.6×10⁴ N/C','1.8×10⁴ N/C','5.4×10⁴ N/C'],2,'At the midpoint the fields oppose; the net is k(2−1)×10⁻⁶/(0.5²)=3.6×10⁴ N/C.'),
20:('In which of the pictured four regular-hexagon charge arrangements is electric field at the centre zero?',
 ['IV','III','I','II'],2,'In case III each pair of opposite vertices has equal charge (2q, 2q or q), so all three opposing field pairs cancel.'),
21:('What is electric-field magnitude at centre O of the pictured uniformly charged semicircle of radius a and linear charge density λ?',
 ['2λ/(ε₀a)','λπ/(ε₀a)','λ/(2πε₀a)','λ/(πε₀a)'],3,'Horizontal components add and vertical components cancel: E=2kλ/a=λ/(2πε₀a).'),
22:('A semicircular ring of radius 0.5 m has total charge 1.4×10⁻⁹ C uniformly distributed. What is the electric field magnitude at its centre, using k=9×10⁹ SI units?',
 ['zero','320 V/m','64 V/m','32 V/m'],4,'E=2kQ/(πr²)=2×9×10⁹×1.4×10⁻⁹/(π×0.5²)≈32 V/m.'),
23:('In the pictured arrangement, equal positive Q sits at B and negative −Q at C, with A above BC. In which labelled direction is the electric field at A?',
 ['towards AL','towards AY','towards AX','towards AZ'],2,'The field from positive B points away from B, and that from negative C points toward C. Their vertical components cancel, leaving the rightward AY direction.'),
24:('A water drop of mass 10⁻⁶ kg bears charge −1×10⁻⁶ C. What electric field balances its weight if g=10 m/s²?',
 ['10 V/m upward','10 V/m downward','0.1 V/m downward','0.1 V/m upward'],2,'To lift a negative charge, its electric force is upward when E points down. Magnitude mg/|q|=10 V/m.'),
25:('Two 1 g identical spheres each bear charge 10⁻⁹ C and hang by equal threads 0.3 cm apart at equilibrium. What is the inclination of either thread to the vertical? Take k=9×10⁹ and g=10 SI units.',
 ['tan⁻¹(0.1)','tan⁻¹(2)','tan⁻¹(1.5)','tan⁻¹(0.6)'],1,'Electrostatic repulsion is kq²/r²=10⁻³ N and weight is 10⁻² N. Hence tanθ=Fe/mg=0.1.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==78
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==358 and idx['chapterCounts']['Physics|Electric Charges and Fields']==46 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==28
 assert set(CODES)==set(range(18,26))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[3].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Electric Charges and Fields'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({20:'q20-hexagons',21:'q21-semicircle',23:'q23-field-direction'}[n])] if n in (20,21,23) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex1','sourcePdf':PDF,'sourcePage':4,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.4 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':4,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE I PDF P.4 Q18–25; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[4],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':4,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Electrostatic Potential and Capacitance','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Electrostatics Exercise I p.4: eight cards, three source diagrams; production unverified')
if __name__=='__main__':main()
