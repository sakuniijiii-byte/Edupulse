#!/usr/bin/env python3
"""Guard Electrostatics III p.18 7 cards and 1 diagrams."""
from pathlib import Path
import hashlib,importlib.util,json
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='EXERCISE- ELECTROSTATICS  (1).pdf'
REVIEW='pdf-electrostatics-ex1-page5-source-review.json';MANIFEST='pdf-electrostatics-ex1-page5-chapter-manifest.json'
BANKS={'Electric Charges and Fields':'physics-electric-charges-and-fields-allen-pdf-electrostatics-ex1z04.json'}
FIG_SHA={'q29-field-patterns': '0253a51f7b33aa4c50d466f4fcb9bf45043420bc9e2f5ba2ea96e648ae814c74', 'q33-gauss-cylinder': 'f9b173e5327e9422e92409d26428ba98feae038880a14024b3a4578e534a45d7'}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 review=json.loads((D/REVIEW).read_text());manifest=json.loads((D/MANIFEST).read_text());idx=json.loads((D/'practice-bank-index.json').read_text())
 src=next(s for s in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==PDF)
 assert src['sha256']==review['source_sha256']==manifest['source_sha256']
 if (R/'source-pdfs'/PDF).exists():assert sha((R/'source-pdfs'/PDF).read_bytes())==src['sha256']
 spec=importlib.util.spec_from_file_location('keys',R/'scripts/electrostatics-ex1-print-keys.py');k=importlib.util.module_from_spec(spec);spec.loader.exec_module(k)
 assert k.PRINTED_KEYS==next(x for x in src['sections'] if x['exercise']=='ex1')['text_layer_key_candidate']
 assert manifest['bank_files']==list(BANKS.values()) and manifest['chapter_bank_files']==BANKS
 assert len(idx['files'])>=360 and all(idx['files'].count(f)==1 for f in BANKS.values())
 assert all(idx['chapterCounts']['Physics|'+c]>=v for c,v in [('Electric Charges and Fields', 9), ('Electrostatic Potential and Capacitance', 10)])
 assert review['transcription_digest']=='f0be5cd25b954905c4ca812b6c564293f8746ee694798353fb682d64db0c856a'
 assert review['production_verified'] is manifest['production_verified'] is False and manifest['held_questions']==[] and review['held_source_questions']=={}
 assert len(review['questions'])==manifest['new_questions']==9 and manifest['new_ordered_choices']==36
 banks={c:json.loads((D/f).read_text())['questions'] for c,f in BANKS.items()}
 assert {c:len(q) for c,q in banks.items()}=={'Electric Charges and Fields':9}
 assert sha(json.dumps(banks,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==review['transcription_digest']
 byno={q['no']:q for questions in banks.values() for q in questions}
 assert set(byno)==set(range(26,35)) and len({q['id'] for q in byno.values()})==9
 assert len(manifest['figure_files'])==len(review['figure_sha256'])==2
 for name,digest in FIG_SHA.items():
  assert manifest['figure_files'][name]==f'pdf-figures/physics-electrostatics-ex1-{name}.png'
  assert sha((R/'images'/manifest['figure_files'][name]).read_bytes())==digest==review['figure_sha256'][name]
 codes=dict(zip(range(26,35),'ES0030 ES0031 ES0032 ES0033 ES0035 ES0036 ES0037 ES0038 ES0039'.split()))
 for r in review['questions']:
  n=r['printed_number'];q=byno[n]
  assert q['id']==q['qKey']==r['id']==f'physics-electrostatics-pdf-ex1-q{n:03}'
  assert q['sourcePage']==r['pdf_page']==5 and q['section']=='ex1' and q['c']==r['chapter']
  assert q['a']==r['printed_key']==k.PRINTED_KEYS[n-1] and q['acceptedCorrect']==[q['a']-1]
  assert r['publisher_code']==codes[n] and r['scientific_answer_check'] and r['transcribed_from_rendered_print'] is True
  assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
  assert len(q['o'])==len(set(q['o']))==4 and q['lockOrder'] is True
  figs=[manifest['figure_files'][{29:'q29-field-patterns',33:'q33-gauss-cylinder'}[n]]] if n in (29,33) else []
  assert q['img']==r['stem_figures']==figs and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
 print('PASS Electrostatics Exercise I p.5: nine cards, two diagrams; production unverified')
if __name__=='__main__':main()
