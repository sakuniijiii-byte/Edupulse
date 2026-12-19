#!/usr/bin/env python3
"""One-shot source-locked Wave Optics Exercise I PDF p.4, printed Q28–42."""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- WAVE OPTICS (1).pdf'
BANK='physics-wave-optics-allen-pdf-wave-optics-ex1z02.json'
REVIEW='pdf-wave-optics-ex1-page4-source-review.json'
MANIFEST='pdf-wave-optics-ex1-page4-chapter-manifest.json'
# Printed WO0206–WO0208 are anomalous but intentional codes; do NOT silently renumber them.
CODES={n:f'WO{n:04}' for n in range(28,43)}|{35:'WO0206',38:'WO0207',40:'WO0208'}
CARDS={
28:(r'Two coherent sources of intensities $I_1$ and $I_2$ produce an interference pattern. The maximum intensity in the interference pattern will be :',[r'$I_1+I_2$',r'$I_1^2+I_2^2$',r'$(I_1+I_2)^2$',r'$(\sqrt{I_1}+\sqrt{I_2})^2$'],4,'At constructive superposition add field amplitudes √I₁ and √I₂, then square.'),
29:(r'Two wave are represented by the equations $y_1=a\sin\omega t$ and $y_2=a\cos\omega t$.The first wave :',[r'Leads the second by $\pi$',r'Lags the second by $\pi$',r'Leads the second by $\dfrac{\pi}{2}$',r'Lags the second by $\dfrac{\pi}{2}$'],4,'cos θ=sin(θ+π/2), so y₂ leads y₁ by π/2.'),
30:(r'The resultant amplitude of a vibrating particle by the superposition of the two waves $y_1=a\sin\left(\omega t+\dfrac{\pi}{3}\right)$ and $y_2=a\sin\omega t$ is :-',['a',r'$\sqrt{2}\,a$','2a',r'$\sqrt{3}\,a$'],4,'Two equal amplitudes at π/3 separation give √(a²+a²+2a²cos π/3)=√3a.'),
31:('Two coherent sources of different intensities send waves which interfere. If the ratio of maximum and minimum intensity in the interference pattern is 25 then find ratio of intensities of sources :',['25 : 1','5 : 1','9 : 4','25 : 16'],3,'Amplitude sum:difference=5:1 implies amplitude ratio 3:2, hence intensity ratio 9:4.'),
32:('What is the path difference of destructive interference :',[r'$n\lambda$',r'$n(\lambda+1)$',r'$\dfrac{(n+1)\lambda}{2}$',r'$\dfrac{(2n+1)\lambda}{2}$'],4,'Odd half wavelengths (2n+1)λ/2, for integral n, produce destructive interference.'),
33:('If an interference pattern have maximum and minimum intensities in 36 :1 ratio then what will be the ratio of amplitudes :',['5 : 7','7 : 4','4 : 7','7 : 5'],4,'Maximum/minimum amplitude ratio is 6:1, giving component amplitudes (6+1):(6−1)=7:5.'),
34:(r'When a thin transparent plate of thickness $t$ and refractive index $\mu$ is placed in the path of one of the two interfering waves of light, then the path difference changes by :',[r'$(\mu+1)t$',r'$(\mu-1)t$',r'$\dfrac{\mu+1}{t}$',r'$\dfrac{\mu-1}{t}$'],2,'Replacing an air segment of length t with index μ gives optical-path increment (μ−1)t.'),
35:('When two waves of same amplitude and intensity superimpose constructively then intensity becomes',['double','four time','half','one fourth'],2,'Constructive addition doubles field amplitude and quadruples intensity.'),
36:('If intensity ratio of two interfering waves is 9 : 1 then ratio of maximum to minimum amplitude of resultant wave is :-',['2 : 1','3 : 2','1 : 3','5 : 2'],1,'Component amplitudes 3:1 yield resultant maximum/minimum amplitudes 4:2=2:1.'),
37:(r'For coherent sources which is essential :-',['colour same',r'$\phi$ constant',r'$\nu$ different','Amplitude same'],2,'Coherence requires a constant relative phase.'),
38:('What happens to the interference pattern if the phase difference between the sources varies continously.',['brightens','no change','disappears','None'],3,'A continuously changing relative phase washes out stable fringes in time average.'),
39:(r'If $\dfrac{I_1}{I_2}=\dfrac{9}{1}$ then $\dfrac{I_{\max}}{I_{\min}}=\,?$',['100 : 64','64 : 100','4 : 1','1 : 4'],3,'Amplitude ratio 3:1 gives (3+1)²:(3−1)²=16:4=4:1.'),
40:('For destructive interference the path difference is',['even number of half wavelength','odd number of half wavelength','whole number of wavelength','even number of wavelength'],2,'Odd multiples of λ/2 give phase differences of odd π.'),
41:('Two coherent light sources emit light of the',['same intensity','different frequency','constant phase difference but different wavelengths','same frequency having constant phase difference'],4,'Mutual coherence requires common frequency and stable relative phase.'),
42:("In Young's experiment, if the amplitude of interrerring waves are unequal then the :",['contrast in the fringes decreases','contrast in the fringes increase','number of fringes will increase','number of fringes will decrease'],1,'Visibility 2A₁A₂/(A₁²+A₂²) is below unity when amplitudes differ; spacing does not depend on amplitudes.'),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 source=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==source['sha256']
 sec=next(x for x in source['sections'] if x['exercise']=='ex1')
 idx=json.loads((D/'practice-bank-index.json').read_text())
 assert len(idx['files'])==236 and idx['chapterCounts']['Physics|Wave Optics']==24
 assert BANK not in idx['files'] and all(not (D/f).exists() for f in (BANK,REVIEW,MANIFEST))
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 assert set(CARDS)==set(CODES)==set(range(28,43))
 for n,code in CODES.items():
  assert code in doc[3].get_text() and sum(code in p.get_text() for p in doc)==1,(n,code)
 prior=json.loads((D/'physics-wave-optics-allen-pdf-wave-optics-ex1z01.json').read_text())
 assert all(norm(stem) not in {norm(q['q']) for q in prior['questions']} for stem,_,_,_ in CARDS.values())
 questions=[];reviews=[]
 for n,(stem,opts,key,proof) in sorted(CARDS.items()):
  assert len(opts)==len(set(opts))==4 and stem and proof and key==sec['text_layer_key_candidate'][n-1]
  code=CODES[n];ident=f'physics-wave-optics-pdf-ex1-q{n:03}'
  questions.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':key,'acceptedCorrect':[key-1],
   'c':'Wave Optics','source':'allen-pdf-wave-optics','section':'ex1','sourcePdf':PDF,'sourcePage':4,
   'lockOrder':True,'img':[],'optionImages':[[],[],[],[]],
   'note':f'Exercise 1 · Q{n} · PDF p.4 · {code}','pdfReviewComplete':False})
  reviews.append({'id':ident,'printed_number':n,'pdf_page':4,'publisher_code':code,'printed_key':key,
   'chapter':'Wave Optics','stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(o.encode()) for o in opts],
   'stem_figures':[],'ordered_option_figures':[[],[],[],[]],
   'transcribed_from_rendered_print':True,'scientific_answer_check':proof})
 bank={'sourceId':'allen-pdf-wave-optics','sourceLabel':'ALLEN PDF · Wave Optics (Exercise I partial)',
  'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':'Wave Optics','subject':'Physics',
  'sourcePdf':PDF,'questions':questions}
 audit={'status':'LOCALLY PUBLISHED WAVE OPTICS I PDF P.4 Q28–42; PUBLIC PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[4],
  'printed_key_pdf_page':11,'questions':reviews,
  'transcription_digest':sha(json.dumps(questions,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'publisher_code_exceptions':{str(n):CODES[n] for n in (35,38,40)},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'chapter':'Physics|Wave Optics','bank_file':BANK,'bank_files':[BANK],
  'new_questions':15,'new_ordered_choices':60,'printed_key_cells':15,
  'source_review_file':'data/'+REVIEW,'production_verified':False}
 idx['files']=sorted(idx['files']+[BANK]);idx['chapterCounts']['Physics|Wave Optics']=39
 (D/BANK).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 (D/REVIEW).write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
 (D/MANIFEST).write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 (D/'practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
 print('LOCALLY PUBLISHED Wave Optics I PDF p.4 Q28–42 (15 cards); 39 Wave Optics total, public production unverified')
if __name__=='__main__':main()
