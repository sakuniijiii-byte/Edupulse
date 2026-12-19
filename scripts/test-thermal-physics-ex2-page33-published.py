#!/usr/bin/env python3
"""Guard Exercise II p.33 final Exercise II Q69–71, source P–V cycle and keys."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex2-page33-source-review.json';MANIFEST='pdf-thermal-physics-ex2-page33-chapter-manifest.json'
BANKS={'Kinetic Theory of Gases':'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex2z08.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex2z08.json'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex2')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=288 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Kinetic Theory of Gases',87),('Thermodynamics',78)])
 assert review['transcription_digest']=='e398ef949a8b911fffce3aa0f939c7c01e1fe571e9d515cadc5fb7b213bab5fc'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==3 and manifest['new_ordered_choices']==12
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Kinetic Theory of Gases':1,'Thermodynamics':2}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(69,72)) and len({q['id'] for q in byno.values()})==3
 assert manifest['figure_files']=={'70':'pdf-figures/physics-thermal-ex2-q70-cycle.png'}
 assert sha((R/'images'/manifest['figure_files']['70']).read_bytes())==review['figure_sha256']['70']=='aa47a0669c32d101439af3f337c0dda09495bc37da0168d6cd2a74b4dabbb538'
 codes=dict(zip(range(69,72),'HT0529 HT0530 HT0531'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-thermal-physics-pdf-ex2-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==33 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][str(n)]] if str(n) in manifest['figure_files'] else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Thermal Exercise II p.33: three final Exercise II cards, source graph; production unverified')
if __name__=='__main__':main()
