#!/usr/bin/env python3
"""Stage PDF-checked Gravitation Exercise I Q36–52 with complete printed graph crops."""
from pathlib import Path
import hashlib, json
import pymupdf

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.cache/new-physics-review/gravitation-ex1-potential-preview'
PDF='Gravitation - Exercise (1).pdf'
BANK='physics-gravitation-allen-pdf-gravitation-ex1z03.json'
NUMBERS=list(range(36,53))
KEYS=[4,1,4,3,1,3,1,1,2,4,1,4,4,3,4,1,4]
CODES=['GR0100','GR0105','GR0036','GR0037','GR0038','GR0039','GR0040','GR0042','GR0043','GR0044','GR0045','GR0046','GR0048','GR0101','GR0049','GR0050','GR0051']
# (PDF page, clip in original PDF points, printed number, role, choice index)
FIGURES={
 'physics-gravitation-ex1-q036-graphs.png':(6,[74,144,280,296],36,'stem',None),
 'physics-gravitation-ex1-q039-option1.png':(6,[89,660,201,721],39,'option',0),
 'physics-gravitation-ex1-q039-option2.png':(6,[89,719,201,780],39,'option',1),
 'physics-gravitation-ex1-q039-option3.png':(6,[345,73,456,137],39,'option',2),
 'physics-gravitation-ex1-q039-option4.png':(6,[345,139,456,202],39,'option',3),
}
CARDS={
 36:("The dependence of acceleration due to gravity 'g' on the distance 'r' from the centre of the earth, assumed to be a sphere of radius R of uniform density, is as shown in figure below :- The correct figure is :-",['(a)','(b)','(c)','(d)']),
 37:('The height at which the weight of a body becomes 1/16ᵗʰ, its weight on the surface of earth (radius R), is :-',['3R','4R','5R','15R']),
 38:('Two different masses are dropped from same heights. When these just strike the ground, the following is same :',['kinetic energy','potential energy','linear momentum','acceleration']),
 39:('Which of the following curve expresses the variation of gravitational potential with distance for a hollow sphere of radius R :',['','','','']),
 40:('Gravitational potential difference between surface of a planet and a point situated at a height of 20m above its surface is 2 J/kg. If gravitational field is uniform, then the work done in taking a 5kg body upto height 4 meter above surface will be :',['2 J','20 J','40 J','10 J']),
 41:(r'If $M_e$ is the mass of earth and $M_m$ is the mass of moon ($M_e=81M_m$). The potential energy of an object of mass m situated at a distance R from the centre of earth and r from the centre of moon, will be :-',
     [r'$-GmM_m\left(\frac{R}{81}+r\right)$',r'$-GmM_e\left(\frac{81}{r}+\frac{1}{R}\right)$',r'$-GmM_m\left(\frac{81}{R}+\frac{1}{r}\right)$',r'$GmM_m\left(\frac{81}{r}-\frac{1}{R}\right)$']),
 42:('The gravitational potential energy is maximum at:',['infinity',"the earth’s surface",'The centre of the earth','Twice the radius of the earth']),
 43:("A body attains a height equal to the radius of the earth when projected from earth’ surface. The velocity of the body with which it was projected is :",
     [r'$\sqrt{\frac{GM}{R}}$',r'$\sqrt{\frac{2GM}{R}}$',r'$\sqrt{\frac{5GM}{4R}}$',r'$\sqrt{\frac{3GM}{R}}$']),
 44:('The gravitational potential energy of a body at a distance r from the center of the earth is U. The force at that point is :',[r'$\frac{U}{r^2}$',r'$\frac{U}{r}$','Ur',r'$Ur^2$']),
 45:('A particle falls from infinity to the earth. Its velocity on reaching the earth surface is :',['2Rg','Rg',r'$\sqrt{Rg}$',r'$\sqrt{2Rg}$']),
 46:('A projectile of mass m is thrown vertically up with an initial velocity v from the surface of earth (mass of earth = M). If it comes to rest at a height h, the change in its potential energy is',
     ['GMmh/R(R + h)','GMmh²/R(R + h)²','GMmhR/R(R + h)','GMm/hR(R+h)']),
 47:('Two small and heavy spheres, each of mass M, are placed a distance r apart on a horizontal surface. The gravitational potential at the mid-point on the line joining the centre of the spheres is :-',
     ['Zero',r'$-\frac{GM}{r}$',r'$-\frac{2GM}{r}$',r'$-\frac{4GM}{r}$']),
 48:(r'A particle of mass m is moving in a horizontal circle of radius R under a centripetal force equal to $-\frac{A}{r^2}$ (A = constant). The total energy of the particle is :- (Potential energy at very large distance is zero)',
     [r'$\frac{A}{R}$',r'$-\frac{A}{R}$',r'$\frac{A}{2R}$',r'$-\frac{A}{2R}$']),
 49:(r'The additional kinetic energy to be provided to a satellite of mass m revolving around a planet of mass M, to transfer it from a circular orbit of radius $R_1$ to another of radius $R_2$ ($R_2>R_1$) is :-',
     [r'$GMm\left(\frac{1}{R_1}-\frac{1}{R_2}\right)$',r'$2GMm\left(\frac{1}{R_1}-\frac{1}{R_2}\right)$',r'$\frac{1}{2}GMm\left(\frac{1}{R_1}-\frac{1}{R_2}\right)$',r'$GMm\left(\frac{1}{R_1^2}-\frac{1}{R_2^2}\right)$']),
 50:('Potential energy of a 3kg body at the surface of a planet is −54J, then escape velocity will be:',['18 m/s','162 m/s','36 m/s','6 m/s']),
 51:('Escape velocity of a 1kg body on a planet is 100 m/s. Potential energy of body at that planet is:',['−5000J','−1000J','−2400J','−10000J']),
 52:('The ratio of radii of two satellites is p and the ratio of their acceleration due to gravity is q. The ratio of their escape velocities will be :',
     [r'$\left(\frac{q}{p}\right)^{1/2}$',r'$\left(\frac{p}{q}\right)^{1/2}$','pq',r'$\sqrt{pq}$']),
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 source=ROOT/'source-pdfs'/PDF
 src=next(x for x in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 assert sha(source.read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 assert sec['candidate_key_cells']==100 and sec['printed_key_pdf_page']==13
 assert [sec['text_layer_key_candidate'][n-1] for n in NUMBERS]==KEYS and list(CARDS)==NUMBERS
 rows=[x for x in json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows'] if x['source_pdf']==PDF and x['exercise']=='ex1']
 assert len(rows)==100
 imgout=OUT/'images/pdf-figures';imgout.mkdir(parents=True,exist_ok=True)
 doc=pymupdf.open(source);assert len(doc)==19
 figures=[]
 for name,(page,clip,number,slot,idx) in FIGURES.items():
  assert page==6 and (number,slot) in ((36,'stem'),(39,'option'))
  if slot=='option':assert idx in range(4)
  dest=imgout/name
  doc[page-1].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(*clip),alpha=False).save(dest)
  raw=dest.read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and len(raw)>4500
  figures.append({'ref':'pdf-figures/'+name,'pdf_page':page,'printed_number':number,
                  'slot':slot,'option_index':idx,'clip_points':clip,'sha256':sha(raw),
                  'visually_compared_with_print':True,'excludes_neighbouring_questions':True})
 qs=[];reviews=[]
 for n,key,code in zip(NUMBERS,KEYS,CODES):
  page=6 if n<=42 else 7
  candidate=next(x for x in rows if x['printed_number_candidate']==n and x['publisher_code_candidate']==code)
  assert candidate['code_pdf_page']==page
  stem,choices=CARDS[n];assert stem and len(choices)==4 and all(choices) if n!=39 else stem and len(choices)==4 and all(x=='' for x in choices)
  stem_figs=['pdf-figures/physics-gravitation-ex1-q036-graphs.png'] if n==36 else []
  opt_figs=[[f'pdf-figures/physics-gravitation-ex1-q039-option{i}.png'] for i in range(1,5)] if n==39 else [[],[],[],[]]
  ident=f'physics-gravitation-pdf-ex1-q{n:03}'
  qs.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
   'c':'Gravitation','source':'allen-pdf-gravitation','section':'ex1','sourcePdf':PDF,'sourcePage':page,
   'lockOrder':True,'img':stem_figs,'optionImages':opt_figs,
   'note':f'Exercise 1 · Q{n} · PDF p.{page} · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':page,'publisher_code':code,'printed_key':key,
   'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in choices],
   'stem_figures':stem_figs,'ordered_option_figures':opt_figs,'transcribed_from_print':True})
 assert len({q['id'] for q in qs})==17
 bank={'sourceId':'allen-pdf-gravitation','sourceLabel':'ALLEN PDF · Gravitation (Exercise I partial; held rows excluded)',
 'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Gravitation','subject':'Physics','sourcePdf':PDF,'questions':qs}
 dataout=OUT/'data';dataout.mkdir(parents=True,exist_ok=True)
 (dataout/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 idx=json.loads((ROOT/'data/practice-bank-index.json').read_text())
 assert idx['chapterCounts']['Physics|Gravitation']==69 and BANK not in idx['files'] and not (ROOT/'data'/BANK).exists()
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Gravitation']=86
 (dataout/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 audit={'status':'UNPUBLISHED GRAVITATION EXERCISE I Q36–52 PREVIEW','source_pdf':PDF,'source_sha256':src['sha256'],
  'pdf_pages_question':[6,7],'pdf_page_printed_key':13,'printed_key_transcription':KEYS,
  'printed_codes_in_question_order':CODES,'held_source_questions':{'ex1':[1,11,12]+list(range(53,101)),'ex2':[11,25]},
  'prior_ex1_cards':32,'prior_ex2_cards':28,'prior_ex3_cards':9,'bank_file':BANK,'questions':reviews,'figures':figures,
  'all_scientific_answers_independently_verified':False,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Gravitation I Q36–52: 17 cards, five complete chart crops; Q1/Q11–12/Q53–100 held')
if __name__=='__main__':main()
