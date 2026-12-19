#!/usr/bin/env python3
"""One-shot rendered-source release of Gravitation I Q94–95; printed numbers supersede anomalous labels."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Gravitation - Exercise (1).pdf';CH='Gravitation'
BANK='physics-gravitation-allen-pdf-gravitation-ex1z09.json';REVIEW='pdf-gravitation-ex1-final-disputed-codes-source-review.json';MANIFEST='pdf-gravitation-ex1-final-disputed-codes-chapter-manifest.json'
KEY=[2,4];CODES=['GR0041','GR0047']
CARDS={
94:('A missile is launched at less than escape speed. What is the sign of its total kinetic plus gravitational potential energy?',['positive','negative','may be negative or positive depending on its initial velocity','zero'],'With gravitational potential energy zero at infinity, launch speed below escape gives E=mv²/2−GMm/R<0: a bound trajectory.'),
95:('A satellite in a circular orbit has total kinetic plus potential energy E₀. What is its gravitational potential energy?',['−E₀','E₀','−2E₀','2E₀'],'For circular orbit K=GMm/(2r), U=−GMm/r and E₀=K+U=−GMm/(2r). Thus U=2E₀ (both negative).')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][93:95]==KEY and sec['printed_key_pdf_page']==13 and set(CARDS)=={94,95}
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==541 and idx['chapterCounts']['Physics|'+CH]==130
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 pdf=pymupdf.open(R/'source-pdfs'/PDF);page=pdf[11]
 assert all(page.get_text().count(code)==1 and sum(p.get_text().count(code) for p in pdf)==1 for code in CODES)
 assert all(re.search(r'(?m)^\s*'+str(n)+r'\.',page.get_text()) for n in CARDS)
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 assert not any(q.get('no') in CARDS for f in idx['files'] if 'gravitation-ex1' in f for q in json.loads((D/f).read_text()).get('questions',[]))
 questions=[];rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  a=KEY[n-94];ident=f'physics-gravitation-pdf-ex1-q{n:03}';assert len(choices)==len(set(choices))==4 and reason
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':CH,'source':'allen-pdf-gravitation','section':'ex1','sourcePdf':PDF,'sourcePage':12,'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],'note':f'Exercise 1 · Q{n} · PDF p.12 · anomalous printed marker {CODES[n-94]}','pdfReviewComplete':False}
  questions.append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':12,'publisher_code':CODES[n-94],'printed_key':a,'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':[],'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 audit={'status':'LOCALLY PUBLISHED GRAVITATION EXERCISE I Q94–95; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[12],'printed_key_pdf_page':13,'questions':rows,'held_source_questions':{},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{},'marker_exception':'Q94 and Q95 print GR0041/GR0047 rather than sequential GR0094/GR0095; both markers are unique in the PDF and question numbers and printed keys are unambiguous. Earlier provisional marker hold superseded.','production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},'new_questions':2,'new_ordered_choices':8,'held_questions':[],'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 (D/BANK).write_text(json.dumps({'sourceId':'allen-pdf-gravitation','sourceLabel':'ALLEN PDF · Gravitation (Exercise I partial; held rows excluded)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions},ensure_ascii=False,indent=2)+'\n')
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=2;(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Gravitation I Q94–95 after anomalous marker reconciliation; production unverified')
if __name__=='__main__':main()
