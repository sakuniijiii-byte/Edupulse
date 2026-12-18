#!/usr/bin/env python3
"""Stage only printed Gravitation Exercise I Q2–10; Q1 and Q11–100 held."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'.cache/new-physics-review/gravitation-ex1-first-preview'
PDF='Gravitation - Exercise (1).pdf';BANK='physics-gravitation-allen-pdf-gravitation-ex1z00.json'
NUMBERS=list(range(2,11));KEYS=[1,4,4,1,3,2,2,4,4];CODES=[f'GR{n:04}' for n in NUMBERS]
CARDS={
2:("Mass particles of 1 kg each are placed along x-axis at x = 1, 2, 4, 8,.....∞. Then gravitational force on a mass of 3kg placed at origin is (G = universal gravitational constant) :-",['4G',r'$\frac{4G}{3}$','2G',r'$\infty$']),
3:("Gravitational force between two masses at a distance 'd' apart is 6N. If these masses are taken to moon and kept at same separation, then the force between them will become :",['1 N',r'$\frac{1}{6}$ N','36 N','6 N']),
4:('The value of universal gravitational constant G depends upon :',['Nature of material of two bodies','Heat constant of two bodies','Acceleration of two bodies','None of these']),
5:('Three identical bodies (each mass M) are placed at vertices of an equilateral triangle of arm L, keeping the triangle as such by which angular speed the bodies should be rotated in their gravitational fields so that the triangle moves along circumference of circular orbit :',
 [r'$\sqrt{\frac{3GM}{L^3}}$',r'$\sqrt{\frac{GM}{L^3}}$',r'$\sqrt{\frac{GM}{3L^3}}$',r'$3\sqrt{\frac{GM}{L^3}}$']),
6:('Four particles of masses m, 2m, 3m and 4m are kept in sequence at the corners of a square of side a. The magnitude of gravitational force acting on a particle of mass m placed at the centre of the square will be :',
 [r'$\frac{24m^2G}{a^2}$',r'$\frac{6m^2G}{a^2}$',r'$\frac{4\sqrt{2}Gm^2}{a^2}$','Zero']),
7:('The tidal waves in the seas are primarily due to :',['The gravitational effect of the sun on the earth','The gravitational effect of the moon on the earth','The rotation of the earth','The atmospheric effect of the earth itself']),
8:('During the journey of space ship from earth to moon and back, the maximum fuel is consumed :-',
 ['Against the gravitation of earth in return journey','Against the gravitation of earth in onward journey','Against the gravitation of moon while reaching the moon','None of the above']),
9:('If the distance between the centres of earth and moon is D and mass of earth is 81 times that of moon. At what distance from the centre of earth gravitational field will be zero :',
 [r'$\frac{D}{2}$',r'$\frac{2D}{3}$',r'$\frac{4D}{5}$',r'$\frac{9D}{10}$']),
10:("An earth's satellite is moving in a circular orbit with a uniform speed v. If the gravitational force of the earth suddenly disappears, the satellite will:-",
 ['vanish into outer space','continue to move with velocity v in original orbit','fall down with increasing velocity','fly off tangentially from the orbit with velocity v']),
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert sha((ROOT/'source-pdfs'/PDF).read_bytes())==src['sha256']
 section=next(x for x in src['sections'] if x['exercise']=='ex1')
 assert section['candidate_key_cells']==100 and section['printed_key_pdf_page']==13
 assert [section['text_layer_key_candidate'][n-1] for n in NUMBERS]==KEYS and list(CARDS)==NUMBERS
 rows=[x for x in json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows'] if x['source_pdf']==PDF and x['exercise']=='ex1']
 assert len(rows)==100
 questions=[];reviews=[]
 for n,key,code in zip(NUMBERS,KEYS,CODES):
  page=2 if n<=9 else 3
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
 assert idx['chapterCounts']['Physics|Gravitation']==37 and BANK not in idx['files'] and not (ROOT/'data'/BANK).exists()
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Gravitation']=46
 (out/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 audit={'status':'UNPUBLISHED GRAVITATION EXERCISE I Q2–10 PREVIEW','source_pdf':PDF,'source_sha256':src['sha256'],
  'pdf_pages_question':[2,3],'pdf_page_printed_key':13,'printed_key_transcription':KEYS,
  'printed_codes_in_question_order':CODES,'held_source_questions':{'ex1':[1]+list(range(11,101)),'ex2':[11,25]},
  'q1_hold_reason':'Printed keyed (3) says Newton gravitational law controls rotational motion of satellites/planets; literal rotation is not orbital revolution. Do not silently correct wording.',
  'prior_ex2_cards':28,'prior_ex3_cards':9,'bank_file':BANK,'questions':reviews,'figures':[],
  'all_scientific_answers_independently_verified':False,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Gravitation I Q2–10: nine cards; Q1 and Q11–100 held')
if __name__=='__main__':main()
