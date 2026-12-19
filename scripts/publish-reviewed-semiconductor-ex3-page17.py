#!/usr/bin/env python3
"""One-shot source-reviewed Semiconductor Exercise III PDF p.17 (printed p.223)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'
PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex3z02.json'
REVIEW='pdf-semiconductor-ex3-page17-source-review.json'
MANIFEST='pdf-semiconductor-ex3-page17-chapter-manifest.json'
CH='Semiconductor Electronics'
KEY=[4,2,1,3,4,2,2,2]
CODES=['SC0210','SC0213','SC0214','SC0215','SC0219','SC0220','SC0221','SC0223']
# Crop rectangles in PDF points, checked against the rendered p.5 artwork.
BOXES={
 'q14-anti-parallel-silicon':(330,407,510,493),
 'q15-three-branch-diodes':(348,608,510,715),
}
HELD={
10:'The source states only that the diode is forward biased and keys all supply voltage V across series resistor R. For an ordinary p–n junction diode, a nonzero forward drop leaves V−V_D across R. The ideal-diode assumption needed for printed key 1 is not stated; hold.',
11:'The printed intrinsic carrier density is 2.5×10¹³ per cm², but the electron and sought hole densities are per cm³. The keyed calculation p=nᵢ²/n assumes the intrinsic density unit was cm⁻³, an unapproved correction to the printed dimensional defect. Hold until source unit corrected.',
12:'The original potential-versus-position options 3 and 4 both rise from p to n, differing only in uncalibrated barrier height. Without an unbiased reference curve or numeric potential scale, either could represent a forward-biased reduction of a larger built-in barrier. Printed key 4 cannot be distinguished unambiguously from 3. Hold.'
}
CARDS={
8:('How does the emitted photon energy of an LED compare with its semiconductor band gap?',
 ['greater than the gap','always less than the gap','always exactly the gap','equal to or less than the gap'],
 'Radiative recombination can emit a photon near the gap, while energy lost in phonons or states makes its photon energy lower. An emitted photon from this band-to-band process is not required to exceed Eg.'),
9:('Two similar silicon blocks of equal geometry are doped to equal donor/acceptor densities, one n-type and one p-type, then put in parallel under the same voltage. Which branch carries more current?',
 ['same in each','n-type branch','p-type branch','p-type carries twice n-type'],
 'The parallel similar blocks have the same voltage, length and cross-section and equal majority-carrier densities. Electron mobility exceeds hole mobility, so σₙ≈qnμₑ>σₚ≈qpμₕ and Iₙ>Iₚ. Unlike the held Exercise II Q24, this source supplies similar blocks and parallel geometry.'),
13:('Intrinsic silicon has electron and hole density 1.56×10¹⁶/m³ at 300 K, and mobilities 0.135 and 0.065 m²/(V·s). What is its approximate resistivity?',
 ['2500 Ω·m','2000 Ω·m','3600 Ω·m','1350 Ω·m'],
 'σ=q n(μₑ+μₕ)=1.6×10⁻¹⁹×1.56×10¹⁶×0.200≈4.992×10⁻⁴ S/m; ρ=1/σ≈2003 Ω·m, nearest 2000.'),
14:('For the pictured 20 V supply, 2 kΩ resistor and antiparallel silicon diodes, what current I flows?',
 ['0','9.65 mA','10 mA','10.36 mA'],
 'Only the top diode points from the positive 20 V source toward ground and conducts; the bottom diode is reverse biased. Using ~0.7 V silicon forward drop gives I=(20−0.7)/2000=9.65 mA.'),
15:('In the depicted 6 V network, each diode has 50 Ω forward resistance and infinite reverse resistance. What current passes through the 100 Ω resistor?',
 ['0','36 mA','43 mA','50 mA'],
 'The upper two diodes conduct left-to-right; the third opposes and blocks. The conducting branches have 50+150=200 Ω and 50+50=100 Ω in parallel, equivalent to 66.7 Ω. With the 100 Ω bottom resistor in series, I=6/(166.7)≈36 mA.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][7:15]==KEY and sec['candidate_key_cells']==30 and sec['printed_key_pdf_page']==19
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==461 and idx['chapterCounts']['Physics|'+CH]==106
 assert set(CARDS)|set(HELD)==set(range(8,16)) and not (set(CARDS)&set(HELD)) and len(KEY)==len(CODES)==8
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[16];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex3-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-8];ident=f'physics-semiconductor-electronics-pdf-ex3-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-') and '-option' not in name]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex3','sourcePdf':PDF,'sourcePage':17,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.17 · {CODES[n-8]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':17,'publisher_code':CODES[n-8],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise III partial)','exercise':'ex3',
  'exerciseLabel':'Exercise 3 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE III PDF P.17; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[17],'printed_key_pdf_page':19,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':17,'publisher_code':CODES[n-8],'printed_key':KEY[n-8],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise III p.17: five reviewed cards, three printed ambiguities held, two source circuits; production unverified')
if __name__=='__main__':main()
