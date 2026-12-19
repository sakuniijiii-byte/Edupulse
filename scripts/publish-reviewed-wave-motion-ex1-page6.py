#!/usr/bin/env python3
"""Review rendered Wave Motion Exercise I p.6 Q41–52; retain full source matching table and interference calculations."""
from pathlib import Path
import hashlib,importlib.util,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - WAVE MOTION (1).pdf'
REVIEW='pdf-wave-motion-ex1-page6-source-review.json';MANIFEST='pdf-wave-motion-ex1-page6-chapter-manifest.json'
CHAPTERS={'Waves':'physics-waves-allen-pdf-wave-motion-ex1z05.json'}
CODES={n:f'WM{n+1:04}' for n in range(41,53)}
FIGURES={'q51-match-table':((332,415,541,627),'3b83b48edd6e68e8824065f563334e6d8186129fa5e5d95f9f68cf4ac99d8cd9')}
def fig(name):return f'pdf-figures/physics-wave-motion-ex1-{name}.png'
HELD={}
CARDS={
41:('What happens to energy when waves superpose?',
 ['It is lost','It increases','It is conserved and redistributed','None of these'],3,'Interference redistributes energy in space but does not create or destroy it.'),
42:('Two equal-amplitude, equal-frequency waves meet at a point. What is intensity for zero phase difference divided by intensity at 90° phase difference?',
 ['1:1','√2:1','2:1','4:1'],3,'Resultant intensity is 2I(1+cosφ). At φ=0 it is 4I, at φ=π/2 it is 2I, ratio 2:1.'),
43:('Two waves each of intensity I arrive at a point in phase. What is their combined intensity?',
 ['4I','2I','√2 I','None'],1,'Amplitudes add to twice one amplitude; intensity scales as amplitude squared, giving 4I.'),
44:('Interfering wave amplitudes are in ratio 3:4. What is maximum-to-minimum intensity ratio?',
 ['7:1','49:1','1:25','5:1'],2,'Imax/Imin=((3+4)/(4−3))²=49:1.'),
45:('Two coherent sources have separate intensities I₁ and I₂. What is maximum interference intensity?',
 ['I₁+I₂','I₁²+I₂²','(I₁+I₂)²','(√I₁+√I₂)²'],4,'Amplitude is proportional to √I; constructive superposition squares the sum of amplitudes.'),
46:('Two waves have intensity ratio 9:1. What is their maximum-to-minimum interference intensity ratio?',
 ['10:8','7:2','4:1','2:1'],3,'Their amplitudes are in ratio 3:1, so (3+1)²/(3−1)²=4:1.'),
47:('Fork A has frequency n and produces x beats/s with fork B. Loading B with a little wax reduces the number of beats. What was B’s initial frequency?',
 ['n+x','n−x','n−x²','n−2x'],1,'Wax lowers B’s frequency. For the beat difference to decrease, B must initially be above n, at n+x.'),
48:('A source beats 8/s with 250 Hz and 12/s with 270 Hz. What is its frequency?',
 ['258 Hz','242 Hz','262 Hz','282 Hz'],1,'The candidates from the first test are 242 and 258 Hz; from the second, 258 and 282 Hz. Their intersection is 258 Hz.'),
49:('Waves of wavelengths 2.00 and 2.02 m propagate at the same speed and yield two beats/s. What is their speed?',
 ['400 m/s','402 m/s','404 m/s','406 m/s'],3,'Beat rate=v|1/2−1/2.02|=2 s⁻¹, giving v≈404 m/s.'),
50:('Fork A makes four beats/s with 288 Hz. Wax loading A decreases the beats. What was A’s original frequency?',
 ['290 Hz','288 Hz','292 Hz','284 Hz'],3,'Initial choices are 284 or 292 Hz. Loading lowers A’s frequency; a falling beat count requires starting above 288, at 292 Hz.'),
51:('Using the source matching table, match A longitudinal waves, B transverse waves, C beats and D stationary waves to P perpendicular particle motion, Q nearby-frequency superposition, R opposite-going equal-frequency waves, S along-direction particle motion.',
 ['A–Q, B–R, C–Q, D–P','A–S, B–P, C–Q, D–R','A–Q, B–S, C–P, D–R','A–P, B–Q, C–S, D–R'],2,'Longitudinal particles move along propagation (S); transverse perpendicular (P); beats arise from nearby frequencies (Q); standing waves from counterpropagating same-frequency waves (R).'),
52:('Which path difference gives destructive interference of two equal-frequency coherent waves?',
 ['nλ','n(λ+1)','(n+1)λ/2','(2n+1)λ/2'],4,'Opposite phase occurs at odd multiples of half a wavelength, (2n+1)λ/2.')
}
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert src['sha256']==digest
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-motion-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 sec=next(s for s in src['sections'] if s['exercise']=='ex1');assert k.PRINTED_KEYS==sec['text_layer_key_candidate'] and len(k.PRINTED_KEYS)==100
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==334 and idx['chapterCounts']['Physics|Waves']==87
 assert set(CODES)==set(range(41,53))==set(CARDS)|set(HELD) and not(set(CARDS)&set(HELD))
 assert not any((D/f).exists() for f in [REVIEW,MANIFEST,*CHAPTERS.values()])
 pdf=pymupdf.open(R/'source-pdfs'/PDF)
 for n,code in CODES.items():assert sum(code in page.get_text() for page in pdf)==1,(n,code)
 for name,(box,digest_img) in FIGURES.items():
  raw=pdf[5].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  assert sha(raw)==digest_img and (R/'images'/fig(name)).read_bytes()==raw,name
 ids=set();existing=set()
 for f in idx['files']:
  for q in json.loads((D/f).read_text()).get('questions',[]):
   if 'id' in q:ids.add(q['id'])
   if isinstance(q.get('q'),str):existing.add(norm(q['q']))
 assert all(norm(stem) not in existing for stem,*_ in CARDS.values())
 banks={c:[] for c in CHAPTERS};review=[]
 for n,(stem,opts,answer,check) in sorted(CARDS.items()):
  chapter='Waves'
  assert chapter in CHAPTERS and len(opts)==len(set(opts))==4 and answer==k.PRINTED_KEYS[n-1] and check
  ident=f'physics-wave-motion-pdf-ex1-q{n:03}';assert ident not in ids
  imgs=[fig('q51-match-table')] if n==51 else []
  optfigs=[[],[],[],[]]
  banks[chapter].append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
   'c':chapter,'source':'allen-pdf-wave-motion','section':'ex1','sourcePdf':PDF,'sourcePage':6,
   'lockOrder':True,'img':imgs,'optionImages':optfigs,'note':f'Exercise 1 · Q{n} · PDF p.6 · {CODES[n]}',
   'pdfReviewComplete':False})
  review.append({'id':ident,'printed_number':n,'pdf_page':6,'publisher_code':CODES[n],
   'printed_key':answer,'chapter':chapter,'stem_sha256':sha(stem.encode()),
   'ordered_choice_sha256':[sha(o.encode()) for o in opts],'stem_figures':imgs,
   'ordered_option_figures':optfigs,'transcribed_from_rendered_print':True,'scientific_answer_check':check})
 audit={'status':'LOCALLY PUBLISHED WAVE MOTION EXERCISE I PDF P.6 Q41–52; PRODUCTION UNVERIFIED',
  'source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[6],
  'printed_key_pdf_page':11,'questions':review,'held_source_questions':{str(n):{'pdf_page':6,'publisher_code':CODES[n],
   'printed_key':k.PRINTED_KEYS[n-1],'chapter':'Waves','reason':reason} for n,reason in HELD.items()},
  'transcription_digest':sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),
  'figure_sha256':{name:digest_img for name,(_,digest_img) in FIGURES.items()},'production_verified':False}
 manifest={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(CHAPTERS.values()),
  'chapter_bank_files':CHAPTERS,'new_questions':len(review),'new_ordered_choices':len(review)*4,
  'held_questions':sorted(HELD),'source_review_file':'data/'+REVIEW,'figure_files':{name:fig(name) for name in FIGURES},'production_verified':False}
 for chapter,filename in CHAPTERS.items():
  bank={'sourceId':'allen-pdf-wave-motion','sourceLabel':'ALLEN PDF · Wave Motion (Exercise I partial)',
   'exercise':'ex1','exerciseLabel':'Exercise 1 (partial)','chapter':chapter,
   'subject':'Physics','sourcePdf':PDF,'questions':banks[chapter]}
  (D/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
  idx['chapterCounts']['Physics|'+chapter]+=len(banks[chapter])
 idx['files']=sorted(idx['files']+list(CHAPTERS.values()))
 for f,obj in ((REVIEW,audit),(MANIFEST,manifest),('practice-bank-index.json',idx)):
  (D/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 print('LOCALLY PUBLISHED Wave Motion Exercise I p.6: twelve cards, original match table and interference; production unverified')
if __name__=='__main__':main()
