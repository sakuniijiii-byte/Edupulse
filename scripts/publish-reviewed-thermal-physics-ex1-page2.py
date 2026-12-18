#!/usr/bin/env python3
"""One-shot Thermal Physics Exercise I PDF p.2, all eight source cells/figures."""
from pathlib import Path
import hashlib,json,re,importlib.util
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
BANK='physics-thermal-properties-of-matter-allen-pdf-thermal-ex1z01.json'
REVIEW='pdf-thermal-physics-ex1-page2-source-review.json';MANIFEST='pdf-thermal-physics-ex1-page2-chapter-manifest.json'
CODES={n:f'HT{n:04}' for n in range(1,9)}|{6:'HT0293'}
FIGS={3:('physics-thermal-properties-ex1-q003-diagram.png',(108,365,223,450),'76c5f2eb2e4b01519f1e433a6c79e0f020d587ca7faeb51b5eb170e60c510b21'),
      4:('physics-thermal-properties-ex1-q004-diagram.png',(73,567,278,682),'2328c80a233ee83b3fb5e6106bde2f1d674441ac7cd05554470c2bfc2296646a'),
      8:('physics-thermal-properties-ex1-q008-diagram.png',(328,605,527,643),'1a16f148ddf39917be4925663ef256e7f9735d9cc7ea993c485ba4b03974068f')}
CARDS={
1:('At what temperature does the temperature in Celsius and Fahrenheit equalise :',['–40°','40°','36.6°','38°'],1,'F=9C/5+32 and F=C imply C=−40°.'),
2:('A difference of temperature of 25° C is equivalent to a difference of :',['45° F','72° F','32° F','25° F'],1,'Temperature differences obey ΔF=(9/5)ΔC=45°F; do not add the 32° offset.'),
3:('Which of the curves in figure represents the relation between Celsius and Fahrenheit temperature?',['Curve a','Curve b','Curve c','Curve d'],1,'Plotting Celsius vertically against Fahrenheit horizontally: C=(5/9)(F−32), a positive-slope line crossing the F-axis at 32°F and the C-axis below zero: curve a.'),
4:('The graph AB shown in figure is a plot of temperature of a body in degree Celsius and degree Fahrenheit. Then',['slope of line AB is 9/5','slope of line AB is 5/9','slope of line AB is 1/9','slope of line AB is 3/9'],2,'Celsius is on the vertical axis, Fahrenheit horizontal; slope ΔC/ΔF=(100−0)/(212−32)=100/180=5/9.'),
5:('Oxygen boils at –183°C. This temperature is approximately in Fahrenheit is :-',['–329°F','–261°F','–215°F','–297°F'],4,'F=(9/5)(−183)+32=−297.4°F, nearest −297°F.'),
6:('A new scale of temperature (which is linear) called the W scale, the freezing and boiling points of water are 39°W and 239°W respectively. What will be the temperature on the new scale, corresponding to a temperature of 39°C on the Celsius scale ?',['200° W','139° W','78° W','117°W'],4,'W=39+(239−39)C/100=39+2×39=117°W; preserve the nonsequential printed code HT0293.'),
7:('Two thermometers X and Y have ice points marked at 15° and 25° and steam points marked as 75° and 125° respectively. When thermometer X measures the temperature of a bath as 60° on it, what would thermometer Y read when it is used to measure the temperature of the same bath ?',['60°','75°','100°','90°'],3,'Fraction of span (60−15)/(75−15)=3/4; Y=25+(3/4)(125−25)=100°.'),
8:(r'The figure below shows four isotropic solids having positive coefficient of thermal expansion. A student predicts that on heating the solid following things can happen. Mark true (T) or False (F) for comments made by the student. (i) The angle $\alpha$ in figure (1) will not change. (ii) The length of line in figure (2) will decrease. (iii) The radius of inner hole will decrease. (iv) The distance AB will increase.',['T F F T','F T T F','T T T T','F F T F'],1,'Uniform isotropic dilation preserves angles, expands line segments and holes, and increases separation AB; the truth sequence is T,F,F,T.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 sec=next(x for x in src['sections'] if x['exercise']=='ex1')
 spec=importlib.util.spec_from_file_location('printed_keys',R/'scripts/new-physics-200-print-keys.py');grid=importlib.util.module_from_spec(spec);spec.loader.exec_module(grid)
 assert grid.PRINTED_KEYS[PDF][:8]==sec['text_layer_key_candidate'][:8]
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==241 and idx['chapterCounts']['Physics|Thermal Properties of Matter']==0
 assert BANK not in idx['files'] and all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 assert len(CARDS)==8 and set(CARDS)==set(CODES)==set(range(1,9))
 for n,code in CODES.items():assert sum(code in pg.get_text() for pg in doc)==1,(n,code)
 for n,(name,rect,digest_fig) in FIGS.items():
  raw=doc[1].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*rect),alpha=False).tobytes('png')
  assert sha(raw)==digest_fig and (R/'images/pdf-figures'/name).read_bytes()==raw
 existing=set();ids=set()
 for f in idx['files']:
  b=json.loads((D/f).read_text())
  for q in b.get('questions',b.get('qs',[])):
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
   if 'id' in q:ids.add(q['id'])
 assert all(norm(stem) not in existing for stem,_,_,_ in CARDS.values())
 questions=[];reviews=[]
 for n,(stem,opts,key,proof) in sorted(CARDS.items()):
  assert stem and proof and len(opts)==len(set(opts))==4 and key==grid.PRINTED_KEYS[PDF][n-1]
  ident=f'physics-thermal-physics-pdf-ex1-q{n:03}';assert ident not in ids
  fig=['pdf-figures/'+FIGS[n][0]] if n in FIGS else []
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':key,'acceptedCorrect':[key-1],
   'c':'Thermal Properties of Matter','source':'allen-pdf-thermal-physics','section':'ex1','sourcePdf':PDF,'sourcePage':2,
   'lockOrder':True,'img':fig,'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.2 · {CODES[n]}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':2,'publisher_code':CODES[n],'printed_key':key,
   'chapter':'Thermal Properties of Matter','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(x.encode()) for x in opts],
   'stem_figures':fig,'ordered_option_figures':[[],[],[],[]],
   'transcribed_from_rendered_print':True,'scientific_answer_check':proof})
 bank={'sourceId':'allen-pdf-thermal-physics','sourceLabel':'ALLEN PDF · Thermal Physics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Thermal Properties of Matter','subject':'Physics',
  'sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED THERMAL PHYSICS I PDF P.2; LATER QUESTIONS UNREVIEWED; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[2],
  'printed_key_pdf_page':25,'questions':reviews,
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{str(n):FIGS[n][2] for n in FIGS},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Thermal Properties of Matter','bank_file':BANK,'bank_files':[BANK],
  'new_questions':8,'new_ordered_choices':32,'printed_key_cells':8,
  'source_review_file':'data/'+REVIEW,'figure_files':{str(n):'pdf-figures/'+FIGS[n][0] for n in FIGS},
  'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Thermal Properties of Matter']=8
 (D/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 (D/REVIEW).write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 (D/MANIFEST).write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 (D/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 print('LOCALLY PUBLISHED Thermal Physics I p.2: eight source-reviewed cards in Thermal Properties of Matter, three diagrams; production unverified')
if __name__=='__main__':main()
