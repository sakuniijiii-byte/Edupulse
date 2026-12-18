#!/usr/bin/env python3
"""Stage only rendered-print Gravitation Exercise I Q53–62; Q11–12 graphs held."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'.cache/new-physics-review/gravitation-ex1-orbits-preview'
PDF='Gravitation - Exercise (1).pdf';BANK='physics-gravitation-allen-pdf-gravitation-ex1z04.json'
NUMBERS=list(range(53,63));KEYS=[1,1,2,2,1,1,2,3,3,2];CODES=[f'GR{n-1:04}' for n in NUMBERS]
CARDS={
53:('Escape velocity of a body from earth is 11.2 km/s. Escape velocity, when thrown at an angle of 45° from horizontal will be :-',['11.2 km/s','22.4 km/s',r'$11.2/\sqrt{2}$ km/s',r'$11.2\sqrt{2}$ km/s']),
54:('The escape velocity from the earth is 11.2 km/s the mass of another planet is 100 times of mass of earth and its radius is 4 times the radius of earth. The escape velocity for the planet is :-',['56.0 km/s','280 km/s','112 km/s','11.2 km/s']),
55:('Body is projected vertically upward from the surface of the earth with a velocity equal to half the escape velocity. If R is radius of the earth, the maximum height attained by the body is :-',[r'$\frac{R}{6}$',r'$\frac{R}{3}$',r'$\frac{2}{3}R$','R']),
56:('Binding energy of moon and earth is :-',[r'$\frac{GM_eM_m}{r_{em}}$',r'$\frac{GM_eM_m}{2r_{em}}$',r'$-\frac{GM_eM_m}{r_{em}}$',r'$-\frac{GM_eM_m}{2r_{em}}$']),
57:("Two artificial satellites A and B are at a distance rₐ and rᵦ above the earth's surface. If the radius of earth is R, then the ratio of their speed will be :-",[r'$\left(\frac{r_B+R}{r_A+R}\right)^{1/2}$',r'$\left(\frac{r_B+R}{r_A+R}\right)^2$',r'$\left(\frac{r_B}{r_A}\right)^2$',r'$\left(\frac{r_B}{r_A}\right)^{1/2}$']),
58:('The average radii of orbits of mercury and earth around the sun are 6 × 10⁷ km and 1.5 × 10⁸ km respectively. The ratio of their orbital speeds will be :-',[r'$\sqrt{5}:\sqrt{2}$',r'$\sqrt{2}:\sqrt{5}$','2.5 : 1','1 : 25']),
59:("A body is dropped by a satellite in its geo-stationary orbit :",['it will burn on entering in to the atmosphere','it will remain in the same place with respect to the earth','it will reach the earth is 24 hours','it will perform uncertain motion']),
60:('Two ordinary satellites are revolving round the earth in same elliptical orbit, then which of the following quantities is conserved :-',['Velocity','Angular velocity','Angular momentum','None of above']),
61:("Kepler's second law is a consequence of :-",['conservation of kinetic energy','conservation of linear momentum','conservation of angular momentum','conservation of speed']),
62:('One projectile after deviating from its path starts moving round the earth in a circular path of radius equal to nine times the radius of earth R. Its time period will be :-',
 [r'$2\pi\sqrt{\frac{R}{g}}$',r'$27\times2\pi\sqrt{\frac{R}{g}}$',r'$\pi\sqrt{\frac{R}{g}}$',r'$0.8\times3\pi\sqrt{\frac{R}{g}}$']),
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert sha((ROOT/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1');assert sec['candidate_key_cells']==100 and sec['printed_key_pdf_page']==13
 assert [sec['text_layer_key_candidate'][n-1] for n in NUMBERS]==KEYS and list(CARDS)==NUMBERS
 rows=[x for x in json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows'] if x['source_pdf']==PDF and x['exercise']=='ex1']
 assert len(rows)==100
 questions=[];reviews=[]
 for n,key,code in zip(NUMBERS,KEYS,CODES):
  page=8
  candidate=next(x for x in rows if x['printed_number_candidate']==n and x['publisher_code_candidate']==code)
  assert candidate['code_pdf_page']==page
  stem,choices=CARDS[n];assert stem and len(choices)==4 and all(choices)
  ident=f'physics-gravitation-pdf-ex1-q{n:03}'
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
   'c':'Gravitation','source':'allen-pdf-gravitation','section':'ex1','sourcePdf':PDF,'sourcePage':page,
   'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.{page} · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':page,'publisher_code':code,'printed_key':key,
   'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in choices],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True})
 bank={'sourceId':'allen-pdf-gravitation','sourceLabel':'ALLEN PDF · Gravitation (Exercise I partial; held rows excluded)',
 'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Gravitation','subject':'Physics','sourcePdf':PDF,'questions':questions}
 out=OUT/'data';out.mkdir(parents=True,exist_ok=True)
 (out/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 idx=json.loads((ROOT/'data/practice-bank-index.json').read_text())
 assert idx['chapterCounts']['Physics|Gravitation']==86 and BANK not in idx['files'] and not (ROOT/'data'/BANK).exists()
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Gravitation']=96
 (out/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 audit={'status':'UNPUBLISHED GRAVITATION EXERCISE I Q53–62 PREVIEW','source_pdf':PDF,'source_sha256':src['sha256'],
  'pdf_pages_question':[8],'pdf_page_printed_key':13,'printed_key_transcription':KEYS,
  'printed_codes_in_question_order':CODES,'held_source_questions':{'ex1':[1,11,12]+list(range(63,101)),'ex2':[11,25]},
  'prior_ex1_cards':49,'prior_ex2_cards':28,'prior_ex3_cards':9,'bank_file':BANK,'questions':reviews,'figures':[],
  'all_scientific_answers_independently_verified':False,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Gravitation I Q53–62: 10 cards; Q1/Q11–12/Q63–100 held')
if __name__=='__main__':main()
