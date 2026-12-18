#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise I p.13 Q95–103; two complete printed meter diagrams preserved."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page13-source-review.json';MANIFEST='pdf-current-electricity-ex1-page13-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z12.json'}
CODES=dict(zip(range(95,104),'CE0096 CE0097 CE0098 CE0099 CE0100 CE0101 CE0102 CE0104 CE0105'.split()))
FIGURES={'q95-meter-bridge':((116,146,222,232),'01c2a9c6f874ad62c1d059939ce2f32c2cc9690cabc15156e9665791c4bd1089'),
'q96-meter-circuit':((202,375,285,443),'ae97dd31ce7ea14e0f6ef611593056e621bdd2dbcc909130ce206201a2526920')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex1-{name}.png'
HELD={}
CARDS={
95:('In the pictured metre bridge, the null point C is x from A along the wire AB. What will its new distance from A be if the radius of the entire wire AB is doubled?',
 ['x','x/4','4x','2x'],1,'Doubling wire radius divides resistance per unit length by four everywhere along AB. Both wire segments scale equally; their resistance ratio and the balance position x are unchanged.'),
96:('For the pictured meter circuit, the voltmeter has resistance 10,000 Ω and the ammeter has resistance 20 Ω. If the ammeter reads 0.1 A and the voltmeter reads 12 V, find R.',
 ['122 Ω','100 Ω','118 Ω','116 Ω'],2,'The voltmeter measures the total 12 V across the series R–ammeter branch; that branch carries 0.1 A. Thus R+20 Ω=12 V/0.1 A=120 Ω, giving R=100 Ω. The voltmeter’s own parallel current is not the ammeter reading.'),
97:('A galvanometer with coil resistance G has a voltmeter range of 1 V. What extra series resistance extends its range to 10 V?',
 ['9G','G','G/9','10G'],1,'With unchanged full-scale galvanometer current, total voltmeter resistance must grow from G to 10G, so the added series resistance is 9G.'),
98:('A galvanometer has 36 Ω resistance. If a 4 Ω shunt is added in parallel, what fraction of the total current flows through the galvanometer?',
 ['1/4','1/9','1/10','1/40'],3,'Parallel branch currents divide inversely to their resistances. The galvanometer fraction is 4/(36+4)=1/10.'),
99:('A 100 Ω galvanometer gives full-scale deflection at 10⁻⁵ A. Approximately what shunt gives a 1 A ammeter range?',
 ['1 Ω','10⁻³ Ω','10⁻⁵ Ω','100 Ω'],2,'At full scale the coil has 100×10⁻⁵=10⁻³ V across it, while the shunt carries 1−10⁻⁵ A. Required S=10⁻³/(1−10⁻⁵) Ω≈10⁻³ Ω, matching the printed approximate choice.'),
100:('Three voltmeters have the same voltage range but coil resistances 10,000 Ω, 8,000 Ω and 4,000 Ω. Which is best for minimizing loading of the measured circuit?',
 ['10,000 Ω','8,000 Ω','4,000 Ω','all are equally good'],1,'For a given measured potential, the highest-resistance voltmeter draws the least current, minimizing circuit loading. Select 10,000 Ω.'),
101:('Twenty percent of the main current flows through a galvanometer of resistance G. What resistance must its parallel shunt have?',
 ['G/50','G/4','50G','9G'],2,'If the galvanometer carries 0.2I, its shunt carries 0.8I. Equal branch voltages give (0.2I)G=(0.8I)S, hence S=G/4. The printed Q101 marker exists despite the narrower inventory regex missing digit-starting stems.'),
102:('A resistance R₁ in series with 10 Ω fills one gap of a metre bridge, and R₂ fills the other. The balance point is 50 cm; after removing 10 Ω it becomes 40 cm. What is R₁?',
 ['20 Ω','10 Ω','60 Ω','40 Ω'],1,'At 50 cm the gap resistances are equal: R₂=R₁+10. After removing 10 Ω the bridge ratio is 40/60=2/3, so R₁/R₂=2/3. Therefore 3R₁=2(R₁+10) and R₁=20 Ω.'),
103:('A 1 Ω voltmeter has a range of 1 V. What additional series resistance extends its range to 100 V?',
 ['10 Ω','1/99 Ω','99 Ω','100 Ω'],3,'Full-scale current is 1 V/1 Ω=1 A. A 100 V range requires 100 Ω total at this current, so add 100−1=99 Ω in series.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==104
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==392 and idx['chapterCounts']['Physics|Current Electricity']==167
 assert set(CODES)==set(range(95,104))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 assert '101.  20% of the main current' in pdf[12].get_text() # Narrow intake marker regex drops digit-starting stems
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
  chapter='Current Electricity'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-current-electricity-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({95:'q95-meter-bridge',96:'q96-meter-circuit'}[n])] if n in (95,96) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex1','sourcePdf':PDF,'sourcePage':13,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.13 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':13,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE I PDF P.13 Q95–103; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[13],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':13,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise I p.13: nine cards, two source meter diagrams; production unverified')
if __name__=='__main__':main()
