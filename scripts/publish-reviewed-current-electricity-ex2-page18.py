#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise II p.18 Q24–29; reviewed matching table and bulb bridge."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex2-page18-source-review.json';MANIFEST='pdf-current-electricity-ex2-page18-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex2z04.json'}
CODES=dict(zip(range(24,30),'CE0258 CE0259 CE0260 CE0261 CE0263 CE0264'.split()))
FIGURES={'q24-triangle-mesh':((107,110,227,210),'88332d5f82e1e00d47b9fa9776fe0fa03127503f9a88a2b3998215b9abe59917'),
'q26-matching-table':((76,534,257,662),'e59a85e2ee28cae090a3ad29df1851433671806f8936aa9725509428bfb9df81'),
'q28-current-divider':((339,310,540,400),'4e3a998512acbbe3c333c66b8c6fdb710898d66bea8e0ea9e0c4f46bdee74d34'),
'q29-bulb-bridge':((344,554,483,680),'dc0abe2740b91687ee67c8e9878b44c02410517b36f78950af0b7cef83f96c4f')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex2-{name}.png'
HELD={}
CARDS={
24:('Find the equivalent resistance between A and B of the pictured triangle mesh: bottom-left 4 Ω, bottom-right 8 Ω, top-left 4 Ω, top-right 8 Ω and 6 Ω between the middle nodes.',
 ['7.2 Ω','16 Ω','30 Ω','4.8 Ω'],2,'The two middle nodes are joined by 6 Ω in parallel with their upper 4+8=12 Ω path, giving 4 Ω between them. Add outer 4 Ω and 8 Ω in series: 4+4+8=16 Ω.'),
25:('Two solid conductors of the same material, length and resistance have circular and square cross-sectional areas A₁ and A₂ respectively. What is A₁/A₂?',
 ['1.5','1','0.8','2'],2,'R=ρL/A depends only on area, not whether its cross-section is circular or square. Same material, length and resistance imply A₁=A₂.'),
26:('Match the pictured columns A: drift velocity, B: electrical resistivity, C: relaxation period, D: current density to expressions P: m/(ne²ρ), Q: nev_d, R: eEτ/m, S: E/J. Which ordered matching is correct?',
 ['A–R, B–S, C–P, D–Q','A–R, B–S, C–Q, D–P','A–R, B–P, C–S, D–Q','A–R, B–Q, C–S, D–P'],1,'vd=eEτ/m is R; ρ=E/J is S; ρ=m/(ne²τ) rearranges to τ=m/(ne²ρ), P; current density J=nev_d is Q.'),
27:('Four wires of equal length, area and material have equivalent resistance 0.25 Ω when in parallel. What is their equivalent resistance in series?',
 ['0.25 Ω','0.5 Ω','1 Ω','4 Ω'],4,'Each wire has resistance 4×0.25=1 Ω. Four in series total 4 Ω.'),
28:('In the pictured network, r₁ carries current i₁ before it splits between r₂ (i₂) and r₃ (i₃). What is i₃/i₁?',
 ['r₁/(r₂+r₃)','r₂/(r₂+r₃)','r₁/(r₁+r₂)','r₂/(r₁+r₃)'],2,'The r₂ and r₃ paths share voltage, so i₃/i₁=(1/r₃)/(1/r₂+1/r₃)=r₂/(r₂+r₃).'),
29:('Five bulbs, each rated at 220 V, are connected across a 220 V source in the pictured bridge. The arms A–C, C–B, A–D, D–B and C–D are rated 30 W, 60 W, 60 W, 120 W and 60 W. What total power is consumed?',
 ['20 W','40 W','60 W','100 W'],3,'Bulb resistance is (220 V)²/P. The ratios of arm resistances are 2:1 (upper) and 2:1 (lower), so the C–D bulb carries no current. For series arms, equivalent 220 V power is (30×60)/(30+60)=20 W on top and (60×120)/(60+120)=40 W below: 60 W total.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==48
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==377 and idx['chapterCounts']['Physics|Current Electricity']==52
 assert set(CODES)==set(range(24,30))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[17].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[fig({24:'q24-triangle-mesh',26:'q26-matching-table',28:'q28-current-divider',29:'q29-bulb-bridge'}[n])] if n in (24,26,28,29) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex2','sourcePdf':PDF,'sourcePage':18,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.18 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':18,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE II PDF P.18 Q24–29; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[18],
  'printed_key_pdf_page':21,'questions':review,'held_source_questions':{str(n):{'pdf_page':18,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise II p.18: six cards, four source diagrams; production unverified')
if __name__=='__main__':main()
