#!/usr/bin/env python3
"""Review rendered Magnetic Effects Exercise I p.2 Q1–9 and first nine printed-key cells."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex1-page2-source-review.json';MANIFEST='pdf-magnetic-effects-ex1-page2-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex1z01.json'}
# Independent transcription from the printed Exercise I grid on PDF p.13.
PRINT_KEYS_1_TO_9=[4,1,2,2,4,1,3,2,4]
CODES={n:f'MG{n:04}' for n in range(1,10)}
FIGURES={'q2-square-loop':((208,275,269,334),'4b78cdc9d19f770cf1d725911b27704abaa945e8282d9cdb5a87529eee563a32'),
'q3-parallel-wire-loop':((138,434,201,489),'dd091b5cf0c9fc6e1237f479a1bed933129eb05b9443a586efb5df598d547447'),
'q7-tangent-loop':((355,305,489,378),'2e8d1f85f756e80b25668baa67768f60386098c23bbd4b2a35969041fb75b5d1'),
'q9-concentric-loops':((390,666,462,731),'d4f8086de351a9f715eb5727fd377daa0a1231275b3a79184e1a550a5702b4c2')}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex1-{name}.png'
HELD={}
CARDS={
1:('A stationary magnet does not interact magnetically with which of the following?',
 ['an iron rod','a moving charge','a moving magnet','a stationary charge'],4,'A stationary electric charge produces no magnetic field and experiences zero magnetic Lorentz force in the magnet’s stationary frame. The other objects can respond to the magnet.'),
2:('In the pictured square current loop, the side BC produces a magnetic field of magnitude B at the centre O. What is the net magnetic-field magnitude at O from all four equal sides?',
 ['4B','B/2','B','2B'],1,'The same geometry and counterclockwise current give an equal field contribution from each side, all out of the page; the total magnitude is 4B.'),
3:('As pictured, an upward-current long straight wire lies parallel to the left side of a clockwise-current square loop. At a point A inside the loop, how does the total magnetic field compare with that from the loop alone?',
 ['less','more','the same','zero'],2,'Clockwise loop current produces a field into the page at A. The upward current in the external wire also gives a field into the page at a point to its right. These contributions reinforce.'),
4:('A long straight wire carries 10 A along the positive z axis. What magnetic field does it produce at (1 m, 0, 0)?',
 ['1 μT in −y','2 μT in +y','1 μT in −x','2 μT in +x'],2,'The magnitude is μ₀I/(2πr)=2×10⁻⁶ T at r=1 m. The right-hand rule about +z gives direction +y at +x.'),
5:('A circular current-carrying coil has radius R. What is the ratio of magnetic field at its centre to the field at an axial point R√3 from its centre?',
 ['1:1','1:2','1:4','8:1'],4,'B(x)/B(0)=[R²/(R²+x²)]^(3/2). At x=R√3 this is 1/8, so centre-to-axial field ratio is 8:1.'),
6:('The same wire of length L is formed first into a one-turn circular coil and then into a two-turn circular coil. What is the ratio of their magnetic fields at their centres, respectively?',
 ['1:4','1:1','1:8','4:1'],1,'One turn has radius L/(2π); two turns of the same wire have radius L/(4π). Since B=μ₀NI/(2r) at the centre for the same current, the second field is four times the first.'),
7:('For the pictured wire with a circular loop of radius R tangent to straight sections, find the magnetic field at centre O when current I runs clockwise around the circle and to the right along the straight parts.',
 ['μ₀I/(2R) into the page','μ₀I/(2R) out of the page','[μ₀I/(2R)](1−1/π) into the page','[μ₀I/(2R)](1+1/π) out of the page'],3,'The full clockwise circle contributes μ₀I/(2R) into the page; both straight sections together contribute μ₀I/(2πR) out of the page. Subtract to obtain [μ₀I/(2R)](1−1/π) into the page.'),
8:('Which vector equation gives the Biot–Savart law for a current element I dℓ and the unit vector r̂ from it to the observation point?',
 ['dB⃗=(μ₀/4π)(I dℓ sinφ)/r²','dB⃗=(μ₀/4π)(I dℓ⃗ × r̂)/r²','dB⃗=(μ₀/4π)(I dℓ⃗ × r̂)/r³','dB⃗=(μ₀/4π)(I dℓ⃗ × r⃗)/r²'],2,'The vector expression is dB⃗=(μ₀/4π)I(dℓ⃗ × r̂)/r². With the displacement vector r⃗ instead, the denominator must be r³.'),
9:('The pictured concentric loops A and B have radii in the ratio 1:2. If their magnetic-field magnitudes at O are in the ratio B_A:B_B=1:3, what is i₁/i₂?',
 ['1/2','1/3','1/4','1/6'],4,'For a circular loop B∝i/r at the centre. With r_A:r_B=1:2, B_A/B_B=2i₁/i₂=1/3, giving i₁/i₂=1/6.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert sec['text_layer_key_candidate'][:9]==PRINT_KEYS_1_TO_9 and sec['candidate_key_cells']==124
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==394 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==0
 assert set(CODES)==set(range(1,10))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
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
  chapter='Moving Charges and Magnetism'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==PRINT_KEYS_1_TO_9[n-1] and check
  ident=f'physics-moving-charges-and-magnetism-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig({2:'q2-square-loop',3:'q3-parallel-wire-loop',7:'q7-tangent-loop',9:'q9-concentric-loops'}[n])] if n in (2,3,7,9) else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex1','sourcePdf':PDF,'sourcePage':2,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.2 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':2,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE I PDF P.2 Q1–9; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[2],
  'printed_key_pdf_page':13,'questions':review,'held_source_questions':{str(n):{'pdf_page':2,'publisher_code':CODES[n],
   'printed_key':PRINT_KEYS_1_TO_9[n-1],'chapter':'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-magnetic-effects','sourceLabel':'ALLEN PDF · Magnetic Effects (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Magnetic Effects Exercise I p.2: nine cards, four original figures; production unverified')
if __name__=='__main__':main()
