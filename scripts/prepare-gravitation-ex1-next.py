#!/usr/bin/env python3
"""Stage only rendered-print Gravitation Exercise I Q13–25; Q11–12 graphs held."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'.cache/new-physics-review/gravitation-ex1-next-preview'
PDF='Gravitation - Exercise (1).pdf';BANK='physics-gravitation-allen-pdf-gravitation-ex1z01.json'
NUMBERS=list(range(13,26));KEYS=[2,4,4,2,3,3,4,3,3,2,4,3,2];CODES=[f'GR{n:04}' for n in NUMBERS]
CARDS={
13:(r'Assume that a tunnel is dug through earth from North pole to south pole and that the earth is a non-rotating, uniform sphere of density $\rho$. The gravitational force on a particle of mass m dropped into the tunnel when it reaches a distance r from the centre of earth is',
 [r'$\left(\frac{3}{4\pi}mG\rho\right)r$',r'$\left(\frac{4\pi}{3}mG\rho\right)r$',r'$\left(\frac{4\pi}{3}mG\rho\right)r^2$',r'$\left(\frac{4\pi}{3}m^2G\rho\right)r$']),
14:('Mars has a diameter of approximately 0.5 of that of earth, and mass of 0.1 of that of earth. The surface gravitational field strength on mars as compared to that on earth is a factor of –',['0.1','0.2','2.0','0.4']),
15:('Three equal masses of 1 kg each are placed at the vertices of an equilateral triangle PQR and a mass of 2 kg is placed at the centroid O of the triangle which is at a distance of √2 m from each of the vertices of the triangle. The force, in newton, acting on the mass of 2 kg is :-',['2',r'$\sqrt{2}$','1','zero']),
16:('One can easily “weigh the earth” by calculating the mass of earth using the formula (in usual notation)',
 [r'$\frac{G}{g}R_E^2$',r'$\frac{g}{G}R_E^2$',r'$\frac{g}{G}R_E$',r'$\frac{G}{g}R_E^3$']),
17:('Acceleration due to gravity at the centre of the earth is :-',['g',r'$\frac{g}{2}$','zero','infinite']),
18:("The value of 'g' on earth surface depends :-",["only an earth's structure","only an earth's rotational motion",'on above both','on none these and is same']),
19:("The value of 'g' reduces to half of its value at surface of earth at a height 'h', then :-",['h = R','h = 2R',r'$h=(\sqrt{2}+1)R$',r'$h=(\sqrt{2}-1)R$']),
20:("At some planet 'g' is 1.96 m/sec². If it is safe to jump from a height of 2m on earth, then what should be corresponding safe height for jumping on that planet:-",['5m','2m','10m','20m']),
21:('If the earth stops rotating suddenly,the value of g at a place other than poles would :-',['Decrease','Remain constant','Increase','Increase or decrease depending on the position of earth in the orbit round the sun']),
22:('Diameter and mass of a planet is double that earth. Then time period of a pendulum at surface of planet is how much times of time period at earth surface :-',
 [r'$\frac{1}{\sqrt{2}}$ times',r'$\sqrt{2}$ times','Equal','None of these']),
23:('Gravitation on moon is 1/6ᵗʰ of that on earth. When a balloon filled with hydrogen is released on moon then, this :-',
 [r'Will rise with an acceleration less then $\frac{g}{6}$',r'Will rise with acceleration $\frac{g}{6}$',r'Will fall down with an acceleration less than $\frac{5g}{6}$',r'Will fall down with acceleration $\frac{g}{6}$']),
24:(r'The acceleration due to gravity g and mean density of earth $\rho$ are related by which of the following relations ? [G = gravitational constant and R = radius of earth] :',
 [r'$\rho=\frac{4\pi gR^2}{3G}$',r'$\rho=\frac{4\pi gR^3}{3G}$',r'$\rho=\frac{3g}{4\pi GR}$',r'$\rho=\frac{3g}{4\pi GR^3}$']),
25:('More amount of sugar is obtained in 1kg weight:',['At North pole','At equator','Between pole and equator','At South pole']),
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
  page=3 if n<=14 else 4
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
 assert idx['chapterCounts']['Physics|Gravitation']==46 and BANK not in idx['files'] and not (ROOT/'data'/BANK).exists()
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Gravitation']=59
 (out/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 audit={'status':'UNPUBLISHED GRAVITATION EXERCISE I Q13–25 PREVIEW','source_pdf':PDF,'source_sha256':src['sha256'],
  'pdf_pages_question':[3,4],'pdf_page_printed_key':13,'printed_key_transcription':KEYS,
  'printed_codes_in_question_order':CODES,'held_source_questions':{'ex1':[1,11,12]+list(range(26,101)),'ex2':[11,25]},
  'first_page_cards':9,'prior_ex2_cards':28,'prior_ex3_cards':9,'bank_file':BANK,'questions':reviews,'figures':[],
  'all_scientific_answers_independently_verified':False,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Gravitation I Q13–25: 13 cards; Q1/Q11–12/Q26–100 held')
if __name__=='__main__':main()
