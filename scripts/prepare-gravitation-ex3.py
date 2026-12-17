#!/usr/bin/env python3
"""Stage printed Gravitation Exercise III in an ignored Practice overlay."""
from pathlib import Path
import hashlib,json
import pymupdf
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.cache/new-physics-review/gravitation-ex3-preview'
NAME='Gravitation - Exercise (1).pdf';BANK='physics-gravitation-allen-pdf-gravitation-ex3.json'
KEYS=[1,4,4,4,4,4,1,1,2]
CODES=['GR0129','GR0130','GR0132','GR0133','GR0134','GR0135','GR0136','GR0137','GR0099']
REF='pdf-figures/physics-gravitation-ex3-q007.png';CLIP=(369,552,487,638)
CARDS={
 1:("Masses and radii of earth and moon are M₁, M₂ and R₁, R₂ respectively. The distance between their centre is 'd'. The minimum velocity given to mass 'M' from the mid point of line joining their centre so that it will escape :",[
 r'$\sqrt{\frac{4G(M_1+M_2)}{d}}$',r'$\sqrt{\frac{4G}{d}\frac{M_1M_2}{M_1+M_2}}$',
 r'$\sqrt{\frac{2G}{d}\left(\frac{M_1+M_2}{M_1M_2}\right)}$',r'$\sqrt{\frac{2G}{d}(M_1+M_2)}$']),
 2:('If R is the average radius of earth, ω is its angular velocity about its axis and g is the gravitational acceleration on the surface of earth then the cube of the radius of orbit of a geostationary satellite will be equal to :-',[
 r'$\frac{R^2g}{\omega}$',r'$\frac{R^2\omega^2}{g}$',r'$\frac{Rg}{\omega^2}$',r'$\frac{R^2g}{\omega^2}$']),
 3:(r'A planet revolves around the sun in an elliptical orbit. If $v_p$ and $v_a$ are the velocities of the planet at the perigee and apogee respectively, then the eccentricity of the elliptical orbit is given by :',[
 r'$\frac{v_p}{v_a}$',r'$\frac{v_a-v_p}{v_a+v_p}$',r'$\frac{v_p+v_a}{v_p-v_a}$',r'$\frac{v_p-v_a}{v_p+v_a}$']),
 4:('Two solid spherical planets of equal radii R having masses 4M and 9M their centre are separated by a distance 6R. A projectile of mass m is sent from the planet of mass 4 M towards the heavier planet. What is the distance r of the point from the lighter planet where the gravitational force on the projectile is zero ?',
 ['1.4 R','1.8 R','1.5 R','2.4 R']),
 5:('Read the following statements : S₁ : An object shall weigh more at pole than at equator when weighed by using a physical balance. S₂ : It shall weigh the same at pole and equator when weighed by using a physical balance. S₃ : It shall weigh the same at pole and equator when weighed by using a spring balance. S₄ : It shall weigh more at the pole than at equator when weighed using a spring balance. Which of the above statements is /are correct ?',
 ['S₁ and S₂','S₁ and S₄','S₂ and S₃','S₂ and S₄']),
 6:(r'A small planet is revolving around a very massive star in a circular orbit of radius R with a period of revolution T. If the gravitational force between the planet and the star were proportional to $R^{-5/2}$, then T would be proportional to',
 [r'$R^{3/2}$',r'$R^{3/5}$',r'$R^{7/2}$',r'$R^{7/4}$']),
 7:(r'Consider a satellite orbiting the earth as shown in the figure below. Let $\vec L_a$ and $\vec L_p$ represent the angular momentum of the satellite about the earth when at aphelion and perihelion respectively. Consider the following relations. (i) $\vec L_a=\vec L_p$ (ii) $\vec L_a=-\vec L_p$ (iii) $\vec r_a\times\vec L_a=\vec r_p\times\vec L_p$. Which of the above relations is/are true ?',
 ['(i) only','(ii) only','(iii) only','(i) and (iii)']),
 8:("A particle falls on earth : (i) from infinity, (ii) from a height 10 times the radius of earth. The ratio of the velocities gained on reaching at the earth's surface is :",
 [r'$\sqrt{11}:\sqrt{10}$',r'$\sqrt{10}:\sqrt{11}$','10 : 11','11 : 10']),
 9:('A particle of mass M is situated at the centre of a spherical shell of same mass and radius a. The gravitational potential at a point situated at a/2 distance from the centre, will be :-',
 [r'$-\frac{4GM}{a}$',r'$-\frac{3GM}{a}$',r'$-\frac{2GM}{a}$',r'$-\frac{GM}{a}$']),
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==NAME)
 raw=(ROOT/'source-pdfs'/NAME).read_bytes();assert sha(raw)==src['sha256']
 doc=pymupdf.open(stream=raw,filetype='pdf');assert len(doc)==19
 section=next(x for x in src['sections'] if x['exercise']=='ex3')
 assert section['candidate_key_cells']==9 and section['text_layer_key_candidate']==KEYS and section['printed_key_pdf_page']==19
 rows=[r for r in json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows'] if r['source_pdf']==NAME and r['exercise']=='ex3']
 assert len(rows)==9 and [(r['printed_number_candidate'],r['code_pdf_page'],r['publisher_code_candidate']) for r in rows]==[
  (n,18 if n<=7 else 19,code) for n,code in enumerate(CODES,1)]
 (OUT/'data').mkdir(parents=True,exist_ok=True);(OUT/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
 target=OUT/'images'/REF;doc[17].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(*CLIP),alpha=False).save(target)
 figure={'ref':REF,'sha256':sha(target.read_bytes()),'pdf_page':18,'clip_points':list(CLIP),
  'printed_number':7,'slot':'stem','visually_compared_with_print':True,'excludes_neighbouring_options':True}
 entries=[];review=[]
 for n,(key,code,row) in enumerate(zip(KEYS,CODES,rows),1):
  stem,choices=CARDS[n];assert stem and len(choices)==4 and all(choices)
  page=18 if n<=7 else 19;ref=[REF] if n==7 else []
  ident=f'physics-gravitation-pdf-ex3-q{n:03}'
  entries.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
    'c':'Gravitation','source':'allen-pdf-gravitation','section':'ex3','sourcePdf':NAME,'sourcePage':page,
    'lockOrder':True,'img':ref,'optionImages':[[],[],[],[]],
    'note':f'Exercise 3 · Q{n} · PDF p.{page} · {code}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':page,'publisher_code':code,'printed_key':key,
    'source_fragment_sha256':sha(row['raw_text_layer_candidate'].encode()),'stem_sha256':sha(stem.encode()),
    'ordered_choice_sha256':[sha(x.encode()) for x in choices],'stem_figures':ref,
    'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True,
    'nonsequential_code_retained':n==9})
 bank={'sourceId':'allen-pdf-gravitation','sourceLabel':'ALLEN PDF · Gravitation (Exercise III reviewed; Exercises I/II held)',
  'exercise':'ex3','exerciseLabel':'Exercise 3','chapter':'Gravitation','subject':'Physics',
  'sourcePdf':NAME,'questions':entries}
 (OUT/'data'/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 held={'ex1':list(range(1,101)),'ex2':list(range(1,31))}
 audit={'status':'UNPUBLISHED GRAVITATION EXERCISE III PREVIEW','source_pdf':NAME,'source_sha256':src['sha256'],
  'pdf_pages_question':[18,19],'pdf_page_printed_key':19,'printed_key_transcription':KEYS,
  'printed_publisher_codes':CODES,'nonsequential_code_note':'Q9 prints GR0099, not sequential GR0138',
  'held_source_questions':held,'bank_file':BANK,'questions':review,'figures':[figure],
  'all_scientific_answers_independently_verified':False,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 index=json.loads((ROOT/'data/practice-bank-index.json').read_text());assert index['chapterCounts']['Physics|Gravitation'] in (0,9)
 if index['chapterCounts']['Physics|Gravitation']==9:
  assert BANK in index['files'] and (ROOT/'data'/BANK).read_bytes()==(OUT/'data'/BANK).read_bytes();index['files'].remove(BANK)
 else:assert BANK not in index['files']
 index['files']=sorted(index['files']+[BANK]);index['chapterCounts']['Physics|Gravitation']=9
 (OUT/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
 print('UNPUBLISHED Gravitation Exercise III: nine cards, printed keys and complete ellipse; Exercises I/II held')
if __name__=='__main__':main()
