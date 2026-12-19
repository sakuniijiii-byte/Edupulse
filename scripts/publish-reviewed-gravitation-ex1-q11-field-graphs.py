#!/usr/bin/env python3
"""One-shot source-reviewed release of Gravitation I Q11's four ordered field graphs."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Gravitation - Exercise (1).pdf';CH='Gravitation'
BANK='physics-gravitation-allen-pdf-gravitation-ex1z10.json';REVIEW='pdf-gravitation-ex1-q11-field-graphs-source-review.json';MANIFEST='pdf-gravitation-ex1-q11-field-graphs-chapter-manifest.json'
BOXES={'q011-opt1':(74,322,225,429),'q011-opt2':(74,429,225,535),'q011-opt3':(74,535,225,627),'q011-opt4':(74,628,225,742)}
STEM='For a uniform solid sphere, which ordered source graph shows the signed radial component of gravitational field intensity I⃗ versus outward distance r from its center?'
CHOICES=['Graph (1)','Graph (2)','Graph (3)','Graph (4)']
REASON='With outward r positive, gravity points inward: I_r=−GMr/R³ inside the uniform sphere (linear negative), and I_r=−GM/r² outside (negative, approaching zero). The printed option (1) has exactly these branches; option (4) instead shows positive magnitude.'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][10]==1 and sec['printed_key_pdf_page']==13
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==542 and idx['chapterCounts']['Physics|'+CH]==132
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[2];assert page.get_text().count('GR0011')==1 and re.search(r'(?m)^\s*11\.',page.get_text())
 figs={name:'pdf-figures/physics-gravitation-ex1-'+name+'.png' for name in BOXES}
 raw={name:page.get_pixmap(matrix=pymupdf.Matrix(2,2),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert re.sub(r'\W+','',STEM.lower()) not in existing
 assert not any(q.get('no')==11 for f in idx['files'] if 'gravitation-ex1' in f for q in json.loads((D/f).read_text()).get('questions',[]))
 opts=[[figs[f'q011-opt{i}']] for i in range(1,5)]
 ident='physics-gravitation-pdf-ex1-q011'
 q={'id':ident,'qKey':ident,'no':11,'q':STEM,'o':CHOICES,'a':1,'acceptedCorrect':[0],'c':CH,'source':'allen-pdf-gravitation','section':'ex1','sourcePdf':PDF,'sourcePage':3,'lockOrder':True,'img':[],'optionImages':opts,'note':'Exercise 1 · Q11 · PDF p.3 · GR0011','pdfReviewComplete':False}
 rows=[{'id':ident,'printed_number':11,'pdf_page':3,'publisher_code':'GR0011','printed_key':1,'chapter':CH,'stem_sha256':sha(STEM.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in CHOICES],'stem_figures':[],'ordered_option_figures':opts,'transcribed_from_rendered_print':True,'scientific_answer_check':REASON}]
 audit={'status':'LOCALLY PUBLISHED GRAVITATION EXERCISE I Q11 SIGNED FIELD GRAPHS; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[3],'printed_key_pdf_page':13,'questions':rows,'held_source_questions':{},'transcription_digest':sha(json.dumps([q],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{name:sha(b) for name,b in raw.items()},'production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},'new_questions':1,'new_ordered_choices':4,'held_questions':[],'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 for name,b in raw.items():
  path=R/'images'/figs[name];assert not path.exists();path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b)
 (D/BANK).write_text(json.dumps({'sourceId':'allen-pdf-gravitation','sourceLabel':'ALLEN PDF · Gravitation (Exercise I partial; held rows excluded)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':[q]},ensure_ascii=False,indent=2)+'\n')
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=1;(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Gravitation I Q11: four ordered graph crops, signed-field derivation; production unverified')
if __name__=='__main__':main()
