#!/usr/bin/env python3
"""Review rendered Current Electricity Exercise II p.17 Q17–23; reviewed cell polarities and directed loops."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex2-page17-source-review.json';MANIFEST='pdf-current-electricity-ex2-page17-chapter-manifest.json'
CHAPTERS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex2z03.json'}
CODES=dict(zip(range(17,24),'CE0250 CE0251 CE0253 CE0254 CE0255 CE0256 CE0257'.split()))
FIGURES={'q17-mismatched-bridge':((94,112,244,210),'2c532d164f9ae1d1c0e37867e60dcb533e12933c68d016f6ccd543a81bb49f8d'),
'q18-meter-bridge-swap':((96,326,250,442),'655ba3941038bf51a43958e68460ff758d3192ad81c247982051eb176f96ffe9'),
'q20-resistivity-graphs':((334,131,530,265),'aec8dc574fb7c758a6f559e4b61765ef39afd1fe06d0a952b0a9bd317a1edf18'),
'q22-opposing-cells':((361,458,480,541),'7747e2726f5f71da5d3e4148a14f64ebf69f0d50d1687fc99c148788c79ab62e'),
'q23-kirchhoff-loop':((350,612,529,695),'c5fa700dc6b3b7c272472596a93deaaf9f0539138316e202953dc4fd9682d2a7')}
def fig(name):return f'pdf-figures/physics-current-electricity-ex2-{name}.png'
HELD={20:'Rendered graph (2) is the familiar approximately linear increase of copper resistivity with temperature, whereas printed key selects convex graph (4). Without a stated temperature range or a defensible model establishing graph (4), do not source-lock this disputed key.'}
CARDS={
17:('What does the ideal voltmeter read between the midpoints of the pictured two parallel arms (20 Ω then 30 Ω on top, 30 Ω then 20 Ω below) supplied by a 2 V cell?',
 ['0.6 V','0 V','0.5 V','0.4 V'],4,'Each 50 Ω branch carries 2/50 A. From their common left node the upper midpoint drops (20/50)×2=0.8 V while the lower drops (30/50)×2=1.2 V. Difference: 0.4 V.'),
18:('A metre bridge originally balances with P/Q=ℓ₁/ℓ₂ as pictured. If the cell and galvanometer are interchanged, can it still balance? If so, at what condition?',
 ['yes, P/Q=(ℓ₂−ℓ₁)/(ℓ₂+ℓ₁)','no, no null point','yes, P/Q=ℓ₂/ℓ₁','yes, P/Q=ℓ₁/ℓ₂'],4,'Interchanging battery and null detector in the passive bridge preserves its balance via reciprocity. The ratio of the two arms remains P/Q=ℓ₁/ℓ₂.'),
19:('A charged particle has drift velocity 7.5×10⁻⁴ m/s in electric field 3×10⁻¹⁰ V/m. What is its mobility in m²/(V·s)?',
 ['2.25×10⁻¹⁵','2.25×10¹⁵','2.5×10⁶','2.5×10⁻⁶'],3,'Mobility μ=vd/E=(7.5×10⁻⁴)/(3×10⁻¹⁰)=2.5×10⁶ m²/(V·s).'),
21:('A 1.5 m resistance wire in the left metre-bridge gap balances a 10 Ω right-gap resistance at a wire-length ratio of 3:2. What is the length of 1 Ω of the resistance wire?',
 ['1.5×10⁻² m','1.0×10⁻² m','1.0×10⁻¹ m','1.5×10⁻¹ m'],3,'Balance gives R/10=3/2, so the entire 1.5 m resistance wire is 15 Ω. Its resistance per metre is 10 Ω/m; 1 Ω occupies 0.10 m.'),
22:('In the pictured single loop, the 2 V and 4 V cells point with their positive terminals to the left; the resistors are 1 Ω, 1 Ω and 4 Ω. What is current I in the indicated bottom-branch direction?',
 ['0.75 A','1 A','1.5 A','0.5 A'],2,'Following the indicated bottom left-to-right direction around the loop, both cells are crossed from − to + and add: 2+4=6 V. Series resistance 1+1+4=6 Ω, I=1 A.'),
23:('For the pictured loop B→C→D→E→B, with directed currents i₂ through R₂ and i₃ downward through R₁ and cell polarities shown, which Kirchhoff loop equation holds?',
 ['−i₂R₂ + E₂ − E₃ + i₃R₁ = 0','i₂R₂ + E₂ − E₃ − i₃R₁ = 0','i₂R₂ + E₂ + E₃ + i₃R₁ = 0','−i₂R₂ + E₂ + E₃ + i₃R₁ = 0'],2,'Traversing B→C→D→E→B gives −i₂R₂−E₂+E₃+i₃R₁=0. Multiply by −1 to match choice 2.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==48
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==376 and idx['chapterCounts']['Physics|Current Electricity']==46
 assert set(CODES)==set(range(17,24))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[16].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  imgs=[fig({17:'q17-mismatched-bridge',18:'q18-meter-bridge-swap',22:'q22-opposing-cells',23:'q23-kirchhoff-loop'}[n])] if n in (17,18,22,23) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-current-electricity','section':'ex2','sourcePdf':PDF,'sourcePage':17,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.17 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':17,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED CURRENT ELECTRICITY EXERCISE II PDF P.17 Q17–23; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[17],
  'printed_key_pdf_page':21,'questions':review,'held_source_questions':{str(n):{'pdf_page':17,'publisher_code':CODES[n],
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
 print('LOCALLY PUBLISHED Current Electricity Exercise II p.17: six cards, Q20 held, five source diagrams; production unverified')
if __name__=='__main__':main()
