#!/usr/bin/env python3
"""Guard Current Electricity II p.20 seven cards and five source diagrams."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex2-page20-source-review.json';MANIFEST='pdf-current-electricity-ex2-page20-chapter-manifest.json'
BANKS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex2z06.json'}
FIG_SHA={'q37-ohmic-graphs': 'e41a2db9a3cf43702a07e25f880d234ea283c69f5568ad170ee29892e64fa7cd', 'q38-meter-bridge': '1d810c674e4dab95f66e25390c2131e84fe4609214c12fa7f8aba75b971aeac0', 'q40-infinite-ladder': 'afeb79554207bb07b1fed06c79793a4d8f94e0daeb49b9a4cd17f80564751e38', 'q42-opposing-emfs': '289d35e4dbc12577d12445342f63b0aaba8b246145a72963f721a7aa12724e5a', 'q43-null-galvanometer': '4e7d4eaf16b18964605e68b134552a2f0a50e0face40560b0258a596a097e69e'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex2')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=380 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Current Electricity',72)])
 assert review['transcription_digest']=='c81b5a2e62ef69fdcf4f5ef8644010f50f19879543f69a222ed9c8329e622254'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Current Electricity':7}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(37,44)) and len({q['id'] for q in byno.values()})==7
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==5
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-current-electricity-ex2-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(37,44),'CE0272 CE0274 CE0275 CE0276 CE0277 CE0279 CE0280'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-current-electricity-pdf-ex2-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==20 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{37:'q37-ohmic-graphs',38:'q38-meter-bridge',40:'q40-infinite-ladder',42:'q42-opposing-emfs',43:'q43-null-galvanometer'}[n]]] if n in (37,38,40,42,43) else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Current Electricity Exercise II p.20: seven cards, five source diagrams; production unverified')
if __name__=='__main__':main()
