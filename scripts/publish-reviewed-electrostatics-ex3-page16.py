#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise III p.16 Q1–7; split field/potential routes and retain three source diagrams."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex3-page16-source-review.json';MANIFEST='pdf-electrostatics-ex3-page16-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex3z01.json',
 'Electrostatic Potential and Capacitance':'physics-electrostatic-potential-and-capacitance-allen-pdf-electrostatics-ex3z01.json'}
CODES=dict(zip(range(1,8),'ES0150 ES0151 ES0152 ES0155 ES0159 ES0161 ES0163'.split()))
FIGURES={
 'q1-three-charges':((122,144,200,212),'d02183f97bb9c08f8108041d0fe2ca8125d1359161239626d3901753bcf9d23b'),
 'q4-semicircle':((135,686,186,766),'1759e2b334c05c4b5db19e936a7092794e520b3db54a6cc3edc8136fa72b341b'),
 'q6-concentric-conductors':((379,520,476,605),'e4cfa6da0d0e530ca81359a87495dff0467da8d16abc8196496432c61ba85aee')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex3-{name}.png'
HELD={}
CARDS={
1:('In the source figure −q₁ is at the origin, +q₂ at distance b on +x and −q₃ at distance a up-left at angle θ to +y. To what expression is the x-component of force on −q₁ proportional?',
 ['q₂/b²−(q₃/a²)sinθ','q₂/b²−(q₃/a²)cosθ','q₂/b²+(q₃/a²)sinθ','q₂/b²+(q₃/a²)cosθ'],3,'Attraction by +q₂ and repulsion by −q₃ both point right in x. The latter contributes (q₃/a²)sinθ.'),
2:('For an electron orbiting a proton at displacement vector r from the nucleus, what is its Coulomb force vector? Let r̂ be the corresponding unit vector and K Coulomb’s constant.',
 ['+Ke²/r² r̂','−Ke²/r³ r̂','+Ke²/r³ r̂','−Ke²/r³ r⃗'],4,'Attraction is inward with magnitude Ke²/r². As a vector this is −Ke² r⃗/r³.'),
3:('Two equal positive point charges Q are separated by 2a, with a third charge q midway. What q permits equilibrium of all three charges?',
 ['−Q/3','−Q/4','Q/2','−Q/2'],2,'For either outer charge, outward force from Q is kQ²/(4a²); midpoint charge must attract with kQ|q|/a². Thus q=−Q/4.'),
4:('As shown, upper and lower halves of a semicircular insulating rod of radius r carry +q and −q uniformly. What is the electric field at centre P?',
 ['Zero','q/(ε₀π²r²) downward perpendicular to OP','q/(ε₀πr²) downward perpendicular to OP','q/(ε₀πr²) along OP'],2,'Each quarter-arc has charge density q/(πr); horizontal contributions cancel, vertical contributions add: E=4kq/(πr²)=q/(ε₀π²r²) downward.'),
5:('A solid conducting sphere carries +3Q inside a concentric conducting shell carrying −Q. What is electric field magnitude at radius R between sphere and shell?',
 ['4Q/(2πε₀R²)','3Q/(4πε₀R²)','3Q/(2πε₀R²)','Q/(2πε₀R)'],2,'A Gaussian sphere between conductors encloses +3Q, giving E=3Q/(4πε₀R²).'),
6:('An isolated metal sphere of radius r₁ is charged to potential φ₁, inside an initially uncharged concentric conducting shell of radius r₂. The sphere and shell are joined by a wire. What is their final common potential?',
 ['φ₁r₁/r₂','φ₁r₂/r₁','φ₁(1−r₂/r₁)','φ₁r₁r₂/(r₁+r₂)'],1,'Initial charge Q=4πε₀r₁φ₁. Connected conductors move it to the outer shell, with final potential Q/(4πε₀r₂)=φ₁r₁/r₂.'),
7:('Two positive charges 12 μC and 8 μC start 10 cm apart. How much external work is needed to bring them 4 cm closer?',
 ['1.3 eV','13 J','5.8 J','5.8 eV'],3,'ΔU=kq₁q₂(1/0.06−1/0.10)=9×10⁹×96×10⁻¹²×(20/3)≈5.76 J, about 5.8 J.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==24
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==339 and idx['chapterCounts']['Physics|Electric Charges and Fields']==0 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==0
 assert set(CODES)==set(range(1,8))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[15].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Electric Charges and Fields' if n<=5 else 'Electrostatic Potential and Capacitance'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-electrostatics-pdf-ex3-q{n:03}';assert ident not in ids
  imgs=[fig({1:'q1-three-charges',4:'q4-semicircle',6:'q6-concentric-conductors'}[n])] if n in (1,4,6) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex3','sourcePdf':PDF,'sourcePage':16,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.16 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':16,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE III PDF P.16 Q1–7; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[16],
  'printed_key_pdf_page':19,'questions':review,'held_source_questions':{str(n):{'pdf_page':16,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Electric Charges and Fields' if n<=5 else 'Electrostatic Potential and Capacitance','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-electrostatics','sourceLabel':'ALLEN PDF · Electrostatics (Exercise III partial)',
   'exercise':'ex3','exerciseLabel':'Exercise 3 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Electrostatics Exercise III p.16: seven split-chapter cards, three source diagrams; production unverified')
if __name__=='__main__':main()
