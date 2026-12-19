#!/usr/bin/env python3
"""One-shot source-reviewed Magnetic Effects Exercise III PDF p.22 Q7–13 (printed p.73)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf'
REVIEW='pdf-magnetic-effects-ex3-page22-source-review.json';MANIFEST='pdf-magnetic-effects-ex3-page22-chapter-manifest.json'
CHAPTERS={'Moving Charges and Magnetism':'physics-moving-charges-and-magnetism-allen-pdf-magnetism-ex3a02.json'}
# Read from the Exercise III printed answer grid on PDF p.28.
KEY=[4,3,1,2,2,2,1]
CODES={n:f'MG{n+224:04}' for n in range(7,14)}
BOXES={'q7-diamond-circuits':(60,161,286,211),'q8-perpendicular-wires':(111,352,229,454),
 'q9-rotated-ring':(88,616,254,678),
 'q10-graph-a':(327,144,434,211),'q10-graph-b':(433,144,553,211),
 'q10-graph-c':(327,211,434,290),'q10-graph-d':(433,211,553,290),
 'q13-tracks':(382,636,465,681)}
HELD={12:'The printed key selects both zero magnetic field on the axis and zero electric field near a steady current-carrying wire. In an ordinary resistive wire, nonzero axial electric field drives current and its tangential component is continuous at the surface; exterior field in the vicinity cannot generally be asserted zero. The source does not specify an idealization that justifies statement (c).'}
def fig(name):return f'pdf-figures/physics-moving-charges-and-magnetism-ex3-{name}.png'
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
CARDS={
7:('Two thick and two thin wires of identical material and length make each square circuit P, Q and R as shown. For which arrangements is the magnetic field at the square’s centre zero?',
 ['P only','P and Q only','Q and R only','P and R only'],4,
 'The two branch contributions to the central field oppose. In P and R each branch contains one thick and one thin side, so their total resistances and currents match; in Q both thick sides lie on one branch, giving unequal currents.',['q7-diamond-circuits']),
8:('An infinite wire along +x carries I, and a perpendicular infinite wire along +y carries 3I as shown. On which line in their plane do their magnetic fields cancel?',
 ['x=y','x=2y','x=3y','3x=y'],3,
 'The two perpendicular-to-plane field magnitudes are μ₀I/(2π|y|) and 3μ₀I/(2π|x|); on the common-sign side their directions oppose and equality gives x=3y.',['q8-perpendicular-wires']),
9:('A loop initially gives field 8√2 T at its centre. Its two semicircles are turned through 90° about their common diameter so their planes are perpendicular, as shown. What is the resultant field magnitude?',
 ['8 T','8√2 T','4 T','8/√2 T'],1,
 'Each semicircle supplies half the initial field, 4√2 T. After folding, their field vectors are perpendicular; the resultant is √2×4√2=8 T.',['q9-rotated-ring']),
10:('Two parallel long wires carrying equal currents out of the page are separated by 2d. Which source graph shows the signed magnetic field along their common transverse line XX′?',
 ['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],2,
 'On the directed line B is proportional to 1/(x+d)+1/(x−d), with poles at x=±d and zero at the midpoint. The second printed graph has the correct signs and asymptotes.',[]),
11:('A steady longitudinal current i is distributed symmetrically in the thin wall of an infinitely long cylindrical pipe. What is the magnetic field at points inside its hollow bore?',
 ['the same nonzero value everywhere','zero everywhere inside','zero only on the axis','different at different inside points'],2,
 'For a symmetric thin cylindrical current shell, a coaxial Amperian circle inside encloses no current, so B=0 in the hollow region.',[]),
13:('Three particles travel through the uniform transverse magnetic field directed into the page, with the tracks shown. Which statement about particles 1 and 3 is correct?',
 ['particle 1 is positive and particle 3 negative','particle 1 negative and particle 3 positive','particle 1 negative and particle 2 neutral','particles 1 and 3 positive, particle 2 neutral'],1,
 'The right-hand rule for q(v×B) shows track 1 curves as a positive charge and track 3 curves the opposite way as a negative charge. The source trajectories are attached.',['q13-tracks'])
}
def main():
 intake=json.loads((D/'pdf-new-physics-intake.json').read_text())
 src=next(x for x in intake['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(x for x in src['sections'] if x['exercise']=='ex3');assert sec['text_layer_key_candidate'][6:13]==KEY and sec['candidate_key_cells']==61
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==419 and idx['chapterCounts']['Physics|Moving Charges and Magnetism']==115 and idx['chapterCounts']['Physics|Magnetism and Matter']==44
 assert set(CARDS)|set(HELD)==set(CODES)==set(range(7,14)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert pdf[21].get_text().count(code)==1,(n,code)
 for name,box in BOXES.items():
  raw=pdf[21].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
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
  assert answer==KEY[n-7] and len(options)==len(set(options))==4 and check
  ident=f'physics-{chapter.lower().replace(" ","-")}-pdf-ex3-q{n:03}';assert ident not in existing_ids
  imgs=[fig(f) for f in figs];optfigs=[[fig('q10-graph-'+letter)] for letter in 'abcd'] if n==10 else [[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-magnetic-effects','section':'ex3','sourcePdf':PDF,'sourcePage':22,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.22 · {CODES[n]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':22,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in options],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED MAGNETIC EFFECTS EXERCISE III PDF P.22 Q7–13; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[22],'printed_key_pdf_page':28,
  'questions':review,'held_source_questions':{str(n):{'pdf_page':22,'publisher_code':CODES[n],
   'printed_key':KEY[n-7],'chapter':'Moving Charges and Magnetism','reason':reason} for n,reason in HELD.items()},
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
 print('LOCALLY PUBLISHED Magnetic Effects Exercise III p.22: six analytical cards, Q12 held, eight source figures; production unverified')
if __name__=='__main__':main()
