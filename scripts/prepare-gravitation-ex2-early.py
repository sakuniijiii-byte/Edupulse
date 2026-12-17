#!/usr/bin/env python3
"""Stage print-read Gravitation Exercise II Q1–13 with nine complete source plots."""
from pathlib import Path
import hashlib,json
import pymupdf
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'.cache/new-physics-review/gravitation-ex2-early-preview'
NAME='Gravitation - Exercise (1).pdf';BANK='physics-gravitation-allen-pdf-gravitation-ex2z00.json'
NUMBERS=list(range(1,11))+[12,13]
KEYS=[3,1,1,1,2,1,2,4,4,3,4,2]
CODES=['GR0109','GR0110','GR0111','GR0112','GR0113','GR0115','GR0116','GR0117','GR0118','GR0120','GR0123','GR0124']
# PDF points: four ordered Q2 graphs, four ordered Q8 graphs, Q13 stem ellipse.
CLIPS={
 'q002-a':(90,247,159,308),'q002-b':(202,247,271,309),
 'q002-c':(90,308,159,374),'q002-d':(202,308,271,374),
 'q008-a':(344,611,414,675),'q008-b':(461,611,530,675),
 'q008-c':(344,678,414,743),'q008-d':(459,678,530,744),
 'q013':(353,71,493,132)}
CARDS={
1:(r'A black hole is an object whose gravitational field is so strong that even light cannot escape from it. To what approximate radius would earth (mass = $5.98\times10^{24}$ kg) have to be compressed to be a black hole ?',
 [r'$10^{-9}$ m',r'$10^{-6}$ m',r'$10^{-2}$ m','100 m']),
2:('Dependence of intensity of gravitational field (E) of earth with distance (r) from centre of earth is correctly represented by :-',['','','','']),
3:(r"Kepler's third law states that square of period of revolution (T) of a planet around the sun, is proportional to third power of average distance r between sun and planet i.e. $T^2=Kr^3$ here K is constant. If the masses of sun and planet are M and m respectively then as per Newton's law of gravitation force of attraction between them is $F=\frac{GMm}{r^2}$, here G is gravitational constant. The relation between G and K is described as :",
 [r'$GMK=4\pi^2$','K = G',r'$K=\frac{1}{G}$',r'$GK=4\pi^2$']),
4:('A satellite S is moving in an elliptical orbit around the earth. The mass of the satellite is very small compared to the mass of the earth. Then,',
 ['the acceleration of S is always directed towards the centre of the earth.','the angular momentum of S about the centre of the earth changes in direction, but its magnitude remains constant.','the total mechanical energy of S varies periodically with time.','the linear momentum of S remains constant in magnitude.']),
5:(r"A remote - sensing satellite of earth revolves in a circular orbit at a height of $0.25\times10^6$ m above the surface of earth. If earth's radius is $6.38\times10^6$ m and $g=9.8\,\mathrm{m/s^2}$, then the orbital speed of the satellite is :",
 ['6.67 km/s','7.76 km/s','8.56 km/s','9.13 km/s']),
6:(r'At what height from the surface of earth the gravitation potential and the value of g are $-5.4\times10^7$ J/kg and $6.0\,\mathrm{m/s^2}$ respectively ? Take the radius of earth as 6400 km :',
 ['2600 km','1600 km','1400 km','2000 km']),
7:(r'The ratio of escape velocity at earth ($v_e$) to the escape velocity at a planet ($v_p$) whose radius and mean density are twice as that of earth is :-',
 ['1 : 2',r'$1:2\sqrt{2}$','1 : 4',r'$1:\sqrt{2}$']),
8:('Starting from the centre of the earth having radius R, the variation of g (acceleration due to gravity) is shown by :-',['','','','']),
9:(r"A satellite of mass m is orbiting the earth (of radius R) at a height h from its surface. The total energy of the satellite in terms of $g_0$, the value of acceleration due to gravity at the earth's surface, is:-",
 [r'$\frac{2mg_0R^2}{R+h}$',r'$-\frac{2mg_0R^2}{R+h}$',r'$\frac{mg_0R^2}{2(R+h)}$',r'$-\frac{mg_0R^2}{2(R+h)}$']),
10:('The acceleration due to gravity at a height 1 km above the earth is the same as at a depth d below the surface of earth. Then :-',
 ['d = 1 km',r'$d=\frac{3}{2}$ km','d = 2 km',r'$d=\frac{1}{2}$ km']),
11:('Two astronauts are floating in gravitational free space after having lost contact with their spaceship. The two will :-',
 ['Move towards each other.','Move away from each other.','Will become stationary','Keep floating at the same distance between them.']),
12:('If the mass of the Sun were ten times smaller and the universal gravitational constant were ten times larger in magnitude, which of the following is not correct ?',
 ['Raindrops will fall faster','Walking on the ground would become more difficult','Time period of a simple pendulum on the Earth would decrease',"'g' on the Earth will not change"]),
13:(r'The kinetic energies of a planet in an elliptical orbit about the Sun, at positions A, B and C are $K_A$, $K_B$ and $K_C$, respectively. AC is the major axis and SB is perpendicular to AC at the position of the Sun S as shown in the figure. Then',
 [r'$K_A<K_B<K_C$',r'$K_A>K_B>K_C$',r'$K_B<K_A<K_C$',r'$K_B>K_A>K_C$']),
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def ref(tag):return 'pdf-figures/physics-gravitation-ex2-'+tag+'.png'
def main():
 src=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==NAME)
 raw=(ROOT/'source-pdfs'/NAME).read_bytes();assert sha(raw)==src['sha256']
 sec=next(s for s in src['sections'] if s['exercise']=='ex2');assert sec['candidate_key_cells']==30 and sec['printed_key_pdf_page']==17
 assert [sec['text_layer_key_candidate'][n-1] for n in NUMBERS]==KEYS and list(CARDS)==list(range(1,14)) and sec['text_layer_key_candidate'][10]==4
 rows=[x for x in json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows'] if x['source_pdf']==NAME and x['exercise']=='ex2']
 assert len(rows)==30
 doc=pymupdf.open(stream=raw,filetype='pdf');assert len(doc)==19
 (OUT/'data').mkdir(parents=True,exist_ok=True);(OUT/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
 figures=[]
 for tag,clip in CLIPS.items():
  n=int(tag[1:4]);page=14 if n in (2,8) else 15;slot='stem' if n==13 else 'option'
  target=OUT/'images'/ref(tag);doc[page-1].get_pixmap(matrix=pymupdf.Matrix(5,5),clip=pymupdf.Rect(*clip),alpha=False).save(target)
  figures.append({'ref':ref(tag),'sha256':sha(target.read_bytes()),'pdf_page':page,'clip_points':list(clip),
   'printed_number':n,'slot':slot,'option_index':None if slot=='stem' else 'abcd'.index(tag[-1]),
   'visually_compared_with_print':True,'excludes_neighbouring_questions':True})
 questions=[];reviews=[]
 for n,key,code in zip(NUMBERS,KEYS,CODES):
  stem,choices=CARDS[n];page=14 if n<=8 else 15
  candidate=next(x for x in rows if x['printed_number_candidate']==n)
  assert candidate['code_pdf_page']==page and candidate['publisher_code_candidate']==code
  assert stem and len(choices)==4 and (n in (2,8) or all(choices))
  imgs=[ref('q013')] if n==13 else []
  options=[[ref(f'q{n:03}-'+x)] for x in 'abcd'] if n in (2,8) else [[],[],[],[]]
  ident=f'physics-gravitation-pdf-ex2-q{n:03}'
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
   'c':'Gravitation','source':'allen-pdf-gravitation','section':'ex2','sourcePdf':NAME,'sourcePage':page,
   'lockOrder':True,'img':imgs,'optionImages':options,
   'note':f'Exercise 2 · Q{n} · PDF p.{page} · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':page,'publisher_code':code,'printed_key':key,
   'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in choices],
   'stem_figures':imgs,'ordered_option_figures':options,'transcribed_from_print':True})
 bank={'sourceId':'allen-pdf-gravitation','sourceLabel':'ALLEN PDF · Gravitation (Exercise II partial; Q25 held)',
 'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':'Gravitation','subject':'Physics','sourcePdf':NAME,'questions':questions}
 (OUT/'data'/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 index=json.loads((ROOT/'data/practice-bank-index.json').read_text())
 assert index['chapterCounts']['Physics|Gravitation']==25 and BANK not in index['files'] and not (ROOT/'data'/BANK).exists()
 index['files']=sorted(index['files']+[BANK]);index['chapterCounts']['Physics|Gravitation']=37
 (OUT/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
 audit={'status':'UNPUBLISHED GRAVITATION EXERCISE II Q1–10/Q12–13 PREVIEW','source_pdf':NAME,'source_sha256':src['sha256'],
  'pdf_pages_question':[14,15],'pdf_page_printed_key':17,'printed_key_transcription':KEYS,
  'printed_codes_in_question_order':CODES,'held_source_questions':{'ex1':list(range(1,101)),'ex2':[11,25]},
  'q11_hold_reason':'Printed key (4) assumes constant separation; with mutual attraction in gravitational free space (1) is possible and no initial conditions are given.',
  'prior_ex2_late_cards':16,'prior_ex3_cards':9,'bank_file':BANK,'questions':reviews,'figures':figures,
  'all_scientific_answers_independently_verified':False,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Gravitation Exercise II Q1–10/Q12–13 with nine plots; Q11/Q25 and Exercise I held')
if __name__=='__main__':main()
