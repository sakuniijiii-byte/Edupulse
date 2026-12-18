#!/usr/bin/env python3
"""Guard Current Electricity I p.11 five cards, Q81/Q83 held and three source panels."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page11-source-review.json';MANIFEST='pdf-current-electricity-ex1-page11-chapter-manifest.json'
BANKS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z10.json'}
FIG_SHA={'q79-four-circuits': '9876c3bf42096848d93a6755e292b686f808a289a5fc3210a8e0f4dbb286d15d', 'q80-four-arrangements': 'e191f8ef297abfb8e7b249b117e20acd6e117471456e36cd98865d6080fc0f54', 'q84-four-supply-circuits': 'f73eabdf44698eda2c7d2882ae276a6b260b1478c0e01944848524593b850040'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex1')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=391 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Current Electricity',158)])
 assert review['transcription_digest']=='68ec21628172631f49fe8de06dd28612bbbb88667c1a54d92b21fc53745d6905'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[81,83] and set(review['held_source_questions'])=={'81','83'} and all('resistance' in x['reason'] for x in review['held_source_questions'].values())
 assert len(review['questions'])==manifest['new_questions']==5 and manifest['new_ordered_choices']==20
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Current Electricity':5}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(79,86))-{81,83} and len({q['id'] for q in byno.values()})==5
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==3
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-current-electricity-ex1-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(79,86),'CE0080 CE0081 CE0082 CE0083 CE0084 CE0085 CE0087'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-current-electricity-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==11 and q['section']=='ex1' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{79:'q79-four-circuits',80:'q80-four-arrangements',84:'q84-four-supply-circuits'}[n]]] if n in (79,80,84) else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Current Electricity Exercise I p.11: five cards, Q81/Q83 held, three panels; production unverified')
if __name__=='__main__':main()
