#!/usr/bin/env python3
"""One-shot source-reviewed Semiconductor Exercise II PDF p.13 (printed p.219)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'
PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex2z04.json'
REVIEW='pdf-semiconductor-ex2-page13-source-review.json'
MANIFEST='pdf-semiconductor-ex2-page13-chapter-manifest.json'
CH='Semiconductor Electronics'
KEY=[3,3,4,2,3]
CODES=['SC0278','SC0279','SC0280','SC0282','SC0283']
# Crop rectangles in PDF points, checked against the rendered p.5 artwork.
BOXES={
 'q26-inputs-and-gates':(95,341,274,610),
 'q26-option1':(75,610,290,650),
 'q26-option2':(75,651,290,686),
 'q26-option3':(75,687,290,716),
 'q26-option4':(75,716,290,750),
 'q29-three-circuits':(325,412,490,639),
}
HELD={
27:'The 00→0, 01→1, 10→1, 11→0 truth table is XOR, already covered by published Exercise I Q60 and its pictured network Q77. Hold semantic duplicate.',
28:'In forward bias diffusion current exceeds drift current, and conventional diffusion current flows p→n. Both component conclusions were already published in Exercise I Q35 and Q34. Hold combined duplicate.'
}
CARDS={
25:('Two claims about diodes are given: (A) a regulating Zener is reverse biased; (B) every p–n junction barrier lies from 0.1 to 0.3 V. Which is correct?',
 ['both A and B','neither A nor B','A only','B only'],
 'A Zener regulator operates in controlled reverse breakdown, so A is true. B is not a universal junction-barrier interval: a silicon junction is commonly around 0.7 V and the built-in voltage varies with material, doping and temperature.'),
26:('For the original A/B/C digital input waveforms and pictured AND, NAND, OR circuit, what output waveform appears at y?',
 ['constant 0 V','first high then low then high','constant 5 V','first low then high then low'],
 'The top gate gives A·B, the bottom gives ¬(B·C), and the final OR yields y=A·B+¬(B·C). Whenever B=0 the second term is 1; when B=1 the plotted C=0, so it remains 1. Output is 5 V throughout, matching the third original figure.'),
29:('In which of the three original two-junction series circuits (a), (b), (c) are the voltage drops across both p–n junctions equal?',
 ['(b) only','(c) only','both (a) and (c)','(a) only'],
 'The identically oriented junctions in (a) are both biased alike in series. The reversed supply in (c) biases its two identically oriented junctions alike too. In (b) one junction faces the opposite way, so the drops need not match. Source circuits and polarities are retained.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex2')
 assert sec['text_layer_key_candidate'][24:29]==KEY and sec['candidate_key_cells']==40 and sec['printed_key_pdf_page']==15
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==457 and idx['chapterCounts']['Physics|'+CH]==88
 assert set(CARDS)|set(HELD)==set(range(25,30)) and not (set(CARDS)&set(HELD)) and len(KEY)==len(CODES)==5
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[12];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex2-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-25];ident=f'physics-semiconductor-electronics-pdf-ex2-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-') and '-option' not in name]
  optfigs=[[figs[f'q26-option{i}']] for i in range(1,5)] if n==26 else [[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex2','sourcePdf':PDF,'sourcePage':13,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 2 · Q{n} · PDF p.13 · {CODES[n-25]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':13,'publisher_code':CODES[n-25],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise II partial)','exercise':'ex2',
  'exerciseLabel':'Exercise 2 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE II PDF P.13; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[13],'printed_key_pdf_page':15,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':13,'publisher_code':CODES[n-25],'printed_key':KEY[n-25],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise II p.13: three reviewed cards, two duplicate holds and six figures; production unverified')
if __name__=='__main__':main()
