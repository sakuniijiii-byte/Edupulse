#!/usr/bin/env python3
"""Guard Current Electricity II p.18 six cards and four source diagrams."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- CURRENT ELECTRICITY (1).pdf'
REVIEW='pdf-current-electricity-ex2-page18-source-review.json';MANIFEST='pdf-current-electricity-ex2-page18-chapter-manifest.json'
BANKS={'Current Electricity':'physics-current-electricity-allen-pdf-current-electricity-ex2z04.json'}
FIG_SHA={'q24-triangle-mesh': '88332d5f82e1e00d47b9fa9776fe0fa03127503f9a88a2b3998215b9abe59917', 'q26-matching-table': 'e59a85e2ee28cae090a3ad29df1851433671806f8936aa9725509428bfb9df81', 'q28-current-divider': '4e3a998512acbbe3c333c66b8c6fdb710898d66bea8e0ea9e0c4f46bdee74d34', 'q29-bulb-bridge': 'dc0abe2740b91687ee67c8e9878b44c02410517b36f78950af0b7cef83f96c4f'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/current-electricity-ex2-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex2')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=378 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Current Electricity',58)])
 assert review['transcription_digest']=='d8b873f3ccdde781e3cd7c2c298a2eb7f79488bae5867c478004fa0bab95d0a0'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==6 and manifest['new_ordered_choices']==24
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Current Electricity':6}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(24,30)) and len({q['id'] for q in byno.values()})==6
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==4
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-current-electricity-ex2-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(24,30),'CE0258 CE0259 CE0260 CE0261 CE0263 CE0264'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-current-electricity-pdf-ex2-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==18 and q['section']=='ex2' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{24:'q24-triangle-mesh',26:'q26-matching-table',28:'q28-current-divider',29:'q29-bulb-bridge'}[n]]] if n in (24,26,28,29) else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Current Electricity Exercise II p.18: six cards, four source diagrams; production unverified')
if __name__=='__main__':main()
