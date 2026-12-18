#!/usr/bin/env python3
"""Stage printed Gravitation I Q92–93/Q96–100; hold reused-code Q94/Q95."""
from pathlib import Path
import hashlib,json
import pymupdf
R=Path(__file__).resolve().parents[1];OUT=R/'.cache/new-physics-review/gravitation-ex1-last-page-preview'
PDF='Gravitation - Exercise (1).pdf';BANK='physics-gravitation-allen-pdf-gravitation-ex1z08.json'
NUMBERS=[92,93,96,97,98,99,100];KEYS=[3,2,4,4,3,2,2]
CODES=['GR0094','GR0095','GR0096','GR0097','GR0098','GR0102','GR0107']
FIGS={'physics-gravitation-ex1-q092-energy.png':(92,12,[111,170,219,279]),
      'physics-gravitation-ex1-q097-ellipse.png':(97,12,[405,405,550,486])}
CARDS={
92:('A satellite is orbiting earth at a distance r. Variations of its kinetic energy, potential energy and total energy, is shown in the figure. Of the three curves shown in figure, identify the type of mechanical energy they represent.',[
 '1-Potential, 2-Kinetic, 3-Total','1-Total, 2-Kinetic, 3-Potential','1-Kinetic, 2-Total, 3-Potential','1-Potential, 2-Total, 3-Kinetic']),
93:('The mean distance of mars from sun is 1.5 times that of earth from sun. What is approximately the number of years required by mars to make one revolution about sun ?',[
 '2.35 years','1.85 years','3.65 years','2.75 years']),
96:(r'Two satellites of earth, $S_1$ and $S_2$, are moving in the same orbit. The mass of $S_1$ is four times the mass of $S_2$. Which one of the following statements is true ?',[
 'The kinetic energies of the two satellites are equal',r'The time period of $S_1$ is four times that of $S_2$',
 'The potential energies of earth and satellite in the two cases are equal',r'$S_1$ and $S_2$ are moving with the same speed']),
97:(r'The figure shows elliptical orbit of a planet m about the sun S. The shaded area SCD is twice the shaded area SAB. If $t_1$ is the time for the planet to move from C to D and $t_2$ is the time to move from A to B then :-',[
 r'$t_1=t_2$',r'$t_1<t_2$',r'$t_1=4t_2$',r'$t_1=2t_2$']),
98:('The radii of circular orbits of two satellites A and B of the earth, are 4R and R, respectively. If the speed of satellite A is 3V, then the speed of satellite B will be :-',[
 '3V/2','3V/4','6V','12V']),
99:(r'A planet moving along an elliptical orbit is closest to the sun at a distance $r_1$ and farthest away at a distance of $r_2$. If $v_1$ and $v_2$ are the linear velocities at these points respectively, then the ratio $\frac{v_1}{v_2}$ is:-',[
 r'$(r_1/r_2)^2$',r'$r_2/r_1$',r'$(r_2/r_1)^2$',r'$r_1/r_2$']),
100:(r"If $v_e$ is escape velocity and $v_0$ is orbital velocity of a satellite for orbit close to the earth's surface, then these are related by :",[
 r'$v_e=\sqrt{2v_0}$',r'$v_e=\sqrt{2}v_0$',r'$v_0=\sqrt{2v_e}$',r'$v_0=v_e$']),
}
PROOFS={
'92':'For a circular gravitational orbit K=+GMm/(2r), E=-GMm/(2r), U=-GMm/r: curves 1, 2, 3 respectively.',
'93':'Kepler T_mars/T_earth=(1.5)^(3/2)≈1.84, nearest 1.85 years.',
'96':'At the same orbital radius v=sqrt(GM/r), independent of satellite mass.',
'97':'Equal areas are swept in equal times; twice the area SCD gives t1=2t2.',
'98':'v∝1/sqrt(r); v_B=2v_A=6V.',
'99':'Apsidal angular momentum conservation gives r1v1=r2v2, so v1/v2=r2/r1.',
'100':'Surface escape and circular speeds satisfy v_e=sqrt(2)v_0; option 1 has an invalid dimension under the radical.',
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 source=R/'source-pdfs'/PDF
 src=next(s for s in json.loads((R/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert sha(source.read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 assert [sec['text_layer_key_candidate'][n-1] for n in NUMBERS]==KEYS and list(CARDS)==NUMBERS
 idx=json.loads((R/'data/practice-bank-index.json').read_text())
 assert idx['chapterCounts']['Physics|Gravitation']==123 and BANK not in idx['files'] and not (R/'data'/BANK).exists()
 doc=pymupdf.open(source);assert len(doc)==19
 page12=doc[11].get_text();page13=doc[12].get_text()
 assert all(f'{n}.' in (page13 if n==100 else page12) and code in (page13 if n==100 else page12) for n,code in zip(NUMBERS,CODES))
 assert 'GR0041' in page12 and 'GR0047' in page12
 figs=[];imageout=OUT/'images/pdf-figures';imageout.mkdir(parents=True,exist_ok=True)
 for name,(n,page,clip) in FIGS.items():
  dest=imageout/name;doc[page-1].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(*clip),alpha=False).save(dest)
  raw=dest.read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and len(raw)>5000
  figs.append({'ref':'pdf-figures/'+name,'pdf_page':page,'printed_number':n,'slot':'stem','clip_points':clip,
   'sha256':sha(raw),'visually_compared_with_print':True,'excludes_neighbouring_questions':True})
 qs=[];reviews=[]
 for n,key,code in zip(NUMBERS,KEYS,CODES):
  stem,choices=CARDS[n];assert stem and len(choices)==4 and all(choices)
  page=13 if n==100 else 12
  fig=['pdf-figures/physics-gravitation-ex1-q092-energy.png'] if n==92 else (['pdf-figures/physics-gravitation-ex1-q097-ellipse.png'] if n==97 else [])
  ident=f'physics-gravitation-pdf-ex1-q{n:03}'
  qs.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
   'c':'Gravitation','source':'allen-pdf-gravitation','section':'ex1','sourcePdf':PDF,'sourcePage':page,
   'lockOrder':True,'img':fig,'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.{page} · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':page,'publisher_code':code,'printed_key':key,
   'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in choices],
   'stem_figures':fig,'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True})
 bank={'sourceId':'allen-pdf-gravitation','sourceLabel':'ALLEN PDF · Gravitation (Exercise I partial; held rows excluded)',
 'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Gravitation','subject':'Physics','sourcePdf':PDF,'questions':qs}
 data=OUT/'data';data.mkdir(parents=True,exist_ok=True)
 (data/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Gravitation']=130
 (data/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 held={'ex1':[1,11,12,86,88,94,95],'ex2':[11,25]}
 audit={'status':'UNPUBLISHED GRAVITATION EXERCISE I Q92–93/Q96–100 PREVIEW','source_pdf':PDF,'source_sha256':src['sha256'],
  'pdf_pages_question':[12,13],'pdf_page_printed_key':13,'printed_key_transcription':KEYS,
  'printed_codes_in_question_order':CODES,'held_source_questions':held,'prior_ex1_cards':86,'prior_ex2_cards':28,'prior_ex3_cards':9,
  'bank_file':BANK,'questions':reviews,'figures':figs,
  'special_hold':'Q94/Q95 use publisher codes GR0041/GR0047 that also appear earlier; held until duplicates and their printed keys are reconciled.',
  'scientific_answer_checks':PROOFS,'all_scientific_answers_independently_verified':True,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Gravitation I Q92–93/Q96–100: seven cards, two figures; Q94/Q95 held')
if __name__=='__main__':main()
