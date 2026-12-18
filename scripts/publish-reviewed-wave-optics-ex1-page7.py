#!/usr/bin/env python3
"""One-shot Wave Optics Exercise I rendered PDF p.7, printed Q65–74."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex1z04.json';REVIEW='pdf-wave-optics-ex1-page7-source-review.json'
MANIFEST='pdf-wave-optics-ex1-page7-chapter-manifest.json'
CODES={n:f'WO{n:04}' for n in range(65,75)}|{72:'WO0073',73:'WO0074',74:'WO0075'}
CARDS={
65:("In Young's double slit experiment, if monochromatic light is replaced by white light :",['All bright fringes become white','All bright fringes have coloures between violet and red','Only the central fringe is white, all other fringes are coloured','No fringes are observed'],3,'At zero path difference all wavelengths reinforce; away from center each wavelength has a different fringe spacing, giving colored fringes near center.'),
66:("The fringe width in Young's double slit experiment increases when :",['Wavelength increases','Distance between the slits increases','Distance between the source and screen decreases','Frequency of incident light increases'],1,'Fringe width β=λD/d grows with wavelength; larger slit separation and higher frequency reduce it.'),
67:("Young's double slit experiment is performed with light of wavelength 550 nm. The separation between the slits is 1.10 mm and screen is placed at distance of 1m. What is the distance between the consecutive bright or dark fringes.",['1.5 mm','1.0 mm','0.5 mm','None of these'],3,'β=(550 nm)(1 m)/(1.10 mm)=0.50 mm.'),
68:("In the Young's double slit experiment, for which colour the fringe width is least ?",['Red','Green','Blue','Yellow'],3,'Of the listed colors, blue has the shortest wavelength; β∝λ.'),
69:("If the sodium light in Young's double slit experiment is replaced by red light, the fringe width will :",['Decrease','Increase','Remain unaffected','First increase, then decrease'],2,'Red light has a longer wavelength than sodium yellow emission; β∝λ increases.'),
70:(r'A double slit experiment is performed with light of wavelength 500 nm. A thin film of thickness $2\,\mu\mathrm{m}$ and refractive index 1.5 is introduced in the path of the upper beam. The location of the central maximum will :',['Remain unshifted','Shift downward by nearly two fringes','Shift upward by nearly two fringes','Shift downward by 10 fringes'],3,'Added optical path (1.5−1)×2 µm=1 µm=2λ. The central maximum moves toward the delayed upper-slit beam by two fringe spacings.'),
71:("In YDSE experiment, when two light waves make third minima, then they have :-",[r'Phase difference of $3\pi$',r'Phase difference of $\dfrac{5\pi}{2}$',r'Path difference of $3\lambda$',r'Path difference of $\dfrac{5\lambda}{2}$'],4,'Destructive orders occur at λ/2,3λ/2,5λ/2; the third minimum has 5λ/2 path difference.'),
72:("A monochromatic beam of light is used for the formation of fringes on the screen by illuminating the two slits in the Young's double slit interference experiment. When a thin film of mica is interposed in the path of one of the interfering beams then :",['The fringe width increases','The fringe width decreases','The fringe width remains the same but the pattern shifts','The fringe pattern disappears'],3,'A mica film in one path adds a fixed path difference and translates the pattern; β=λD/d is unchanged.'),
73:(r'In an interference experiment, third bright fringe is obtained at a point on the screen with a light of 700 nm. What should be the wavelength of the light in order to obtain $5^{\mathrm{th}}$ bright fringe at the same point?',['500 nm','630 nm','750 nm','420 nm'],4,'Fixed screen point implies path difference 3×700 nm=5λ, so λ=420 nm.'),
74:(r'In a double slit experiment if light of wavelength $5000\,\mathrm{\AA}$ is used then fringe width of 1 mm is obtained. If now light of wavelength $6000\,\mathrm{\AA}$ is used without altering the system then new fringe width will be :',['1 mm','0.5 mm','1.2 mm','1.5 mm'],3,'β scales with wavelength: 1 mm×6000/5000=1.2 mm.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==238 and idx['chapterCounts']['Physics|Wave Optics']==55
 assert BANK not in idx['files'] and all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 assert set(CARDS)==set(CODES)==set(range(65,75))
 assert all(sum(code in pg.get_text() for pg in doc)==1 for code in CODES.values())
 existing=set();ids=set()
 for f in idx['files']:
  b=json.loads((D/f).read_text())
  for q in b.get('questions',b.get('qs',[])):
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
   if 'id' in q:ids.add(q['id'])
 assert all(norm(stem) not in existing for stem,_,_,_ in CARDS.values())
 questions=[];reviews=[]
 for n,(stem,opts,key,proof) in sorted(CARDS.items()):
  assert len(opts)==len(set(opts))==4 and stem and proof and key==sec['text_layer_key_candidate'][n-1]
  ident=f'physics-wave-optics-pdf-ex1-q{n:03}';assert ident not in ids
  code=CODES[n]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':key,'acceptedCorrect':[key-1],
   'c':'Wave Optics','source':'allen-pdf-wave-optics','section':'ex1','sourcePdf':PDF,'sourcePage':7,
   'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.7 · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':7,'publisher_code':code,'printed_key':key,
   'chapter':'Wave Optics','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(x.encode()) for x in opts],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]],
   'transcribed_from_rendered_print':True,'scientific_answer_check':proof})
 bank={'sourceId':'allen-pdf-wave-optics','sourceLabel':'ALLEN PDF · Wave Optics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Wave Optics','subject':'Physics',
  'sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED WAVE OPTICS I PDF P.7; PUBLIC PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[7],
  'printed_key_pdf_page':11,'questions':reviews,
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'publisher_code_exceptions':{str(n):CODES[n] for n in (72,73,74)},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Wave Optics','bank_file':BANK,'bank_files':[BANK],
  'new_questions':10,'new_ordered_choices':40,'printed_key_cells':10,
  'source_review_file':'data/'+REVIEW,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Wave Optics']=65
 (D/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 (D/REVIEW).write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 (D/MANIFEST).write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 (D/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 print('LOCALLY PUBLISHED Wave Optics I p.7: ten canonical cards, three unusual publisher codes; production unverified')
if __name__=='__main__':main()
