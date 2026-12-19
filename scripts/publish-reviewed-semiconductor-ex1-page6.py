#!/usr/bin/env python3
"""One-shot source-reviewed Semiconductor Exercise I PDF p.6 (printed p.212)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'
PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex1z05.json'
REVIEW='pdf-semiconductor-ex1-page6-source-review.json'
MANIFEST='pdf-semiconductor-ex1-page6-chapter-manifest.json'
CH='Semiconductor Electronics'
KEY=[3,1,4,2,3,1,1,2,2,4,1]
CODES=['SC0041','SC0042','SC0043','SC0044','SC0046','SC0047','SC0045','SC0048','SC0049','SC0050','SC0132']
# Crop rectangles in PDF points, checked against the rendered p.5 artwork.
BOXES={
 'q50-bridge':(368,148,478,244),
 'q52-zener-load':(337,427,523,499),
 'q53-zener-regulator':(367,620,497,682),
}
CARDS={
43:('A p–n junction has a 10⁻⁶ m depletion width and 0.1 V across it. What is the magnitude of its average electric field?',
 ['10⁷ V/m','10⁻⁶ V/m','10⁵ V/m','10⁻⁵ V/m'], 'The average field magnitude is ΔV/d=0.1/10⁻⁶=10⁵ V/m.'),
44:('Across the depletion layer of an unbiased p–n junction, which side is at higher electric potential?',
 ['n side higher than p side','p side higher than n side','p and n sides at the same potential','cannot be determined'], 'The exposed positive donor ions on n and negative acceptor ions on p create an electric field n→p. Potential falls in the field direction, so the n side is higher across the depletion region. This asks for potential, not the field direction in Q31.'),
45:('What happens to reverse current when reverse bias of a p–n junction becomes large enough for breakdown?',
 ['remains fixed','increases slowly','decreases slowly','increases suddenly'], 'Once Zener or avalanche breakdown is reached, reverse current rises sharply; it must be limited by the external circuit.'),
46:('What does applying reverse bias do to a p–n junction’s potential barrier?',
 ['lowers the barrier','raises the barrier','increases majority-carrier current','increases minority-carrier current'], 'Reverse bias reinforces the built-in junction field and raises the effective barrier for majority carriers.'),
47:('In a reverse-biased junction diode, what mechanism primarily carries current across the depletion region?',
 ['diffusion of charges','depends only on material','drift of charges','equal drift and diffusion'], 'The field sweeps thermally generated minority carriers across the depleted junction; this is drift current rather than majority diffusion.'),
48:('How does the depletion width of a p–n junction change when reverse bias is applied?',
 ['increases','increases under forward bias instead','decreases','stays unchanged under all bias voltages'], 'Reverse bias pulls majority carriers away from the junction, exposing additional fixed ions and widening the depletion region.'),
49:('In a two-diode full-wave rectifier, how do its two diodes conduct over successive half cycles?',
 ['alternately','simultaneously','with the same efficiency as half-wave rectification','in both directions at once'], 'The center-tapped two-diode full-wave rectifier uses one diode on each alternating half cycle, so they conduct alternately. The source’s two-diode wording is implicit in its answer choices.'),
50:('In the original four-diode bridge with labeled corners A, B, C and D, where should AC input be applied and DC output taken?',
 ['AC A–C, DC B–D','AC B–D, DC A–C','AC A–B, DC C–D','AC C–A, DC D–B'], 'The four diodes meet at output nodes A and C. On opposite AC half cycles applied across B and D, the conducting diode pairs drive the load across A and C in the same polarity.'),
51:('Germanium has a 0.75 eV band gap. What is the maximum photon wavelength that can generate an electron–hole pair?',
 ['4200 Å','16500 Å','4700 Å','4000 Å'], 'At threshold λ=hc/E≈1240 eV·nm/0.75 eV=1653 nm≈16500 Å.'),
52:('In the original 15 V, 500 Ω series resistor and 1500 Ω load circuit, with a 10 V Zener across the load, what is Zener current?',
 ['10 mA','6.67 mA','5 mA','3.33 mA'], 'The series resistor supplies (15−10)/500=10 mA. The 1500 Ω load draws 10/1500=6.67 mA. The remaining ≈3.33 mA flows through the Zener.'),
53:('For the original 20 V source, 250 Ω series resistor, 1 kΩ load and 15 V Zener regulator, what is Zener current?',
 ['5 mA','10 mA','15 mA','20 mA'], 'The series current is (20−15)/250=20 mA; the load draws 15/1000=15 mA, leaving 5 mA through the Zener.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex1')
 assert sec['text_layer_key_candidate'][42:53]==KEY and sec['candidate_key_cells']==87 and sec['printed_key_pdf_page']==9
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==450 and idx['chapterCounts']['Physics|'+CH]==35
 assert list(CARDS)==list(range(43,54)) and len(KEY)==len(CODES)==11
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[5];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex1-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-43];ident=f'physics-semiconductor-electronics-pdf-ex1-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n}-')]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex1','sourcePdf':PDF,'sourcePage':6,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.6 · {CODES[n-43]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':6,'publisher_code':CODES[n-43],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise I partial)','exercise':'ex1',
  'exerciseLabel':'Exercise 1 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE I PDF P.6; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[6],'printed_key_pdf_page':9,'questions':review,
  'held_source_questions':{},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':[],
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise I p.6: eleven reviewed cards, three source diagrams; production unverified')
if __name__=='__main__':main()
