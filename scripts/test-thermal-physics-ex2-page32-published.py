#!/usr/bin/env python3
"""Guard Exercise II p.32 source-locked Q59–68, gas diagram and Work/Energy route."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- THERMAL PHYSICS (1).pdf'
REVIEW='pdf-thermal-physics-ex2-page32-source-review.json';MANIFEST='pdf-thermal-physics-ex2-page32-chapter-manifest.json'
BANKS={'Thermal Properties of Matter':'physics-thermal-properties-of-matter-allen-pdf-thermal-ex2z07.json',
 'Kinetic Theory of Gases':'physics-kinetic-theory-of-gases-allen-pdf-thermal-ex2z07.json',
 'Thermodynamics':'physics-thermodynamics-allen-pdf-thermal-ex2z07.json',
 'Work, Energy and Power':'physics-work-energy-and-power-allen-pdf-thermal-ex2z01.json'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/thermal-physics-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex2')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=286 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Thermal Properties of Matter',118),('Kinetic Theory of Gases',86),('Thermodynamics',76),('Work, Energy and Power',105)])
 assert review['transcription_digest']=='a705d5d64fc1c21c4b6ad57a2e216c368c1f10d7f168c0a0160a70ab35de9380'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==10 and manifest['new_ordered_choices']==40
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Thermal Properties of Matter':2,'Kinetic Theory of Gases':4,'Thermodynamics':3,'Work, Energy and Power':1}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(59,69)) and len({q['id'] for q in byno.values()})==10
 assert manifest['figure_files']=={'60':'pdf-figures/physics-thermal-ex2-q60-paths.png'}
 assert sha((R/'images'/manifest['figure_files']['60']).read_bytes())==review['figure_sha256']['60']=='1daae52b4f7512769ec4e9329bdf15a1f00d8296880e936ef21eb35c25b54dc6'
 codes=dict(zip(range(59,69),'HT0519 HT0520 HT0521 HT0522 HT0523 HT0524 HT0525 HT0526 HT0527 HT0528'.split()))
 assert byno[61]['c']=='Work, Energy and Power'
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-thermal-physics-pdf-ex2-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==32 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][str(n)]] if str(n) in manifest['figure_files'] else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Thermal Exercise II p.32: ten cards, source graph and Work/Energy route; production unverified')
if __name__=='__main__':main()
