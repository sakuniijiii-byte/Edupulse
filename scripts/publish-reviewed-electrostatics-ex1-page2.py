#!/usr/bin/env python3
"""Review rendered Electrostatics Exercise I p.2 Q1–10; charge quantization and Coulomb checks."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex1-page2-source-review.json';MANIFEST='pdf-electrostatics-ex1-page2-chapter-manifest.json'
CHAPTERS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex1z01.json'}
CODES=dict(zip(range(1,11),('ES%04d'%n for n in range(1,11))))
FIGURES={'q6-charge-separation':((382,275,468,310),'71a607ff30cfde4ed0878f18a8b34888cb6bf1346a2961c745ab2d26c907d230')}
def fig(name):return f'pdf-figures/physics-electrostatics-ex1-{name}.png'
HELD={}
CARDS={
1:('Which listed charge cannot occur on an oil drop in Millikan’s experiment, given the charge quantum e=1.6×10⁻¹⁹ C?',
 ['4.0×10⁻¹⁹ C','6.0×10⁻¹⁹ C','10.0×10⁻¹⁹ C','all of them'],4,'The first three values are respectively 2.5e, 3.75e and 6.25e: none is an integer multiple of e.'),
2:('In nature, electric charge of any system is always which of the following?',
 ['half an integral multiple of the least charge','zero','the square of the least charge','an integral multiple of the least charge'],4,'Charge is quantized in integer multiples of the elementary charge, including the integer zero.'),
3:('A positive point charge is brought near an initially neutral isolated conducting sphere without contact. What is the net charge on the sphere?',
 ['negative and uniform','negative only at the nearest point','negative nonuniformly over its entire surface','zero'],4,'Induction separates positive and negative charges on the conductor but does not add or remove total charge.'),
4:('Two identical spheres each carry charge q and repel with force F. If half the charge of one sphere is transferred to the other, what is their new force at fixed separation?',
 ['3F/4','3F/8','3F/2','none of these'],1,'The final charges are q/2 and 3q/2; their product is 3q²/4 instead of q².'),
5:('Two point charges separated by r in air exert force F. At what separation in a medium of dielectric constant K do they exert the same force?',
 ['rK','r/K','r/√K','r√K'],3,'In the medium force is proportional to 1/(Kr′²). Equating to 1/r² gives r′=r/√K.'),
6:('As pictured, two like charges 9e and 16e are separated by 70 cm. Where can a third charge be placed so that it experiences zero net force?',
 ['30 cm from 9e','40 cm from 16e','40 cm from 9e','both (1) and (2)'],4,'Between them field cancellation requires 9/x²=16/(70−x)², giving x=30 cm from 9e and 40 cm from 16e.'),
7:('Two fixed positive charges +9q and +q are 16 cm apart. Where between them should a third charge Q be placed for equilibrium of the complete three-charge system?',
 ['24 cm from +9q','12 cm from +9q','24 cm from +q','12 cm from +q'],2,'Net field on Q vanishes at x satisfying 9/x²=1/(16−x)²: x=12 cm from +9q. Choosing a suitable negative Q also balances both outer charges.'),
8:('Charges +7 μC and −5 μC attract with force F. If charge −2 μC is added to both, what is their force at the same separation?',
 ['F','F/2','2F','zero'],1,'New charges are +5 μC and −7 μC: the product and hence attractive force magnitude remain unchanged.'),
9:('Two equal like charges 5 cm apart repel with 0.144 N. What is the charge on each in μC, using k=9×10⁹ SI units?',
 ['0.2','2','20','12'],1,'q=√(Fr²/k)=√(0.144×0.05²/(9×10⁹))=2×10⁻⁷ C=0.2 μC.'),
10:('Point charges +2 μC and +6 μC repel with force 12 N. If each receives an additional charge −4 μC, what force acts at the same distance?',
 ['4 N attractive','60 N attractive','4 N repulsive','12 N attractive'],1,'Charges become −2 μC and +2 μC. Their product magnitude falls from 12 to 4 (μC)², giving 4 N attraction.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==78
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==356 and idx['chapterCounts']['Physics|Electric Charges and Fields']==29 and idx['chapterCounts']['Physics|Electrostatic Potential and Capacitance']==28
 assert set(CODES)==set(range(1,11))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[1].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[fig('q6-charge-separation')] if n==6 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-electrostatics','section':'ex1','sourcePdf':PDF,'sourcePage':2,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.2 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':2,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED ELECTROSTATICS EXERCISE I PDF P.2 Q1–10; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[2],
  'printed_key_pdf_page':10,'questions':review,'held_source_questions':{str(n):{'pdf_page':2,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Electrostatics Exercise I p.2: ten cards, one source diagram; production unverified')
if __name__=='__main__':main()
