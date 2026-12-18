#!/usr/bin/env python3
"""Guard Wave Motion Exercise I p.9 twelve source-reviewed pipe/string cards and pluck-mode hold."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE - WAVE MOTION (1).pdf'
REVIEW='pdf-wave-motion-ex1-page9-source-review.json';MANIFEST='pdf-wave-motion-ex1-page9-chapter-manifest.json'
BANKS={'Waves': 'physics-waves-allen-pdf-wave-motion-ex1z08.json'}
FIG_SHA={}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/wave-motion-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex1')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=338 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Waves',133)])
 assert review['transcription_digest']=='937965a2c55101f177b3f22c19ef7cfb389bb47043a0548bd1d605f4fd5f6e1b'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[80] and set(review['held_source_questions'])=={'80'}
 assert len(review['questions'])==manifest['new_questions']==12 and manifest['new_ordered_choices']==48
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Waves':12}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(75,88))-{80} and len({q['id'] for q in byno.values()})==12
 assert manifest['figure_files']==review['figure_sha256']=={}
 assert review['held_source_questions']['80']['chapter']=='Waves' and review['held_source_questions']['80']['printed_key']==k.PRINTED_KEYS[79] and review['held_source_questions']['80']['reason']
 codes=dict(zip(range(75,88),'WM0090 WM0093 WM0094 WM0095 WM0096 WM0098 WM0062 WM0063 WM0067 WM0068 WM0069 WM0070 WM0071'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-wave-motion-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==9 and q['section']=='ex1' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[]
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Wave Motion Exercise I p.9: twelve cards, Q80 pluck-mode hold; production unverified')
if __name__=='__main__':main()
