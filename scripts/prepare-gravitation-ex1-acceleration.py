#!/usr/bin/env python3
"""Stage only rendered-print Gravitation Exercise I Q26–35; Q11–12 graphs held."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'.cache/new-physics-review/gravitation-ex1-acceleration-preview'
PDF='Gravitation - Exercise (1).pdf';BANK='physics-gravitation-allen-pdf-gravitation-ex1z02.json'
NUMBERS=list(range(26,36));KEYS=[1,1,1,2,1,1,2,2,3,1];CODES=[f'GR{n:04}' for n in NUMBERS]
CARDS={
26:('When you move from equator to pole, the value of acceleration due to gravity (g) :-',['increases','decreases','remains the same','first increases then decreases']),
27:('When the radius of earth is reduced by 1% without changing the mass, then the acceleration due to gravity will',['increase by 2%','decrease by 1.5%','increase by 1%','decrease by 1%']),
28:("Weight of a body of mass m decreases by 1% when it is raised to height h above the earth’s surface. If the body is taken to a depth h in a mine, then in its weight will",['decrease by 0.5%','decrease by 2%','increase by 0.5%','increase by 1%']),
29:("Acceleration due to gravity at earth's surface is 'g' m/s². Find the effective value of acceleration due to gravity at a height of 32 km from sea level : (Rₑ = 6400 Km)",['0.5g m/s²','0.99g m/s²','1.01g m/s²','0.90g m/s²']),
30:('The mass of the moon is 1% of mass of the earth. The ratio of gravitational pull of earth on moon to that of moon on earth will be :',['1 : 1','1 : 10','1 : 100','2 : 1']),
31:("Imagine a new planet having the same density as that of earth but its radius is 3 times bigger than the earth in size. If the acceleration due to gravity on the surface of earth is g and that on the surface of the new planet is g', then :",["g' = 3g","g' = g/9","g' = 9g","g' = 27 g"]),
32:("The change in the value of 'g' at a height 'h' above the surface of the earth is same as at a depth 'd'. If 'd' and 'h' are much smaller than the radius of earth, then which one of the following is correct?",['d = h','d = 2h',r'$d=\frac{3h}{2}$','d = h/2']),
33:('If the rotational speed of earth is increased then weight of a body at the equator',['increases','decreases','becomes double','does not changes']),
34:('A body weighs W newton at the surface of the earth. Its weight at a height equal to half the radius of the earth will be :',[r'$\frac{W}{2}$',r'$\frac{2W}{3}$',r'$\frac{4W}{9}$',r'$\frac{W}{4}$']),
35:('The imaginary angular velocity of the earth for which the effective acceleration due to gravity at the equator shall be zero is equal to [Take g = 10m/s² for the acceleration due to gravity if the earth were at rest and radius of earth equal to 6400 km.]',
 [r'$1.25\times10^{-3}$ rad/s',r'$2.50\times10^{-3}$ rad/s',r'$3.75\times10^{-3}$ rad/s',r'$5.0\times10^{-3}$ rad/s']),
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
  page=5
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
 assert idx['chapterCounts']['Physics|Gravitation']==59 and BANK not in idx['files'] and not (ROOT/'data'/BANK).exists()
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Gravitation']=69
 (out/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 audit={'status':'UNPUBLISHED GRAVITATION EXERCISE I Q26–35 PREVIEW','source_pdf':PDF,'source_sha256':src['sha256'],
  'pdf_pages_question':[3,4],'pdf_page_printed_key':13,'printed_key_transcription':KEYS,
  'printed_codes_in_question_order':CODES,'held_source_questions':{'ex1':[1,11,12]+list(range(36,101)),'ex2':[11,25]},
  'first_page_cards':22,'prior_ex2_cards':28,'prior_ex3_cards':9,'bank_file':BANK,'questions':reviews,'figures':[],
  'all_scientific_answers_independently_verified':False,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Gravitation I Q26–35: 10 cards; Q1/Q11–12/Q36–100 held')
if __name__=='__main__':main()
