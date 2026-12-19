#!/usr/bin/env python3
"""Stage source-reviewed p.11 Gravitation Exercise I Q81–85/Q87/Q89–91; hold Q86 rounding and Q88 sign conflicts."""
from pathlib import Path
import hashlib,json
import pymupdf
R=Path(__file__).resolve().parents[1];OUT=R/'.cache/new-physics-review/gravitation-ex1-page11-preview'
PDF='Gravitation - Exercise (1).pdf';BANK='physics-gravitation-allen-pdf-gravitation-ex1z07.json'
NUMBERS=[81,82,83,84,85,87,89,90,91];KEYS=[1,1,2,1,4,4,3,2,1]
CODES=['GR0081','GR0082','GR0083','GR0085','GR0086','GR0089','GR0091','GR0092','GR0093']
CARDS={
81:('If a satellite is revolving very close to the surface of earth, then its orbital velocity does not depend upon:-',['Mass of satellite','Mass of earth','Radius of earth','Orbital radius']),
82:("Two identical satellites are at the heights R and 7R from the earth's surface. Then which of the following statement is incorrect :– (R = Radius of the earth)",['Ratio of total energy of both is 5','Ratio of kinetic energy of both is 4','Ratio of potential energy of both 4','Ratio of total energy of both is 4']),
83:(r"The minimum projection velocity of a body from the earth's surface so that it becomes the satellite of the earth ($R_e=6.4\times10^6$ m).",[r'$11\times10^3$ m/s',r'$8\times10^3$ m/s',r'$6.4\times10^3$ m/s',r'$4\times10^3$ m/s']),
84:('The maximum and minimum distances of a comet from the sun are $8\\times10^{12}$ m and $1.6\\times10^{12}$ m respecting. If its velocity when it is nearest to the sun is 60 m/s then what will be its velocity in m/s when it is farthest ?',['12','60','112','6']),
85:(r'A satellite of mass m goes round the earth along a circular path of radius r. Let $m_E$ be the mass of the earth and $R_E$ its radius then the linear speed of the satellite depends on.',[r'$m$, $m_E$ and $r$',r'$m$, $R_E$ and $r$',r'$m_E$ only',r'$m_E$ and $r$']),
87:(r"Escape velocity for a projectile at earth's surface is $V_e$. A body is projected form earth's surface with velocity $2V_e$. The velocity of the body when it is at infinite distance from the centre of the earth is :-",[r'$V_e$',r'$2V_e$',r'$\sqrt{2}V_e$',r'$\sqrt{3}V_e$']),
89:(r'The orbital velocity of an artificial satellite in a circular orbit just above the earth’s surface is $v_0$. The orbital velocity of satellite orbiting at an altitude of half of the radius is :-',[r'$\frac{3}{2}v_0$',r'$\frac{2}{3}v_0$',r'$\sqrt{\frac{2}{3}}v_0$',r'$\sqrt{\frac{3}{2}}v_0$']),
90:('The earth revolves around the sun in one year. If distance between them becomes double, the new time period of revolution will be :-',[r'$4\sqrt{2}$ years',r'$2\sqrt{2}$ years','4 years','8 years']),
91:('A satellite of mass m revolves in a circular orbit of radius R a round a planet of mass M. Its total energy E is :-',[r'$-\frac{GMm}{2R}$',r'$+\frac{GMm}{3R}$',r'$-\frac{GMm}{R}$',r'$+\frac{GMm}{R}$']),
}
PROOFS={
'81':'v=sqrt(GM/r) does not depend on satellite mass.',
'82':'At radii 2R and 8R, orbital K, U and total energy all have ratio 4; claim 5 is incorrect.',
'83':'Surface orbital speed sqrt(gR)≈8×10³ m/s (ideal tangential launch).',
'84':'Angular momentum at apsides gives 60×1.6/8=12 m/s.',
'85':'For a circular orbit v=sqrt(Gm_E/r), independent of satellite mass and Earth radius as separate inputs.',
'87':'Conservation of energy at infinity gives v∞²=(2V_e)²−V_e²=3V_e².',
'89':'At r=3R/2, orbital speed is sqrt(2/3)v0.',
'90':'Double the orbital radius gives new period 2sqrt(2) years.',
'91':'Circular orbital total energy is -GMm/(2R).',
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 src=next(s for s in json.loads((R/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 assert [sec['text_layer_key_candidate'][n-1] for n in NUMBERS]==KEYS
 text=pymupdf.open(R/'source-pdfs'/PDF)[10].get_text()
 assert all(f'{n}.' in text and code in text for n,code in zip(NUMBERS,CODES)) and 'GR0090' in text
 idx=json.loads((R/'data/practice-bank-index.json').read_text());assert idx['chapterCounts']['Physics|Gravitation']==114 and BANK not in idx['files'] and not (R/'data'/BANK).exists()
 qs=[];reviews=[]
 for n,key,code in zip(NUMBERS,KEYS,CODES):
  stem,choices=CARDS[n];assert stem and len(choices)==4 and all(choices)
  ident=f'physics-gravitation-pdf-ex1-q{n:03}'
  qs.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
   'c':'Gravitation','source':'allen-pdf-gravitation','section':'ex1','sourcePdf':PDF,'sourcePage':11,
   'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.11 · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':11,'publisher_code':code,'printed_key':key,
   'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in choices],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True})
 bank={'sourceId':'allen-pdf-gravitation','sourceLabel':'ALLEN PDF · Gravitation (Exercise I partial; held rows excluded)',
 'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Gravitation','subject':'Physics','sourcePdf':PDF,'questions':qs}
 data=OUT/'data';data.mkdir(parents=True,exist_ok=True)
 (data/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Gravitation']=123
 (data/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 held={'ex1':[1,11,12,86,88]+list(range(92,101)),'ex2':[11,25]}
 audit={'status':'UNPUBLISHED GRAVITATION EXERCISE I Q81–85/Q87/Q89–91 PREVIEW','source_pdf':PDF,'source_sha256':src['sha256'],
  'pdf_pages_question':[11],'pdf_page_printed_key':13,'printed_key_transcription':KEYS,
  'printed_codes_in_question_order':CODES,'held_source_questions':held,'prior_ex1_cards':77,'prior_ex2_cards':28,'prior_ex3_cards':9,
  'bank_file':BANK,'questions':reviews,'figures':[],
  'special_hold':'Q86: exactly 1.4×8=11.2 h, not printed 8sqrt(2) h (11.31 h); Q88: printed K/U=1/2 but signed orbital K/U=-1/2. Hold both rather than accept approximations silently.',
  'scientific_answer_checks':PROOFS,'all_scientific_answers_independently_verified':True,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Gravitation I Q81–85/Q87/Q89–91: nine cards; Q86/Q88 and Q92–100 held')
if __name__=='__main__':main()
