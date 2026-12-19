#!/usr/bin/env python3
"""Stage Q63–71 from the printed Gravitation PDF; never modify live data here."""
from pathlib import Path
import hashlib,json
import pymupdf
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'.cache/new-physics-review/gravitation-ex1-planetary-preview'
PDF='Gravitation - Exercise (1).pdf';BANK='physics-gravitation-allen-pdf-gravitation-ex1z05.json'
NUMBERS=list(range(63,72));KEYS=[1,3,2,1,3,1,3,4,3];CODES=[f'GR{n-1:04}' for n in NUMBERS]
FIGURES={'physics-gravitation-ex1-q063-ellipse.png':(63,[103,115,231,223]),
         'physics-gravitation-ex1-q064-energy.png':(64,[103,315,258,418])}
CARDS={
63:('In adjoining figure earth goes around the sun in elliptical orbit. On which point the orbital speed is maximum :',['On A','On B','On C','On D']),
64:('Potential energy and kinetic energy of a two particle system under imaginary force field are shown by curves KE and PE respectively in figure. This system is bound at :',['only point A','only point D','only point A, B, and C','All points A, B, C and D']),
65:("A satellite of earth of mass 'm' is taken from orbital radius 2R to 3R, then minimum work done is :-",[r'$\frac{GMm}{6R}$',r'$\frac{GMm}{12R}$',r'$\frac{GMm}{24R}$',r'$\frac{GMm}{3R}$']),
66:(r'If a graph is plotted between $T^2$ and $r^3$ for a planet then its slope will be :-',[r'$\frac{4\pi^2}{GM}$',r'$\frac{GM}{4\pi^2}$',r'$4\pi GM$','Zero']),
67:(r'A planet is revolving round the sun. Its distance from the sun at Apogee is $r_A$ and that at Perigee is $r_p$. The mass of planet and sun is m and M respectively. $v_A$ and $v_p$ is the velocity of planet at Apogee and Perigee respectively and T is the time period of revolution of planet round the sun. (a) $T^2=\frac{\pi^2}{2Gm}(r_A+r_p)^2$ (b) $T^2=\frac{\pi^2}{2GM}(r_A+r_p)^3$ (c) $v_A r_A=v_p r_p$ (d) $v_A<v_p,\ r_A>r_p$',['a, b, c','a, b, d','b, c, d','all']),
68:('A satellite launching station should be :',['near the equatorial region','near the polar region','on the polar axis','all locations are eqaully good']),
69:("A space shuttle is launched in a circular orbit near the earth's surface. The additional velocity be given to the space - shuttle to get free from the influence of gravitational force, will be :",['1.52 km/s','2.75 km/s','3.28 km/s','5.18 km/s']),
70:('A satellite is moving in a circular orbit around earth with a speed v. If its mass is m, then its total energy will be :',[r'$\frac{3}{4}mv^2$',r'$mv^2$',r'$\frac{1}{2}mv^2$',r'$-\frac{1}{2}mv^2$']),
71:("If the length of the day is T, the height of that TV satellite above the earth's surface which always appears stationary from earth, will be :",[r'$h=\left[\frac{4\pi^2GM}{T^2}\right]^{1/3}$',r'$h=\left[\frac{4\pi^2GM}{T^2}\right]^{1/2}-R$',r'$h=\left[\frac{GMT^2}{4\pi^2}\right]^{1/3}-R$',r'$h=\left[\frac{GMT^2}{4\pi^2}\right]^{1/3}+R$']),
}
PROOFS={
 '63':'A is nearest the sun at the focus; speed is greatest at perihelion (vis-viva/angular momentum).',
 '64':'From the plotted zero line, KE + PE is negative at A, B and C and positive at D; negative total energy is bound.',
 '65':'Circular orbital energy rises from -GMm/(4R) to -GMm/(6R): work GMm/(12R).',
 '66':'Kepler third law T²=(4π²/GM)r³, so the slope is 4π²/(GM).',
 '67':'For a=(r_A+r_p)/2, Kepler gives (b); angular momentum at apsides gives (c), and perihelion speed gives (d). Claim (a) has incorrect mass and power.',
 '68':'Eastward equatorial launch gains the greatest rotational velocity from Earth.',
 '69':'Additional speed from low orbit is (sqrt(2)-1)sqrt(gR), about 3.28 km/s.',
 '70':'Circular orbital potential energy is -mv² and kinetic is mv²/2; total is -mv²/2.',
 '71':'Equate GM/r² to 4π²r/T²; h=(GMT²/4π²)^(1/3)-R.',
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 source=ROOT/'source-pdfs'/PDF
 src=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert sha(source.read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 assert sec['candidate_key_cells']==100 and sec['printed_key_pdf_page']==13
 assert [sec['text_layer_key_candidate'][n-1] for n in NUMBERS]==KEYS and list(CARDS)==NUMBERS
 idx=json.loads((ROOT/'data/practice-bank-index.json').read_text())
 assert idx['chapterCounts']['Physics|Gravitation']==96 and BANK not in idx['files'] and not (ROOT/'data'/BANK).exists()
 doc=pymupdf.open(source);assert len(doc)==19
 text=doc[8].get_text();keytext=doc[12].get_text()
 assert all(f'{n}.' in text and code in text for n,code in zip(NUMBERS,CODES))
 assert 'EXERCISE-I (Conceptual Questions)' in keytext
 imageout=OUT/'images/pdf-figures';imageout.mkdir(parents=True,exist_ok=True)
 figures=[]
 for name,(n,clip) in FIGURES.items():
  dest=imageout/name;doc[8].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(*clip),alpha=False).save(dest)
  raw=dest.read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and len(raw)>5000
  figures.append({'ref':'pdf-figures/'+name,'pdf_page':9,'printed_number':n,'slot':'stem','clip_points':clip,
   'sha256':sha(raw),'visually_compared_with_print':True,'excludes_neighbouring_questions':True})
 qs=[];reviews=[]
 for n,key,code in zip(NUMBERS,KEYS,CODES):
  stem,choices=CARDS[n];assert stem and len(choices)==4 and all(choices)
  fig=['pdf-figures/physics-gravitation-ex1-q063-ellipse.png'] if n==63 else (['pdf-figures/physics-gravitation-ex1-q064-energy.png'] if n==64 else [])
  ident=f'physics-gravitation-pdf-ex1-q{n:03}'
  qs.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
   'c':'Gravitation','source':'allen-pdf-gravitation','section':'ex1','sourcePdf':PDF,'sourcePage':9,
   'lockOrder':True,'img':fig,'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.9 · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':9,'publisher_code':code,'printed_key':key,
   'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in choices],
   'stem_figures':fig,'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True})
 bank={'sourceId':'allen-pdf-gravitation','sourceLabel':'ALLEN PDF · Gravitation (Exercise I partial; held rows excluded)',
 'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Gravitation','subject':'Physics','sourcePdf':PDF,'questions':qs}
 dataout=OUT/'data';dataout.mkdir(parents=True,exist_ok=True)
 (dataout/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Gravitation']=105
 (dataout/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 audit={'status':'UNPUBLISHED GRAVITATION EXERCISE I Q63–71 PREVIEW','source_pdf':PDF,'source_sha256':src['sha256'],
  'pdf_pages_question':[9],'pdf_page_printed_key':13,'printed_key_transcription':KEYS,
  'printed_codes_in_question_order':CODES,'held_source_questions':{'ex1':[1,11,12]+list(range(72,101)),'ex2':[11,25]},
  'prior_ex1_cards':59,'prior_ex2_cards':28,'prior_ex3_cards':9,'bank_file':BANK,'questions':reviews,'figures':figures,
  'scientific_answer_checks':PROOFS,'all_scientific_answers_independently_verified':True,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Gravitation I Q63–71: nine cards, two complete figures; Q1/Q11–12/Q72–100 held')
if __name__=='__main__':main()
