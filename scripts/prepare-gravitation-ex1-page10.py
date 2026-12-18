#!/usr/bin/env python3
"""Stage only printed Gravitation Exercise I Q72–80 from source p.10."""
from pathlib import Path
import hashlib,json
import pymupdf
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'.cache/new-physics-review/gravitation-ex1-page10-preview'
PDF='Gravitation - Exercise (1).pdf';BANK='physics-gravitation-allen-pdf-gravitation-ex1z06.json'
NUMBERS=list(range(72,81));KEYS=[1,1,4,2,3,2,3,3,2];CODES=['GR0071','GR0072','GR0073','GR0075','GR0076','GR0077','GR0078','GR0079','GR0080']
CARDS={
72:('If two bodies of mass M and m are revolving around the centre of mass of the system in circular orbit of radii R and r respectively due to mutual interaction. Which of the following formula is applicable :-',[
 r'$\frac{GMm}{(R+r)^2}=m\omega^2r$',r'$\frac{GMm}{R^2}=m\omega^2r$',r'$\frac{GMm}{r^2}=m\omega^2r$',r'$\frac{GMm}{R^2+r^2}=m\omega^2r$']),
73:('Two satellites of same mass m are revolving round of earth (mass M) in the same orbit of radius r. Rotational directions of the two are opposite therefore, they can collide. Total mechanical energy of the system (both satellites and earths) is (m << M) :-',[
 r'$-\frac{GMm}{r}$',r'$-\frac{2GMm}{r}$',r'$-\frac{GMm}{2r}$','Zero']),
74:('A planet of mass m is moving in an elliptical orbit about the sun (mass of sun = M). The maximum and minimum distances of the planet from the sun are $r_1$ and $r_2$ respectively. The period of revolution of the planet will be proportional to :',[
 r'$r_1^{3/2}$',r'$r_2^{3/2}$',r'$(r_1-r_2)^{3/2}$',r'$(r_1+r_2)^{3/2}$']),
75:("If the satellite is stopped suddenly in its orbit which is at a distance radius of earth from earth's surface and allowed to fall freely into the earth. The speed with which it hits the surface of earth will be :",[
 '7.919 m/s','7.919 km/s','11.2 m/s','11.2 km/s']),
76:('A planet is moving in an elliptical orbit. If T, U, E and L are its kinetic energy, potential energy, total energy and magnitude of angular momentum respectively, then which of the following statement is true :-',[
 'T is conserved','U is always positive','E is always negative',r'$L$ is conserved but the direction of vector $\vec L$ will continuously change']),
77:(r"The gravitational force between two bodies is directly proportional to $\frac{1}{R}$ (not $\frac{1}{R^2}$), where 'R' is the distance between the bodies. Then the orbital speed for this force in circular orbit is proportional to :-",[
 r'$1/R^2$',r'$R^0$',r'$R$','1/R']),
78:('What will be velocity of a satellite revolving around the earth at a height h above surface of earth if radius of earth is R :-',[
 r'$R^2\sqrt{\frac{g}{R+h}}$',r'$R\frac{g}{(R+h)^2}$',r'$R\sqrt{\frac{g}{R+h}}$',r'$R\sqrt{\frac{R+h}{g}}$']),
79:(r'Two artificial satellites of masses $m_1$ and $m_2$ are moving with speeds $v_1$ and $v_2$ in orbits of radii $r_1$ and $r_2$ respectively. If $r_1>r_2$ then which of the following statements in true :-',[
 r'$v_1=v_2$',r'$v_1>v_2$',r'$v_1<v_2$',r'$v_1/r_1=v_2/r_2$']),
80:('Orbital radius of a satellite S of earth is four times that of a communication satellite C. Period of revolution of S is :-',[
 '4 days','8 days','16 days','32 days']),
}
PROOFS={
'72':'Force between masses at separation R+r is GMm/(R+r)²; centripetal force for m at radius r is mω²r.',
'73':'Each circular satellite has energy -GMm/(2r); two satellites sum to -GMm/r, ignoring Earth recoil when m<<M.',
'74':'Semimajor axis a=(r1+r2)/2, so Kepler gives T proportional to (r1+r2)^(3/2).',
'75':'Released from rest at 2R, energy conservation gives impact speed sqrt(GM/R)=about 7.919 km/s.',
'76':'Total energy of a bound elliptical gravitational orbit is -GMm/(2a), always negative.',
'77':'For force k/R, mv²/R=k/R gives speed sqrt(k/m), independent of R.',
'78':'For r=R+h, v=sqrt(GM/r)=R sqrt(g/(R+h)).',
'79':'Circular orbital speed sqrt(GM/r) decreases as orbital radius increases.',
'80':'Kepler T∝r^(3/2); orbital radius fourfold gives 8 times the communication satellite day.',
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 source=ROOT/'source-pdfs'/PDF
 src=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert sha(source.read_bytes())==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 assert sec['candidate_key_cells']==100 and sec['printed_key_pdf_page']==13
 assert [sec['text_layer_key_candidate'][n-1] for n in NUMBERS]==KEYS and list(CARDS)==NUMBERS
 doc=pymupdf.open(source);assert len(doc)==19
 page=doc[9].get_text();assert all(f'{n}.' in page and code in page for n,code in zip(NUMBERS,CODES))
 idx=json.loads((ROOT/'data/practice-bank-index.json').read_text())
 assert idx['chapterCounts']['Physics|Gravitation']==105 and BANK not in idx['files'] and not (ROOT/'data'/BANK).exists()
 qs=[];reviews=[]
 for n,key,code in zip(NUMBERS,KEYS,CODES):
  stem,choices=CARDS[n];assert stem and len(choices)==4 and all(choices)
  ident=f'physics-gravitation-pdf-ex1-q{n:03}'
  qs.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,'acceptedCorrect':[key-1],
   'c':'Gravitation','source':'allen-pdf-gravitation','section':'ex1','sourcePdf':PDF,'sourcePage':10,
   'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.10 · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':10,'publisher_code':code,'printed_key':key,
   'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in choices],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]],'transcribed_from_print':True})
 bank={'sourceId':'allen-pdf-gravitation','sourceLabel':'ALLEN PDF · Gravitation (Exercise I partial; held rows excluded)',
 'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Gravitation','subject':'Physics','sourcePdf':PDF,'questions':qs}
 out=OUT/'data';out.mkdir(parents=True,exist_ok=True)
 (out/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Gravitation']=114
 (out/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 audit={'status':'UNPUBLISHED GRAVITATION EXERCISE I Q72–80 PREVIEW','source_pdf':PDF,'source_sha256':src['sha256'],
  'pdf_pages_question':[10],'pdf_page_printed_key':13,'printed_key_transcription':KEYS,
  'printed_codes_in_question_order':CODES,'held_source_questions':{'ex1':[1,11,12]+list(range(81,101)),'ex2':[11,25]},
  'prior_ex1_cards':68,'prior_ex2_cards':28,'prior_ex3_cards':9,'bank_file':BANK,'questions':reviews,'figures':[],
  'scientific_answer_checks':PROOFS,'all_scientific_answers_independently_verified':True,'production_verified':False}
 (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 print('UNPUBLISHED Gravitation I Q72–80: nine source-reviewed cards; Q1/Q11–12/Q81–100 held')
if __name__=='__main__':main()
