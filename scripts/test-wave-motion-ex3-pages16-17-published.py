#!/usr/bin/env python3
"""Guard Wave Motion Exercise III pp.16–17 seventeen cards and erroneous double-key hold."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - WAVE MOTION (1).pdf'
REVIEW='pdf-wave-motion-ex3-pages16-17-source-review.json';MANIFEST='pdf-wave-motion-ex3-pages16-17-chapter-manifest.json'
BANKS={'Waves': 'physics-waves-allen-pdf-wave-motion-ex3z02.json'}
FIG_SHA={}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-motion-ex3-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex3')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=328 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Waves',27)])
 assert review['transcription_digest']=='a7fc8424310920967bff7c3cbb73c9928b71ba70fa6da207a3b37948082226d6'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[12] and set(review['held_source_questions'])=={'12'}
 assert len(review['questions'])==manifest['new_questions']==17 and manifest['new_ordered_choices']==68
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Waves':17}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(11,29))-{12} and len({q['id'] for q in byno.values()})==17
 assert manifest['figure_files']==review['figure_sha256']=={}
 assert review['held_source_questions']['12']['chapter']=='Waves'
 assert review['held_source_questions']['12']['printed_key']==k.PRINTED_KEYS[11]==[2,3] and review['held_source_questions']['12']['reason']
 codes=dict(zip(range(11,29),'WM0190 WM0192 WM0193 WM0194 WM0204 WM0206 WM0208 WM0210 WM0133 WM0138 WM0140 WM0141 WM0142 WM0143 WM0145 WM0148 WM0149 WM0150'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-wave-motion-pdf-ex3-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==(16 if n<=20 else 17) and q['section']=='ex3' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[]
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Wave Motion Exercise III pp.16–17: seventeen cards, Q12 held; Exercise III reviewed; production unverified')
if __name__=='__main__':main()
