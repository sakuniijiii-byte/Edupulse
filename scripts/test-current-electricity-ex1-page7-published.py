#!/usr/bin/env python3
"""Guard Current Electricity I p.7 seven cards and seven source circuits."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page7-source-review.json';MANIFEST='pdf-current-electricity-ex1-page7-chapter-manifest.json'
BANKS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z06.json'}
FIG_SHA={'q48-parallel-box': '894993e9e75d4481a5f75853a7e122e65ce175428f3d830386ee051d894f76c9', 'q49-kirchhoff-loops': 'd4701f46d178571e83c292608058d9b91aa2f33ab472632237b2b5d0380f3dfa', 'q50-branch-bd': '4076c653f7143347f48bff36d532376077c5ec1a288294e32d94421831d86834', 'q51-midpoint-voltmeter': 'e752bdfdb4f8cd39d16a55cc27e2ea75bd58d0ffe96c706f020295c0de53a0b1', 'q52-divider-jg': '89682eac6c864d71913958c78ae67e64b5e87096c5c72eee19e6b28e38e76c51', 'q53-six-parallel-resistors': '576dc451acd53d3c04fc72549b1c58392ba63ab0c3ebd620ea030e180246682c', 'q54-two-r-paths': '2502e58ae4e83fc534d40d69472573dc48b1ab23dec6a72eacc820665a6b8923'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex1')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=387 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Current Electricity',130)])
 assert review['transcription_digest']=='cdf60e6753947eb583e4f9829ed9863fb3438921817605f318c301f03b56cff9'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==7 and manifest['new_ordered_choices']==28
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Current Electricity':7}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(48,55)) and len({q['id'] for q in byno.values()})==7
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==7
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-current-electricity-ex1-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(48,55),'CE0050 CE0051 CE0052 CE0053 CE0054 CE0055 CE0056'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-current-electricity-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==7 and q['section']=='ex1' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{48:'q48-parallel-box',49:'q49-kirchhoff-loops',50:'q50-branch-bd',51:'q51-midpoint-voltmeter',52:'q52-divider-jg',53:'q53-six-parallel-resistors',54:'q54-two-r-paths'}[n]]]
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Current Electricity Exercise I p.7: seven cards, seven circuits; production unverified')
if __name__=='__main__':main()
