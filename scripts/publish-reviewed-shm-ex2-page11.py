#!/usr/bin/env python3
"""Review rendered SHM Exercise II p.11 Q1–7, preserving four ordered acceleration graphs."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - SHM  (1).pdf'
REVIEW='pdf-shm-ex2-page11-source-review.json';MANIFEST='pdf-shm-ex2-page11-chapter-manifest.json'
CHAPTERS={'Oscillations':'physics-oscillations-allen-pdf-shm-ex2z01.json'}
CODES=dict(zip(range(1,8),'SH0127 SH0128 SH0129 SH0131 SH0133 SH0137 SH0138'.split()))
FIGURES={
 'q1-opt1':((91,207,182,263),'bc80ac7334861cc5d0954d980e4e0abc9d38a2a7c8b85ebfa720689b8abcae4c'),
 'q1-opt2':((91,263,182,319),'254b53e6ee12a53d62a7785722d858d3978427eeca7b91d2851270a3a1599a3b'),
 'q1-opt3':((91,319,182,375),'f852d6cdb88ab503a0f63591617f0d89ffaa6a0e7985b843c9a16770a167ae8a'),
 'q1-opt4':((91,375,182,431),'7c7e58ded6c6a511b51e88b374a0997833d320e0069bab6be2b5cf7501218676')}
def fig(name):return f'pdf-figures/physics-shm-ex2-{name}.png'
HELD={}
CARDS={
1:('A body oscillates on a smooth surface with x=Acos(ωt). Which of the four ordered acceleration–time graphs correctly represents its acceleration?',
 ['Diagram (1)','Diagram (2)','Diagram (3)','Diagram (4)'],3,'a=−Aω²cos(ωt), so the graph starts at its negative extremum at t=0, rises positive midcycle, and returns negative after one period: diagram (3).'),
2:('Two displacements y₁=a sin(ωt) and y₂=b cos(ωt) are superimposed. What is the resulting motion?',
 ['SHM with amplitude a/b','SHM with amplitude √(a²+b²)','SHM with amplitude (a+b)/2','Not SHM'],2,'Sine and cosine at the same frequency add to a single sinusoid of amplitude √(a²+b²).'),
3:('In SHM, speeds at distances x₁ and x₂ from the mean are V₁ and V₂. Which formula gives the period T?',
 ['2π√((x₂²−x₁²)/(V₁²−V₂²))','2π√((V₁²+V₂²)/(x₁²+x₂²))','2π√((V₁²−V₂²)/(x₁²−x₂²))','2π√((x₁²+x₂²)/(V₁²+V₂²))'],1,'V²=ω²(A²−x²) implies V₁²−V₂²=ω²(x₂²−x₁²), and T=2π/ω.'),
4:('An SHM particle has maximum acceleration α and maximum velocity β. What is its period?',
 ['2πβ/α','β²/α²','α/β','β²/α'],1,'For amplitude A, α=Aω² and β=Aω, hence ω=α/β and T=2πβ/α.'),
5:('A vertical spring with suspended mass m has period 3 s. Increasing the mass by 1 kg makes its period 5 s. Find m in kg.',
 ['16/9','9/16','3/4','4/3'],2,'T²∝m; (m+1)/m=(5/3)²=25/9, so m=9/16 kg.'),
6:('A spring of constant k is cut into lengths in ratio 1:2:3. The pieces are connected first in series with effective constant k′, then in parallel with k″. What is k′:k″?',
 ['1:9','1:11','1:14','1:16'],2,'Piece constants are 6k, 3k and 2k. Series restoring constant equals original k; parallel sum is 11k. Ratio 1:11.'),
7:('An SHM particle has amplitude 3 cm. At displacement 2 cm its speed magnitude equals its acceleration magnitude numerically in SI units. What is its period?',
 ['√5/(2π) s','4π/√5 s','2π/√3 s','√5/π s'],2,'ω√(A²−x²)=ω²x gives ω=√(0.03²−0.02²)/0.02=√5/2 s⁻¹. Thus T=4π/√5 s.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/shm-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==24
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==315 and idx['chapterCounts']['Physics|Oscillations']==18
 assert set(CODES)==set(range(1,8))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[10].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Oscillations'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-shm-pdf-ex2-q{n:03}';assert ident not in ids
  imgs=[]
  optfigs=[[fig(f'q1-opt{i}')] for i in range(1,5)] if n==1 else [[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-shm','section':'ex2','sourcePdf':PDF,'sourcePage':11,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.11 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':11,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED SHM EXERCISE II PDF P.11 Q1–7; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[11],
  'printed_key_pdf_page':14,'questions':review,'held_source_questions':{str(n):{'pdf_page':11,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Oscillations','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-shm','sourceLabel':'ALLEN PDF · SHM (Exercise II partial)',
   'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED SHM Exercise II p.11: seven cards and four ordered acceleration diagrams; production unverified')
if __name__=='__main__':main()
