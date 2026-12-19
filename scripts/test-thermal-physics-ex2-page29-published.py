#!/usr/bin/env python3
"""Guard Exercise II p.29 source-locked Q28–37, two diagrams and duplicate/escape-speed holds."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex2-page29-source-review.json';MANIFEST='pdf-thermal-physics-ex2-page29-chapter-manifest.json'
BANKS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex2z04.json',
 'Kinetic Theory of Gases':'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex2z04.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex2z04.json'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex2')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=276 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Thermal Properties of Matter',111),('Kinetic Theory of Gases',74),('Thermodynamics',69)])
 assert review['transcription_digest']=='477d0e33ff0902f45a93e49ccf489ffed490cb67e286139a73ac9f08c35046bf'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[30,36] and set(review['held_source_questions'])=={'30','36'}
 assert len(review['questions'])==manifest['new_questions']==8 and manifest['new_ordered_choices']==32
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Thermal Properties of Matter':2,'Kinetic Theory of Gases':1,'Thermodynamics':5}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(28,38))-{30,36} and len({q['id'] for q in byno.values()})==8
 assert manifest['figure_files']=={'28':'pdf-figures/physics-thermal-ex2-q28-processes.png',
                                '34':'pdf-figures/physics-thermal-ex2-q34-vt.png'}
 for n,digest in [('28','0d06605a48162d2e2efd1f2c78750cacac14dfd00b101998ccf663467b0556ef'),
                  ('34','0b0ef766ead1697c4cc69233a4eae2a1ce928bd7283eb18a2be48b839ec2e093')]:
  assert sha((R/'images'/manifest['figure_files'][n]).read_bytes())==review['figure_sha256'][n]==digest
 assert review['held_source_questions']['30']['printed_key']==1 and 'Q8' in review['held_source_questions']['30']['reason']
 assert review['held_source_questions']['36']['printed_key']==2 and 'escape speed' in review['held_source_questions']['36']['reason']
 codes=dict(zip(range(28,38),'HT0370 HT0371 HT0372 HT0373 HT0378 HT0379 HT0380 HT0381 HT0382 HT0496'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-thermal-physics-pdf-ex2-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==29 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][str(n)]] if str(n) in manifest['figure_files'] else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Thermal Exercise II p.29: eight cards, two figures, Q30/Q36 held; production unverified')
if __name__=='__main__':main()
