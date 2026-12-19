#!/usr/bin/env python3
"""One-shot source-reviewed Semiconductor Exercise III PDF p.16 (printed p.222)."""
from pathlib import Path
import hashlib, json, re
import pymupdf

R=Path(__file__).resolve().parents[1]; D=R/'data'
PDF='Semiconductor and Digital Electronics and POC - Exercise (1).pdf'
BANK='physics-semiconductor-electronics-allen-pdf-semiconductor-ex3z01.json'
REVIEW='pdf-semiconductor-ex3-page16-source-review.json'
MANIFEST='pdf-semiconductor-ex3-page16-chapter-manifest.json'
CH='Semiconductor Electronics'
KEY=[1,1,4,1,1,3,3]
CODES=['SC0141','SC0202','SC0203','SC0204','SC0205','SC0206','SC0207']
# Crop rectangles in PDF points, checked against the rendered p.5 artwork.
BOXES={'q07-shunt-diode':(350,582,520,653)}
HELD={}
CARDS={
1:('Diamond carbon and silicon each have four covalent-bonding valence electrons. Why is diamond insulating while intrinsic silicon is a semiconductor?',
 ['carbon valence electrons are in the second shell, silicon’s in the third','carbon valence electrons in the third shell, silicon’s in the fourth','carbon valence band incomplete even at 0 K','carbon conduction band partly filled at 0 K'],
 'The printed comparison concerns diamond-structure carbon and silicon. Carbon’s valence electrons are held more tightly in its second shell than silicon’s third-shell electrons, producing a much larger diamond band gap; both have a filled valence band at 0 K.'),
2:('Intrinsic silicon at 300 K has 1.072×10¹⁰ electron–hole pairs/cm³, μₑ=1350 and μₕ=480 cm²/(V·s). What is its conductivity?',
 ['3.14×10⁻⁶ mho/cm','3×10⁶ mho/cm','10⁻⁶ mho/cm','10⁶ mho/cm'],
 'For intrinsic pairs n=p=1.072×10¹⁰/cm³. σ=q(nμₑ+pμₕ)=1.6×10⁻¹⁹×1.072×10¹⁰×(1350+480)≈3.14×10⁻⁶ S/cm.'),
3:('Silicon is donor-doped with 10¹³ active phosphorus atoms/cm³. With electron mobility 1200 cm²/(V·s), what is approximate resistivity at 20°C?',
 ['0.5209 Ω·cm','5.209 Ω·cm','52.09 Ω·cm','520.9 Ω·cm'],
 'With electrons dominant and fully ionized donors n≈10¹³/cm³, σ≈qnμₑ=1.6×10⁻¹⁹×10¹³×1200=1.92×10⁻³ S/cm; ρ=1/σ≈520.9 Ω·cm.'),
4:('N-type Ge has electron mobility 5000 cm²/(V·s), conductivity 5 mho/cm, negligible hole conduction. What is its active donor concentration?',
 ['6.25×10¹⁵/cm³','9.25×10¹⁴/cm³','6×10¹³/cm³','9×10¹³/cm³'],
 'With σ≈qnμₑ, n=5/(1.6×10⁻¹⁹×5000)=6.25×10¹⁵/cm³, approximating ionized donor concentration.'),
5:('If the two ends of an equilibrium p–n junction are joined by a simple wire with no external source, what sustained current results?',
 ['no steady current','steady current n→p','steady current p→n','depends only on wire resistance'],
 'At thermal equilibrium the junction built-in potential balances diffusion with drift. Connecting its terminals cannot extract a perpetual steady current without an external energy source.'),
6:('A hole diffuses from the p side to the n side of a p–n junction. Which microscopic valence-bond event corresponds to that motion?',
 ['bond breaks on n side and electron enters conduction band','a p-side conduction electron fills a broken bond','an n-side bond electron fills a hole on the p side, leaving a hole on n side','a p-side bond electron fills a hole on n side'],
 'Valence electrons move opposite holes. An electron from an n-side bond fills a hole in a p-side bond, moving the empty bond location—the hole—from p to n.'),
7:('For the original AC resistor and shunt-diode circuit, what voltage waveform appears across the diode?',
 ['zero at all times','positive half-wave pulses','negative half-wave pulses','full-wave rectification'],
 'The shunt diode conducts on positive input half-cycles and clamps the measured output near zero; on negative cycles it blocks and the output follows the negative input through R. Thus the idealized output contains negative half-waves.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 sec=next(s for s in src['sections'] if s['exercise']=='ex3')
 assert sec['text_layer_key_candidate'][:7]==KEY and sec['candidate_key_cells']==30 and sec['printed_key_pdf_page']==19
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==460 and idx['chapterCounts']['Physics|'+CH]==99
 assert set(CARDS)|set(HELD)==set(range(1,8)) and not (set(CARDS)&set(HELD)) and len(KEY)==len(CODES)==7
 assert not any((D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF);page=doc[15];txt=page.get_text()
 assert all(txt.count(code)==1 for code in CODES)
 figs={name:'pdf-figures/physics-semiconductor-electronics-ex3-'+name+'.png' for name in BOXES}
 fig_data={name:page.get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png') for name,box in BOXES.items()}
 assert all((R/'images'/figs[name]).read_bytes()==raw for name,raw in fig_data.items())
 existing_stems={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 assert all(norm(stem) not in existing_stems for stem,_,_ in CARDS.values())
 questions=[];review=[]
 for n,(stem,choices,reason) in CARDS.items():
  answer=KEY[n-1];ident=f'physics-semiconductor-electronics-pdf-ex3-q{n:03}'
  assert len(choices)==len(set(choices))==4 and reason
  imgs=[figs[name] for name in BOXES if name.startswith(f'q{n:02}-') and '-option' not in name]
  optfigs=[[],[],[],[]]
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':answer,'acceptedCorrect':[answer-1],
   'c':CH,'source':'allen-pdf-semiconductor','section':'ex3','sourcePdf':PDF,'sourcePage':16,'lockOrder':True,
   'img':imgs,'optionImages':optfigs,'note':f'Exercise 3 · Q{n} · PDF p.16 · {CODES[n-1]}','pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':16,'publisher_code':CODES[n-1],'printed_key':answer,
   'chapter':CH,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],
   'stem_figures':imgs,'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
 bank={'sourceId':'allen-pdf-semiconductor','sourceLabel':'ALLEN PDF · Semiconductor Electronics (Exercise III partial)','exercise':'ex3',
  'exerciseLabel':'Exercise 3 (partial)','chapter':CH,'subject':'Physics','sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED SEMICONDUCTOR EXERCISE III PDF P.16; PRODUCTION UNVERIFIED','source_pdf':PDF,
  'source_sha256':digest,'source_question_pdf_pages':[16],'printed_key_pdf_page':19,'questions':review,
  'held_source_questions':{str(n):{'pdf_page':16,'publisher_code':CODES[n-1],'printed_key':KEY[n-1],
   'chapter':CH,'reason':reason} for n,reason in HELD.items()},'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:sha(raw) for name,raw in fig_data.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':[BANK],'chapter_bank_files':{CH:BANK},
  'new_questions':len(questions),'new_ordered_choices':4*len(questions),'held_questions':sorted(HELD),
  'source_review_file':'data/'+REVIEW,'figure_files':figs,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|'+CH]+=len(questions)
 for filename,obj in ((BANK,bank),(REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Semiconductor Exercise III p.16: seven reviewed analytical cards and one source figure; production unverified')
if __name__=='__main__':main()
