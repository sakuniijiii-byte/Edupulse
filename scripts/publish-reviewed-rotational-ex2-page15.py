#!/usr/bin/env python3
"""One-shot rendered-print review: Rotational Motion Exercise II PDF p.15 (Q26–33)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'; CH='Rotational Motion'
PDF='Rotational Motion - Exercise (1).pdf'; PREFIX='physics-rotational-motion-allen-pdf-rotational-ex2z04'
BANK=PREFIX+'.json'; REVIEW='pdf-rotational-ex2-page15-source-review.json'; MANIFEST='pdf-rotational-ex2-page15-chapter-manifest.json'
KEY=[4,1,3,1,1,1,3,3]; CODES=[f'RT{n:04}' for n in range(181,189)]
BOXES={
 'q26-rod-wedge-masses':(83,213,250,284),
 'q29-square-frame-diagonal':(387,141,493,233),
}
HELD={32:'The source says only two spheres with the same mass and radii 1:2. Without specifying both as the same kind of sphere or their internal mass distributions, diameter-axis moments need not scale only as R²; the keyed 1:4 assumes the same construction. Hold missing construction.'}
CARDS={
26:('A uniform 2 m, 0.5 kg rod is supported at its 40 cm mark. A 2 kg mass hangs at 20 cm and an unknown mass hangs at 160 cm. What mass balances the rod?',
 ['1/2 kg','1/3 kg','1/6 kg','1/12 kg'],
 'About the 40 cm support: the left 2 kg is 0.20 m away; rod weight acts 0.60 m right; unknown mass is 1.20 m right. Divide by g: 2(0.20)=0.5(0.60)+m(1.20), so m=1/12 kg. Original setup attached.'),
27:('A thin circular ring of mass M and radius R has a 90° arc removed. What is the remaining inertia about its original central normal axis as a multiple of MR²?',
 ['3/4','7/8','1/4','1/8'],
 'All ring elements lie at radius R. Removing one quarter of its uniform mass leaves 3M/4 and I=(3M/4)R².'),
28:('A person spins on a stool holding two equal loads with outstretched arms, then draws them in. Which statements hold: I linear momentum conserved, II angular momentum conserved, III angular speed increases, IV kinetic energy decreases?',
 ['I and II','I, II and III','II and III','III and IV'],
 'With negligible external axle torque, L is conserved. Decreasing I increases ω; internal work raises rotational energy rather than decreasing it. The stool/person system need not conserve linear momentum due to axle reaction.'),
29:('Four identical rods each of mass M and length L form the square frame shown. What is its moment of inertia about the in-plane diagonal through the centre?',
 ['2ML²/3','4ML²/3','5ML²/3','10ML²/3'],
 'Each rod about the square normal centre axis contributes ML²/12+M(L/2)²=ML²/3, totaling 4ML²/3. In-plane diagonals are equivalent perpendicular axes, each half the normal moment: 2ML²/3. Original diagonal attached.'),
30:('A flywheel changes uniformly from 1200 rpm to 3120 rpm in 16 s. What is its angular acceleration?',
 ['4π rad/s²','12π rad/s²','104π rad/s²','2π rad/s²'],
 'The speeds are 40π and 104π rad/s. Difference 64π over 16 s gives α=4π rad/s².'),
31:('What is the ratio of a uniform thin disc’s radius of gyration about its central normal axis to that about a diameter?',
 ['√2:1','4:1','1:√2','2:1'],
 'The normal and diameter moments are MR²/2 and MR²/4, so gyration radii are R/√2 and R/2; ratio √2:1.'),
33:('A string wound on a wheel of inertia 0.10 kg·m² and radius 0.10 m is pulled by 10 N. From rest, what angular speed does the wheel reach after 2 s?',
 ['80 rad/s','10 rad/s','20 rad/s','40 rad/s'],
 'Tangential torque τ=FR=1 N·m gives α=τ/I=10 rad/s². From rest after 2 s, ω=20 rad/s.'),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(s): return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes()); assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][25:33]==KEY and sec['candidate_key_cells']==36 and sec['printed_key_pdf_page']==16
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==479 and idx['chapterCounts']['Physics|'+CH]==127
 assert set(CARDS)|set(HELD)==set(range(26,34)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[14];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-rotational-motion-ex2-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-26];ident=f'physics-rotational-motion-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-rotational-motion','section':'ex2','sourcePdf':PDF,'sourcePage':15,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.15 · {CODES[n-26]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':15,'publisher_code':CODES[n-26],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-rotational-motion','sourceLabel':'ALLEN PDF · Rotational Motion (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED ROTATIONAL MOTION EXERCISE II PDF P.15; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[15],'printed_key_pdf_page':16,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':15,'publisher_code':CODES[n-26],'printed_key':KEY[n-26],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Rotational Motion Exercise II p.15: seven reviewed cards, one construction hold and two source diagrams; production unverified')
if __name__=='__main__':main()
