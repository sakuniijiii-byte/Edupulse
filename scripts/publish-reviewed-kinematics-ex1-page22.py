#!/usr/bin/env python3
"""One-shot rendered-print publisher: Kinematics Exercise I PDF p.22 Q205–207 and final printed grid."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Plane'
BANK='physics-motion-in-a-plane-allen-pdf-kinematics-ex1z13.json';REVIEW='pdf-kinematics-ex1-page22-source-review.json';MANIFEST='pdf-kinematics-ex1-page22-chapter-manifest.json'
KEY=[1,3,1];CODES=[f'KN{n:04}' for n in range(199,202)]
CARDS={
205:('A river 4 miles wide flows at 2 mph. A boat can move at 4 mph relative to still water. What is the minimum possible time to cross, regardless of downstream drift?',['1 h 0 min','2 h 7 min','1 h 12 min','2 h 25 min'],'For minimum time direct all 4 mph of boat velocity across the river; the current adds only downstream drift. Time=4 miles/(4 mph)=1 h.'),
206:('In a river flowing at 2 km/h, a boat rows at 4 km/h in still water. How long does it take to travel 2 km upstream and then 2 km downstream?',['60 min','70 min','80 min','90 min'],'Upstream speed=4−2=2 km/h; downstream speed=4+2=6 km/h. Time=2/2+2/6 h=4/3 h=80 min; the given river width is irrelevant.'),
207:('Two cars depart the same point at 5 km/min: A travels north, B east. What is the velocity of B relative to A?',['5√2 km/min south-east','5√2 km/min north-west','5√2 km/min south-west','5√2 km/min north-east'],'Subtract A velocity (0,+5) from B velocity (+5,0): relative vector (+5,−5) km/min, magnitude 5√2 toward south-east.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][204:207]==KEY and sec['candidate_key_cells']==207 and sec['printed_key_pdf_page']==22
 assert set(CARDS)==set(range(205,208))
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==540 and idx['chapterCounts']['Physics|'+CH]==195
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[21];assert all(page.get_text().count(code)==1 for code in CODES)
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions=[];rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  a=KEY[n-205];ident=f'physics-kinematics-pdf-ex1-q{n:03}';assert len(choices)==len(set(choices))==4 and reason
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':CH,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':22,'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],'note':f'Exercise 1 · Q{n} · PDF p.22 · {CODES[n-205]}','pdfReviewComplete':False}
  questions.append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':22,'publisher_code':CODES[n-205],'printed_key':a,'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':[],'ordered_option_figures':[[],[],[],[]],'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE I PDF P.22; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[22],'printed_key_pdf_page':22,'questions':rows,'held_source_questions':{},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{},'production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},'new_questions':3,'new_ordered_choices':12,'held_questions':[],'source_review_file':'data/'+REVIEW,'figure_files':{},'production_verified':False}
 (D/BANK).write_text(json.dumps({'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics Exercise I (partial)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions},ensure_ascii=False,indent=2)+'\n')
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=3;(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics I p.22: three plane cards, final printed grid; production unverified')
if __name__=='__main__':main()
