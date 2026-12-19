#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise III p.25 Q24–31; hold incompatible key and unknown meter shunt current."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex3-page25-source-review.json';MANIFEST='pdf-current-electricity-ex3-page25-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex3z04.json'}
CODES=dict(zip(range(24,32),'CE0129 CE0132 CE0141 CE0142 CE0143 CE0144 CE0145 CE0146'.split()))
FIGURES={'q24-parallel-resistors':((91,128,265,230),'1480a4cacacb6fbfb299d5fbae5dfbeeb45dedeb83380ac92d6e0e332f4ccf78'),
 'q25-wire-circle':((131,342,211,393),'f891bc9eb64749174e1e845ed5f235eb0edbc6abe2473b270e8f8d03d64d4520'),
 'q28-ring-arcs':((437,196,528,287),'024bc8646428525cf33996c8c3890388e6d4bef8ceb89f6b5f0f43c7ab3bd370'),
 'q30-cell-galvanometer':((366,529,500,592),'afa637e3465a54f2288245f43e727f705cdc6410186037d600ef9078c7eeb53c')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex3-{name}.png'
HELD={
26:'The rendered arrows show 1 A from A to C and 2 A from C to the right, so 1 A comes from D down the 2 Ω middle arm: VD−VC=2 V. The 1 V lower cell is drawn positive toward C, hence VC−VA=1 V. The 2 V upper cell is positive toward D, giving VD−VB=2 V. Thus VB−VA=+1 V (choice 1), not the printed −2 V (choice 4). Do not publish the disputed circuit as a single-key card.',
31:'The 25 mV full-scale voltmeter voltage and desired 25 A range fix a shunt only if its full-scale meter current Ig is also known or explicitly negligible: S=0.025/(25−Ig) Ω. The printed 0.001 Ω is the Ig≈0 approximation; neither meter resistance nor Ig is specified. Hold rather than make the approximate key exact.'}
CARDS={
24:('In the pictured network, current in the upper 4 Ω resistor is 1 A. What is the magnitude of potential difference between M and N?',
 ['0.5 V','3.2 V','1.5 V','1.0 V'],2,'P-to-M voltage is 4 V (4 Ω×1 A). The lower two 0.5 Ω resistors are parallel, giving 0.25 Ω, in series with 1 Ω. Lower current is 4/1.25=3.2 A, so the N–M drop across 1 Ω is 3.2 V.'),
25:('A wire of resistance 12 Ω per metre forms a circular ring of radius 10 cm. What resistance is measured between diametrically opposite points A and B?',
 ['6 Ω','0.6π Ω','3 Ω','6π Ω'],2,'Each semicircle has length πr=0.1π m and resistance 1.2π Ω. The equal halves in parallel give 0.6π Ω.'),
27:('A galvanometer of resistance G is shunted by S. What series resistance must be added to the combination to keep the original main-circuit current unchanged?',
 ['G/(S+G)','S²/(S+G)','SG/(S+G)','G²/(S+G)'],4,'The shunted meter has resistance SG/(S+G). To restore G overall, add G−SG/(S+G)=G²/(S+G) in series.'),
28:('A circular wire ring has total resistance R₀=12 Ω. It is tapped at points A and B into shorter arc ℓ₁ and longer arc ℓ₂, as pictured. What ratio ℓ₁/ℓ₂ makes the resistance between A and B equal 8/3 Ω?',
 ['3/8','1/2','5/8','1/3'],2,'Let x=ℓ₁/ℓ₂<1. Arc resistances sum to 12 Ω and parallel equivalent is 12x/(1+x)². Setting 8/3 gives x=1/2 (the other algebraic root 2 contradicts ℓ₁<ℓ₂).'),
29:('A bulb rated 220 V, 100 W operates at voltage 2.5% below its rated voltage. Approximately what percent below rated power does it consume, assuming fixed resistance?',
 ['5%','10%','20%','2.5%'],1,'At fixed resistance P∝V². The fractional power loss is 1−(0.975)²=0.049375≈5%.'),
30:('In the source circuit, cells A and B have negligible internal resistance and the galvanometer reads zero. If VA=12 V, R₁=500 Ω and R=100 Ω, what is VB?',
 ['12 V','6 V','4 V','2 V'],4,'Zero galvanometer current means the right cell terminal matches the divider node. That node is VA·R/(R₁+R)=12×100/600=2 V.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex3');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==32
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==372 and idx['chapterCounts']['Physics|Current Electricity']==23
 assert set(CODES)==set(range(24,32))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[24].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[fig({24:'q24-parallel-resistors',25:'q25-wire-circle',28:'q28-ring-arcs',30:'q30-cell-galvanometer'}[n])] if n in (24,25,28,30) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex3','sourcePdf':PDF,'sourcePage':25,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.25 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':25,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE III PDF P.25 EXCEPT Q26/Q31 HELD; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[25],
  'printed_key_pdf_page':26,'questions':review,'held_source_questions':{str(n):{'pdf_page':25,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise III p.25: six cards, four source diagrams, Q26/Q31 held; production unverified')
if __name__=='__main__':main()
