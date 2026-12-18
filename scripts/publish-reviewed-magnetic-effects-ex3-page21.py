#!/usr/bin/env python3
"""One-shot source-reviewed Magnetic Effects Exercise III PDF p.21 Q1–6 (printed p.72)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex3-page21-source-review.json';MANIFEST='pdf-magnetic-effects-ex3-page21-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a01.json'}
# Read from the Exercise III printed answer grid on PDF p.28.
KEY=[3,2,3,2,2,3]
CODES={1:'MG0223',2:'MG0224',3:'MG0226',4:'MG0228',5:'MG0229',6:'MG0230'}
BOXES={'q1-finite-wire':(112,126,221,229),'q2-opposite-currents':(108,359,235,453),
 'q4-right-angle-wires':(351,124,493,242),'q6-split-loop':(358,532,483,644)}
HELD={}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex3-{name}.png'
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
CARDS={
1:('A finite straight wire LN carries current I and the source diagram places P a distance a from its midpoint foot M, with N at 3a/4 above M and L at 4a/3 below M. What is the field magnitude at P?',
 ['7μ₀I/(10πa)','14μ₀I/(5πa)','7μ₀I/(20πa)','70μ₀I/(2πa)'],3,
 'The finite-wire formula B=μ₀I(sinθ₁+sinθ₂)/(4πa) has endpoint sines 3/5 and 4/5, giving 7μ₀I/(20πa).',['q1-finite-wire']),
2:('Two infinitely long wires pierce the page at distances r from P, at equal transverse offsets +a and −a from M as shown. Their currents I point respectively out of and into the page. What is the field magnitude at P?',
 ['μ₀I√(r²−a²)/(πr²)','μ₀Ia/(πr²)','μ₀I√(r²−a²)/(2πr²)','μ₀Ia/(2πr²)'],2,
 'Each wire gives μ₀I/(2πr). By the right-hand rule, their perpendicular components cancel and the components along the common symmetry direction add, giving 2[μ₀I/(2πr)](a/r)=μ₀Ia/(πr²).',['q2-opposite-currents']),
3:('A lower horizontal wire is held suspended by magnetic attraction to a parallel fixed wire directly above it. What is the lower wire’s instantaneous acceleration if the current in exactly one wire reverses?',
 ['g downward','g upward','2g downward','2g upward'],3,
 'Initially magnetic attraction upward balances mg. Reversing one current makes the same-magnitude magnetic force downward; together with gravity the net force is 2mg downward.',[]),
4:('What is the magnetic field at P due to the source’s two right-angle current paths of offset a, with the other straight sections radial to P?',
 ['μ₀I/(4πa), out of the page','μ₀I/(2πa), out of the page','μ₀I/(πa), into the page','zero'],2,
 'Only the perpendicular semi-infinite arms contribute; each supplies μ₀I/(4πa) out of the page. The radial straight arms give zero field at P.', ['q4-right-angle-wires']),
5:('For x much smaller than loop radius R, the axial field of a current loop falls by about 5% relative to its centre field. In the small-x approximation, how far is the point from the centre?',
 ['R/√10','R/√30','R/√50','R/√150'],2,
 'B(x)/B(0)=(1+x²/R²)^(−3/2)≈1−3x²/(2R²). Setting the fractional decrease to 0.05 gives x≈R/√30.',[]),
6:('A circular wire is connected across a battery at two points. Its two arc lengths are ℓ₁ and ℓ₂ and carry currents i₁ and i₂ as in the diagram. Which relation holds?',
 ['i₁/ℓ₁=i₂/ℓ₂','ℓ₁²/i₁²=ℓ₂²/i₂²','i₁ℓ₁=i₂ℓ₂','i₁i₂=ℓ₁ℓ₂'],3,
 'The arc resistances are proportional to their lengths. Both arcs have the same applied potential difference, so i₁ℓ₁=i₂ℓ₂.',['q6-split-loop'])
}
def main():
 intake=json.loads((D/'pdf-new-physics-intake.json').read_text())
 src=next(x for x in intake['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex3');assert sec['text_layer_key_candidate'][:6]==KEY and sec['candidate_key_cells']==61
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==418 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==109 and idx['chapterCounts']['Physics|Magnetism and Matter']==44
 assert set(CARDS)|set(HELD)==set(CODES)==set(range(1,7)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert pdf[20].get_text().count(code)==1,(n,code)
 for name,box in BOXES.items():
  raw=pdf[20].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert (R/'images'/fig(name)).read_bytes()==raw,name
 existing_ids=set();existing_stems=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if q.get('id'):existing_ids.add(q['id'])
   if isinstance(q.get('q'),str):existing_stems.add(norm(q['q']))
 assert all(norm(card[0]) not in existing_stems for card in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 figure_sha={name:sha((R/'images'/fig(name)).read_bytes()) for name in BOXES}
 for n,(stem,options,answer,check,figs) in CARDS.items():
  chapter='Moving Charges and Magnetism'
  assert answer==KEY[n-1] and len(options)==len(set(options))==4 and check
  ident=f'physics-{chapter.lower().replace(" ","-")}-pdf-ex3-q{n:03}';assert ident not in existing_ids
  imgs=[fig(f) for f in figs];optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex3','sourcePdf':PDF,'sourcePage':21,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.21 · {CODES[n]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':21,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE III PDF P.21 Q1–6; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[21],'printed_key_pdf_page':28,
  'questions':review,'held_source_questions':{str(n):{'pdf_page':21,'publisher_code':CODES[n],
   'printed_key':KEY[n-1],'chapter':'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':figure_sha,'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),'chapter_bank_files':CHAPTERS,
  'new_questions':len(review),'new_ordered_choices':len(review)*4,'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in BOXES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-magnetic-effects','sourceLabel':'ALLEN PDF · Magnetic Effects (Exercise III partial)',
   'exercise':'ex3','exerciseLabel':'Exercise 3 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Magnetic Effects Exercise III p.21: six analytical cards, four source diagrams; production unverified')
if __name__=='__main__':main()
