#!/usr/bin/env python3
"""One-shot rendered-print publisher: Kinematics Exercise I PDF p.11 Q100–103."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - KINEMATICS (1).pdf';CH='Motion in a Straight Line'
BANK='physics-motion-in-a-straight-line-allen-pdf-kinematics-ex1z09.json';REVIEW='pdf-kinematics-ex1-page11-source-review.json';MANIFEST='pdf-kinematics-ex1-page11-chapter-manifest.json'
KEY=[4,1,3,2];CODES=['KN0097','KN0098','KN0099','KN0100']
BOXES={f'q{n}-opt{i}':box for n,boxes in {102:[(317,167,510,238),(317,248,510,320),(317,329,510,405),(317,414,510,489)],103:[(329,570,430,645),(443,570,541,645),(329,651,430,728),(443,651,541,728)]}.items() for i,box in enumerate(boxes,1)}
ROCKET='pdf-figures/physics-kinematics-ex1-q95-rocket.png'
HELD={101:'The printed acceleration graph is +3 m/s² in the first two seconds and −3 m/s² in the next two. Keyed graph 1 starts at zero velocity, but the source never specifies initial velocity; all vertically shifted v–t curves share that acceleration. Hold missing initial condition.'}
CARDS={
100:('In the source rocket velocity–time graph, during which segments does the rocket rise and fall respectively?',['OA and AB','AB and BC','OA and ABC','OAB and BC'],'Velocity is positive along OA and AB (ascent), zero at B, and negative along BC (descent).'),
102:('A ball is dropped onto a glass surface, rebounds elastically to its initial height and repeats. Taking downward as positive, which ordered source velocity–time graph is correct?',['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],'Between impacts downward-positive velocity grows linearly under gravity. Each elastic collision instantly reverses velocity from positive to negative; source graph 3 has these jumps.'),
103:('A particle starts from rest with constant positive acceleration. Which ordered source graph shows velocity versus displacement?',['Graph (1)','Graph (2)','Graph (3)','Graph (4)'],'v²=2as implies v=√(2as), rising from zero with decreasing slope; source graph 2 is concave down.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256'];sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][99:103]==KEY and sec['candidate_key_cells']==207 and sec['printed_key_pdf_page']==22
 assert set(CARDS)|set(HELD)==set(range(100,104))
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==525 and idx['chapterCounts']['Physics|'+CH]==111
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 page=pymupdf.open(R/'source-pdfs'/PDF)[10];assert all(page.get_text().count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-kinematics-ex1-'+name+'.png' for name in BOXES}
 raw={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert (R/'images'/ROCKET).exists()
 existing={re.sub(r'\W+','',q['q'].lower()) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(re.sub(r'\W+','',stem.lower()) not in existing for stem,_,_ in CARDS.values())
 questions=[];rows=[]
 for n,(stem,choices,reason) in CARDS.items():
  a=KEY[n-100];ident=f'physics-kinematics-pdf-ex1-q{n:03}';assert len(choices)==len(set(choices))==4 and reason
  images=[ROCKET] if n==100 else []
  options=[[figs[f'q{n}-opt{i}']] for i in range(1,5)] if n in (102,103) else [[],[],[],[]]
  q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':CH,'source':'allen-pdf-kinematics','section':'ex1','sourcePdf':PDF,'sourcePage':11,'lockOrder':True,'img':images,'optionImages':options,'note':f'Exercise 1 · Q{n} · PDF p.11 · {CODES[n-100]}','pdfReviewComplete':False}
  questions.append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':11,'publisher_code':CODES[n-100],'printed_key':a,'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':images,'ordered_option_figures':options,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 audit={'status':'LOCALLY PUBLISHED KINEMATICS EXERCISE I PDF P.11; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[11],'printed_key_pdf_page':22,'questions':rows,'held_source_questions':{'101':{'pdf_page':11,'publisher_code':CODES[1],'printed_key':KEY[1],'chapter':CH,'reason':HELD[101]}},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{name:sha(b) for name,b in raw.items()},'production_verified':False}
 mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},'new_questions':3,'new_ordered_choices':12,'held_questions':[101],'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 for name,b in raw.items():
  path=R/'images'/figs[name];assert not path.exists();path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b)
 (D/BANK).write_text(json.dumps({'sourceId':'allen-pdf-kinematics','sourceLabel':'ALLEN PDF · Kinematics Exercise I (partial)','exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions},ensure_ascii=False,indent=2)+'\n')
 for name,obj in ((REVIEW,audit),(MANIFEST,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=3;(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Kinematics I p.11: 3 cards, Q101 held, 8 source figures; production unverified')
if __name__=='__main__':main()
