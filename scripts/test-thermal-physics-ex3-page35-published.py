#!/usr/bin/env python3
"""Guard Thermal Exercise III p.35 Q11–19 source figures and four ordered Q18 P–V options."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex3-page35-source-review.json';MANIFEST='pdf-thermal-physics-ex3-page35-chapter-manifest.json'
BANKS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex3z02.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex3z02.json',
 'Kinetic Theory of Gases':'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex3z02.json'}
FIG_SHA={'q11-spectra': '4430f9fca38e65c266b9ae000ee6a357a615fc426d17ef890ab8bf41adcbb895', 'q18-opt1': 'c778940d12b9959f05a2d9bbbf86b86b68d7c6e8cdeb78b4a6c6422dd1e4f123', 'q18-opt2': 'ac4b9a9f0d62cfbf726151f6857133b3131872f8259f911b9fe36362d608d5e4', 'q18-opt3': '95cc8742c20df93d5a6007173f558d29d19a82f8b505263de03736c1497c1859', 'q18-opt4': '6d877a338646d0bf846fb770b5aa70a0e36ca7b7c821c0d7b9de3b7afd984769', 'q19-cycle': 'ff84aadb4f06921d080ccc66e6926e3b7a614197dd4cef693aa08feecebec9a3'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex3')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=293 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Thermal Properties of Matter',124),('Thermodynamics',82),('Kinetic Theory of Gases',92)])
 assert review['transcription_digest']=='4eeea09d10c68e7b84129f2d90490e58cd87016c3f667b7f1eb38ced882a517b'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==9 and manifest['new_ordered_choices']==36
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Thermal Properties of Matter':1,'Thermodynamics':3,'Kinetic Theory of Gases':5}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(11,20)) and len({q['id'] for q in byno.values()})==9
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==6
 for name,digest in review['figure_sha256'].items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-thermal-ex3-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest
 assert review['figure_sha256']==FIG_SHA
 codes=dict(zip(range(11,20),'HT0408 HT0409 HT0410 HT0411 HT0413 HT0415 HT0416 HT0417 HT0420'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-thermal-physics-pdf-ex3-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==35 and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files']['q11-spectra']] if n==11 else [manifest['figure_files']['q19-cycle']] if n==19 else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==([[manifest['figure_files'][f'q18-opt{i}']] for i in range(1,5)] if n==18 else [[],[],[],[]])
 print('PASS Thermal Exercise III p.35: nine cards, six graphics and four ordered Q18 figures; production unverified')
if __name__=='__main__':main()
