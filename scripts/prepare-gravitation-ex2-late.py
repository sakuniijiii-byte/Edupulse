#!/usr/bin/env python3
"""Stage only source-read Gravitation Exercise II Q14–24/Q26–30; Q25 held."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.cache/new-physics-review/gravitation-ex2-late-preview';NAME='Gravitation - Exercise (1).pdf'
BANK='physics-gravitation-allen-pdf-gravitation-ex2z01.json'
# Keys independently read in printed p.17 grid. Q25 is held despite its grid key.
KEYS={14:4,15:3,16:1,17:2,18:3,19:2,20:4,21:4,22:2,23:1,24:3,26:3,27:2,28:1,29:4,30:3}
CODES={14:'GR0159',15:'GR0160',16:'GR0161',17:'GR0162',18:'GR0163',19:'GR0164',20:'GR0165',21:'GR0166',22:'GR0167',23:'GR0168',24:'GR0169',26:'GR0171',27:'GR0172',28:'GR0173',29:'GR0174',30:'GR0175'}
PAGES={n:15 if n<=17 else 16 if n<=27 else 17 for n in KEYS}
CARDS={
14:('A body weighs 200 N on the surface of the earth. How much will it weigh half way down to the centre of the earth ?', ['150 N','200 N','250 N','100 N']),
15:('The work done to raise a mass m from the surface of the earth to a height h, which is equal to the radius of the earth, is :',
 ['mgR','2 mgR',r'$\frac{1}{2}mgR$',r'$\frac{3}{2}mgR$']),
16:('The time period of a geostationary satellite is 24 h, at a height 6Rₑ (Rₑ is radius of earth) from surface of earth. The time period of another satellite whose height is 2.5 Rₑ from surface will be,',
 [r'$6\sqrt{2}\,\mathrm{h}$',r'$12\sqrt{2}\,\mathrm{h}$',r'$\frac{24}{2.5}\,\mathrm{h}$',r'$\frac{12}{2.5}\,\mathrm{h}$']),
17:('Assuming that the gravitational potential energy of an object at infinity is zero, the change in potential energy (final – initial) of an object of mass m, when taken to a height h from the surface of earth (of radius R), is given by,',
 [r'$-\frac{GMm}{R+h}$',r'$\frac{GMmh}{R(R+h)}$','mgh',r'$\frac{GMm}{R+h}$']),
18:('A body weighs 72 N on the surface of the earth. What is the gravitational force on it, at a height equal to half the radius of the earth?',
 ['24 N','48 N','32 N','30 N']),
19:('What is the depth at which the value of acceleration due to gravity becomes 1/n times the value that at the surface of earth? (radius of earth = R)',
 [r'$\frac{R}{n^2}$',r'$\frac{R(n-1)}{n}$',r'$\frac{Rn}{n-1}$',r'$\frac{R}{n}$']),
20:("The escape velocity from the Earth's surface is υ. The escape velocity from the surface of another planet having a radius, four times that of Earth and same mass density is:",
 ['υ','2 υ','3 υ','4 υ']),
21:("A particle of mass 'm' is projected with a velocity υ = kVₑ (k < 1) from the surface of the earth. (Vₑ = escape velocity) The maximum height above the surface reached by the particle is :",
 [r'$R\left(\frac{k}{1-k}\right)^2$',r'$R\left(\frac{k}{1+k}\right)^2$',r'$\frac{R^2k}{1+k}$',r'$\frac{Rk^2}{1-k^2}$']),
22:('Orbital velocity of an artificial satellite depends upon I. Mass of the earth II. Mass of the satellite III. Radius of the earth',
 ['I, II','I, III','II, III','I, II, III']),
23:('A body of mass 60 g experiences a gravitational force of 3.0 N, when placed at a particular point. The magnitude of the gravitational field intensity at that point is:',
 ['50 N/kg','20 N/kg','180 N/kg','0.05 N/kg']),
24:('Assuming the earth to be a sphere of uniform density, its acceleration due to gravity acting on a body:',
 ['increases with increasing depth','is independent of the mass of the earth','is independent of the mass of the body','increases with increasing altitude']),
26:(r'In a gravitational field, the gravitational potential is given by, $V=-\frac{K}{x}$ (J/kg). The gravitational field intensity at point (2, 0, 3) m is:',
 [r'$+\frac{K}{2}$',r'$-\frac{K}{2}$',r'$-\frac{K}{4}$',r'$+\frac{K}{4}$']),
27:(r'Two bodies of mass $m$ and $9m$ are placed at a distance $R$. The gravitational potential on the line joining the bodies where the gravitational field equals zero, will be ($G$ = gravitational constant) :',
 [r'$-\frac{12Gm}{R}$',r'$-\frac{16Gm}{R}$',r'$-\frac{20Gm}{R}$',r'$-\frac{8Gm}{R}$']),
28:(r'A satellite is orbiting just above the surface of the earth with period $T$. If $d$ is the density of the earth and $G$ is the universal constant of gravitation, the quantity $\frac{3\pi}{Gd}$ represents :',
 [r'$T^2$',r'$T^3$',r'$\sqrt{T}$',r'$T$']),
29:(r'The escape velocity of a body on the earth surface is 11.2 km/s. If the same body is projected upward with velocity 22.4 km/s, the velocity of this body at infinite distance from the centre of the earth will be:',
 [r'$11.2\sqrt{2}\,\mathrm{km/s}$','Zero','11.2 km/s',r'$11.2\sqrt{3}\,\mathrm{km/s}$']),
30:(r'If R is the radius of the earth and g is the acceleration due to gravity on the earth surface. Then the mean density of the earth will be :',
 [r'$\frac{\pi RG}{12g}$',r'$\frac{3\pi R}{4gG}$',r'$\frac{3g}{4\pi RG}$',r'$\frac{4\pi G}{3gR}$']),
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==NAME)
 assert sha((ROOT/'source-pdfs'/NAME).read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex2');assert sec['candidate_key_cells']==30 and sec['printed_key_pdf_page']==17
 assert [sec['text_layer_key_candidate'][n-1] for n in KEYS]==list(KEYS.values())
 assert sec['text_layer_key_candidate'][24]==3 # held Q25: printed key ≠ first collinearity time
 assert list(KEYS)==list(CODES)==list(CARDS)==list(PAGES) and len(KEYS)==16
 queue=json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows']
 rows=[r for r in queue if r['source_pdf']==NAME and r['exercise']=='ex2'];assert len(rows)==30
 questions=[];reviews=[]
 for n,(stem,choices) in CARDS.items():
  page=PAGES[n];key=KEYS[n];code=CODES[n]
  match=next(x for x in rows if x['printed_number_candidate']==n)
  assert match['code_pdf_page']==page and match['publisher_code_candidate']==code
  assert stem and len(choices)==4 and all(choices)
  ident=f'physics-gravitation-pdf-ex2-q{n:03}'
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
   'c':'Gravitation','source':'allen-pdf-gravitation','section':'ex2','sourcePdf':NAME,'sourcePage':page,
   'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 2 · Q{n} · PDF p.{page} · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':page,'publisher_code':code,'printed_key':key,
   'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in choices],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True})
 bank={'sourceId':'allen-pdf-gravitation','sourceLabel':'ALLEN PDF · Gravitation (Exercise II partial; Q25 and Q1–13 held)',
 'exercise':'ex2','exerciseLabel':'Exercise 2 (partial)','chapter':'Gravitation','subject':'Physics','sourcePdf':NAME,'questions':questions}
 out=OUT/'data';out.mkdir(parents=True,exist_ok=True)
 (out/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 index=json.loads((ROOT/'data/practice-bank-index.json').read_text())
 assert index['chapterCounts']['Physics|Gravitation']==9 and BANK not in index['files'] and not (ROOT/'data'/BANK).exists()
 index['files']=sorted(index['files']+[BANK]);index['chapterCounts']['Physics|Gravitation']=25
 (out/'practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
 held={'ex1':list(range(1,101)),'ex2':list(range(1,14))+[25]}
 audit={'status':'UNPUBLISHED GRAVITATION EXERCISE II Q14–24/Q26–30 PREVIEW','source_pdf':NAME,
 'source_sha256':src['sha256'],'pdf_pages_question':[15,16,17],'pdf_page_printed_key':17,
 'printed_key_entire_exercise_II':sec['text_layer_key_candidate'],
 'printed_key_selected_in_question_order':list(KEYS.values()),'printed_codes_selected_in_question_order':list(CODES.values()),
 'held_source_questions':held,'q25_hold_reason':'At t=4T/7 the planets and star are collinear again (relative angular separation π); printed answer (3) 8T assumes full individual orbit reset and conflicts with minimum time wording.',
 'prior_ex3_cards':9,'bank_file':BANK,'questions':reviews,'figures':[],
 'all_scientific_answers_independently_verified':False,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Gravitation II Q14–24/Q26–30: 16 cards; Q25 and Q1–13 held')
if __name__=='__main__':main()
