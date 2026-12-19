#!/usr/bin/env python3
"""Guard Current Electricity I p.6 nine cards and nine source circuits."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex1-page6-source-review.json';MANIFEST='pdf-current-electricity-ex1-page6-chapter-manifest.json'
BANKS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex1z05.json'}
FIG_SHA={'q39-unequal-ladder': '25c4dddd6e46ed5fb759888f39b6038d929d4de860bdb6c65dc862e25c7c928f', 'q40-short-circuit-chain': '93ab72bbb0a81ced7841e429655966c0b2cf996ffac4bb082dbc3f4314b44189', 'q41-resistor-network': '1657ce4200ce865c747da9517b81eef889b4d87737aef08d33d650fddb7d9d09', 'q42-parallel-choice': '5d2b07bf072378731af9cab80b350122d9854828098edd020b738ee01463a1fe', 'q43-directed-diamond': 'bc7831f96c6026c598bfb08b913fa829850d6cea544d0c53011eb9d574fe8893', 'q44-diamond-xy': 'de7211a4d8fe3efcbdff82efdd79d6a8e1fdb17a728c37abbab6992230192d03', 'q45-branch-ammeter': '7f5aca76fc53f97fd0cf617a318c0fc31a3f2cf76d08af6029bc673f6a994769', 'q46-parallel-resistors': '4c95043ab1e1a342dd9ab51ef1ddd38de6096f57ddc56a67d1c05106b523ed74', 'q47-battery-resistors': 'e2f41d3ed4335e8bb201d049d15fa57a99796d5d3cf14e0201849dd860b5de29'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex1')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=386 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Current Electricity',123)])
 assert review['transcription_digest']=='f7edea27f99b428a70842a5a57b47032f61873d875024bb3e87a2a80b92e3983'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==9 and manifest['new_ordered_choices']==36
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Current Electricity':9}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(39,48)) and len({q['id'] for q in byno.values()})==9
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==9
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-current-electricity-ex1-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(39,48),'CE0041 CE0042 CE0043 CE0044 CE0045 CE0046 CE0047 CE0048 CE0049'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-current-electricity-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==6 and q['section']=='ex1' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{39:'q39-unequal-ladder',40:'q40-short-circuit-chain',41:'q41-resistor-network',42:'q42-parallel-choice',43:'q43-directed-diamond',44:'q44-diamond-xy',45:'q45-branch-ammeter',46:'q46-parallel-resistors',47:'q47-battery-resistors'}[n]]]
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Current Electricity Exercise I p.6: nine cards, nine circuits; production unverified')
if __name__=='__main__':main()
