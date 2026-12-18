#!/usr/bin/env python3
"""Guard Current Electricity I p.8 six cards and six source circuits."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page8-source-review.json';MANIFEST='pdf-current-electricity-ex1-page8-chapter-manifest.json'
BANKS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z07.json'}
FIG_SHA={'q55-switches': '06f78f8cdded490705301f8a688b849f0f62c2db62202cbf6e62b91b331fbbf3', 'q56-bridge-switch': 'a96cf5659a24a0998fff165edafa40dd22d93f1581890f71167751e322e9b444', 'q57-six-ten-ohm': '3ab9bb4881b993ffb02af8009551e429a8dd37fbcc74037df55c038dcd71a8db', 'q58-five-r-network': 'ca97a47f56cac03064d628ab96496dbb369e26529a3b3cb8666a5079f19d9fa7', 'q59-bridge-balance': 'b9648af764d2f82e177422d676b1bb47889f0b14c1682b560f64d41f66bad3c6', 'q60-seven-resistors': '2dced5fa662b5b15c276e3dc67e6f72f84a9f8e93856a1ea40c0473102f6b570'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex1')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=388 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Current Electricity',136)])
 assert review['transcription_digest']=='84ab1b7558edaa233f83370491df8b020335a9ec51e8ae9f2449f5e8235afcc0'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==6 and manifest['new_ordered_choices']==24
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Current Electricity':6}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(55,61)) and len({q['id'] for q in byno.values()})==6
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==6
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-current-electricity-ex1-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(55,61),'CE0057 CE0058 CE0059 CE0060 CE0061 CE0062'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-current-electricity-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==8 and q['section']=='ex1' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{55:'q55-switches',56:'q56-bridge-switch',57:'q57-six-ten-ohm',58:'q58-five-r-network',59:'q59-bridge-balance',60:'q60-seven-resistors'}[n]]]
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Current Electricity Exercise I p.8: six cards, six circuits; production unverified')
if __name__=='__main__':main()
