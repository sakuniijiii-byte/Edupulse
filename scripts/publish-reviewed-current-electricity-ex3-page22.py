#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise III p.22 Q1–9; preserve all six circuit schematics."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex3-page22-source-review.json';MANIFEST='pdf-current-electricity-ex3-page22-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex3z01.json'}
CODES=dict(zip(range(1,10),'CE0186 CE0190 CE0191 CE0192 CE0193 CE0194 CE0195 CE0196 CE0197'.split()))
FIGURES={
 'q2-three-branch-circuit':((116,301,271,402),'27bf35a5a1f8b3d98a6527463652aa7950d76747d101e639bc764e021e7c02bd'),
 'q3-potential-circuit':((94,482,290,568),'2dfb1d05ded3c9bb88895f9ee4c7e7650c10c183bc5bb1a18c9286997d6ae9b5'),
 'q4-resistor-network':((87,640,286,718),'b696e9e49389451f3a7d2ab68610187f9126154c2376970b3361b222e2d483ba'),
 'q5-shorted-network':((344,113,544,206),'bb01ca4abe0a5789ee1893efe4319f6cf7c65bae055c1fbc0ca0257772896829'),
 'q6-ammeter-circuit':((350,258,545,340),'a924f1de2024bf160e359a91425948a98428040d98c9abf921082e0e2c83739e'),
 'q9-parallel-batteries':((383,648,483,728),'12c1f878a7200ebb240d9141ec11ca03f6f7ba09a721ef85336c3b97e86515d9')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex3-{name}.png'
HELD={}
CARDS={
1:('When a potential difference is applied across a linear metallic conductor, which statement describes its free electrons in steady state?',
 ['they accelerate continuously from lower to higher potential','they accelerate continuously from higher to lower potential','they acquire constant drift velocity from lower to higher potential','each starts moving from rest at its own location'],3,'Collisions prevent unbounded acceleration; electrons drift opposite the electric field, from lower electric potential toward higher potential.'),
2:('In the source circuit, the outer left and right branches each contain two 1 Ω resistors and a 2 V cell, while the central branch contains a 4 Ω resistor and 4 V cell. What is Va−Vb?',
 ['2.4 V','2.8 V','2 V','3.2 V'],1,'Let V=Va−Vb. With all cell positive poles above, Kirchhoff’s law gives (V−2)/2+(V−4)/4+(V−2)/2=0, hence V=2.4 V.'),
3:('For the pictured circuit with currents 2 A entering at G, 1 A leaving the top right branch and 3 A leaving the lower right branch, what is VG−VH?',
 ['0','15 V','7 V','3 V'],3,'At the middle junction 4 A goes right, 2 A comes from G and 2 A comes upward from H. Across 4 Ω, 3 V cell and 2 Ω: VG−Vmiddle=8−3+4=9 V. Since VH−Vmiddle=2 V, VG−VH=7 V.'),
4:('What is equivalent resistance between A and B in the pictured network of identical resistors R and two bridging wires?',
 ['3R/2','2R','R','R/2'],1,'The top bridging wire bypasses the middle horizontal resistor; the lower connection leaves the first and lower R in parallel between A and the shared node. Their R/2 is in series with the last R, totalling 3R/2.'),
5:('What current is drawn from the 4 V battery in the pictured network with 2 Ω upper and middle resistors and two 4 Ω diagonal/right resistors?',
 ['4 A','3 A','2 A','0 A'],1,'The bottom wire shorts both 4 Ω resistors. The two 2 Ω resistors lie in parallel directly across 4 V, so Req=1 Ω and I=4 A.'),
6:('What does the ammeter read in the source circuit of three 2 Ω resistors and two ideal 2 V batteries?',
 ['1 A','1/2 A','2/3 A','3 A'],3,'Set the upper battery right node to 0 V, left node to 2 V; let the middle junction be x and bottom-right be x−2 V. Supernode KCL gives (x−2)/2+x/2+(x−2)/2=0, x=4/3 V. The middle 2 Ω and ammeter carry x/2=2/3 A.'),
7:('One hundred identical cells of emf 5 V and internal resistance 1 Ω are arranged in equal series rows connected in parallel to drive maximum current in a 25 Ω load. How many rows are needed?',
 ['2','4','5','10'],1,'With n cells per row and 100/n rows, equivalent emf is 5n and internal resistance n²/100 Ω. Load current 5n/(25+n²/100) is maximized when n²/100=25, so n=50 and rows=2.'),
8:('Two nonideal batteries are connected in parallel. Which statements hold? A: equivalent emf is smaller than either battery emf. B: equivalent internal resistance is smaller than either individual internal resistance.',
 ['both A and B','A only','B only','neither'],3,'For like-oriented sources the open-circuit equivalent emf is a conductance-weighted average, not below both. The equivalent resistance of their positive internal resistances in parallel is smaller than either.'),
9:('In the source parallel circuit, an 8 V cell with 4 Ω branch and a 6 V cell with 6 Ω branch drive an 8 Ω middle branch. What is current through the 8 Ω resistor?',
 ['0.69 A','0.92 A','1.30 A','1.6 A'],1,'With both positive terminals on left, set common left-minus-right voltage V. KCL gives (V−8)/4+V/8+(V−6)/6=0, hence V=72/13 V and I=V/8=9/13≈0.69 A.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==32
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==369 and idx['chapterCounts']['Physics|Current Electricity']==0
 assert set(CODES)==set(range(1,10))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[21].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  ident=f'physics-current-electricity-pdf-ex3-q{n:03}';assert ident not in ids
  imgs=[fig({2:'q2-three-branch-circuit',3:'q3-potential-circuit',4:'q4-resistor-network',5:'q5-shorted-network',6:'q6-ammeter-circuit',9:'q9-parallel-batteries'}[n])] if n in (2,3,4,5,6,9) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex3','sourcePdf':PDF,'sourcePage':22,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.22 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':22,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE III PDF P.22 Q1–9; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[22],
  'printed_key_pdf_page':26,'questions':review,'held_source_questions':{str(n):{'pdf_page':22,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Current Electricity','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-current-electricity','sourceLabel':'ALLEN PDF · Current Electricity (Exercise III partial)',
   'exercise':'ex3','exerciseLabel':'Exercise 3 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Current Electricity Exercise III p.22: nine cards, six source circuits; production unverified')
if __name__=='__main__':main()
