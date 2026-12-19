#!/usr/bin/env python3
"""One-shot, source-reviewed Semiconductor Exercise I PDF p.2 (printed p.208)."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex1z01.json'
REVIEW='pdf-semiconductor-ex1-page2-source-review.json';MANIFEST='pdf-semiconductor-ex1-page2-chapter-manifest.json'
CH='Semiconductor Electronics';KEY=[2,2,3,2,2,4,2,3,2]
CODES=['SC0001','SC0002','SC0003','SC0004','SC0005','SC0006','SC0118','SC0007','SC0008']
HELD={}
# Ordered options read from rendered PDF p.2; grid independently read from rendered p.9.
CARDS={
1:('How does the resistivity of a typical semiconductor change as temperature increases?', ['increases','decreases','unchanged','first decreases and then increases'], 'Thermally generated free carriers increase rapidly with temperature; their increased density dominates mobility loss, so resistivity decreases.'),
2:('Platinum and silicon are cooled after heating to 25°C. What happens to their resistances?', ['platinum increases, silicon decreases','silicon increases, platinum decreases','both decrease','both increase'], 'A metal such as platinum has a positive temperature coefficient, so cooling decreases its resistance. Semiconductor silicon has negative coefficient, so cooling raises its resistance.'),
3:('Which carriers conduct electricity in a semiconductor?', ['electrons only','holes only','electrons and holes','neither electrons nor holes'], 'Both conduction-band electrons and valence-band holes transport charge.'),
4:('Which printed pair has the same kind of atomic bonding?', ['Ag and Si','Ge and Si','Ne and Ge','NaCl and Ge'], 'Germanium and silicon form covalently bonded crystal lattices. The rendered source incorrectly labels both choices 2 and 3 with the numeral “(2)”; the second ordered position Ge and Si is the keyed answer.'),
5:('Which original energy-band diagram shows an n-type semiconductor?', ['the undoped band-gap diagram','the donor level near the conduction band','the diagram with reversed band order and impurity level','the diagram with reversed band order and a lower impurity level'], 'An n-type dopant introduces a donor energy level just below the conduction band, as in the rendered second figure.'),
6:('For an extrinsic semiconductor, which relation generally holds between hole number nₚ and conduction-electron number nₑ?', ['nₚ>nₑ','nₚ=nₑ','nₚ<nₑ','nₚ≠nₑ'], 'An extrinsic semiconductor with net donor or acceptor doping has majority and minority carrier densities; it can be n-type or p-type, so the generally applicable relation is unequal densities.'),
7:('In the original band diagram, filled circles are electrons and open circles are holes. What kind of semiconductor is depicted?', ['n-type semiconductor','p-type semiconductor','insulator','metal'], 'The valence band has more holes than the conduction band has electrons, indicating majority holes and p-type material.'),
8:('What is the net electric charge of a p-type semiconductor?', ['positive','negative','zero','zero at 0 K but charged when warmer'], 'Ionized acceptors balance the mobile holes; the bulk doped semiconductor remains electrically neutral.'),
9:('Which statement about a p-type semiconductor at room temperature is correct?', ['conduction electrons exceed valence holes','valence holes exceed conduction electrons','no mobile carriers exist','holes equal conduction electrons'], 'Holes are majority carriers in p-type material, so their density exceeds that of minority conduction electrons.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][:9]==KEY and sec['candidate_key_cells']==87 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==446 and idx['chapterCounts']['Physics|'+CH]==0
 assert set(CARDS)|set(HELD)==set(range(1,10)) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);txt=doc[1].get_text()
 assert all(txt.count(code)==1 for code in CODES)
 boxes={'q05-option1':(78,546,168,631),'q05-option2':(189,546,276,631),'q05-option3':(78,635,168,733),'q05-option4':(189,635,276,733),'q07-carrier-bands':(380,241,465,332)}
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex1-'+name+'.png' for name in boxes}
 fig_data={name:doc[1].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in boxes.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-1];ident=f'physics-semiconductor-electronics-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs['q07-carrier-bands']] if n==7 else []
  optfigs=[[figs[f'q05-option{i}']] for i in range(1,5)] if n==5 else [[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex1','sourcePdf':PDF,'sourcePage':2,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.2 · {CODES[n-1]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':2,'publisher_code':CODES[n-1],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs, 'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE I PDF P.2; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[2],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':2,'publisher_code':CODES[n-1],'printed_key':KEY[n-1],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise I p.2: nine reviewed cards, four option diagrams and one carrier-band diagram; production unverified')
if __name__=='__main__':main()
