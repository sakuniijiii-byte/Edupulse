#!/usr/bin/env python3
"""Guard Current Electricity II p.17 six cards, Q20 held and five source diagrams."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex2-page17-source-review.json';MANIFEST='pdf-current-electricity-ex2-page17-chapter-manifest.json'
BANKS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex2z03.json'}
FIG_SHA={'q17-mismatched-bridge': '2c532d164f9ae1d1c0e37867e60dcb533e12933c68d016f6ccd543a81bb49f8d', 'q18-meter-bridge-swap': '655ba3941038bf51a43958e68460ff758d3192ad81c247982051eb176f96ffe9', 'q20-resistivity-graphs': 'aec8dc574fb7c758a6f559e4b61765ef39afd1fe06d0a952b0a9bd317a1edf18', 'q22-opposing-cells': '7747e2726f5f71da5d3e4148a14f64ebf69f0d50d1687fc99c148788c79ab62e', 'q23-kirchhoff-loop': 'c5fa700dc6b3b7c272472596a93deaaf9f0539138316e202953dc4fd9682d2a7'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex2')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=377 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Current Electricity',52)])
 assert review['transcription_digest']=='45d56c520e265af3894f3fbcffbeacfa99aef5f4048b532028b6acc3e02fcfea'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[20] and set(review['held_source_questions'])=={'20'} and 'linear' in review['held_source_questions']['20']['reason']
 assert len(review['questions'])==manifest['new_questions']==6 and manifest['new_ordered_choices']==24
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Current Electricity':6}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(17,24))-{20} and len({q['id'] for q in byno.values()})==6
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==5
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-current-electricity-ex2-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(17,24),'CE0250 CE0251 CE0253 CE0254 CE0255 CE0256 CE0257'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-current-electricity-pdf-ex2-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==17 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{17:'q17-mismatched-bridge',18:'q18-meter-bridge-swap',22:'q22-opposing-cells',23:'q23-kirchhoff-loop'}[n]]] if n in (17,18,22,23) else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Current Electricity Exercise II p.17: six cards, Q20 held, five source diagrams; production unverified')
if __name__=='__main__':main()
