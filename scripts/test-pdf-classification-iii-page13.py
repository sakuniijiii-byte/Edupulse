#!/usr/bin/env python3
"""Classification Exercise III p.13 Q27–28 and all printed answer cells."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('overrides',R/'scripts/pdf_classification_iii_page13_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-classification-and-nomenclature-ex3.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-general-organic-chemistry-allen-pdf-classification-and-nomenclature-ex3.json').read_text())['questions']
assert len(src)==len(bank)==len(r.CLASSIFICATION_III_PRINTED_KEY)==28
assert ''.join(q['correct_answer'] for q in src)==r.CLASSIFICATION_III_PRINTED_KEY
assert r.CLASSIFICATION_III_PRINTED_KEY[26:]=='CC'
assert r.CLASSIFICATION_III_PAGE13_PANELS[27]==[(92,110,224,166),(92,198,236,241),(92,272,196,291),(92,323,222,380)]
rows={27:'156d182b2c730c5bd550e0785d9268858f5d74fded2b7283a27e6603050f7797',
      28:'2b5ee4b9981b7d0bbf288f6fd78c6617a4854a0a5c01d36c34171afcc68ec1d6'}
figures={
 'Q27_fig1.png':'9e0ac80d82760f1c98824895d13e66e3fec454da0d851734fb185a9e977f3bd0',
 'Q27_fig2.png':'34ace5d97c18363f96e15b06df081dbc2e7f9f8d5961579cbd5bea0b284ffada',
 'Q27_fig3.png':'17d44ffde6e4094a8bbd40e2ce517d797304900cc7cebd2ba992da0b0c8344bd',
 'Q27_fig4.png':'972fb4f24276817ced722ec8e5f95303685bcbae242b065c5241e54172232fe9',
 'Q28_fig1.png':'cf4ecdfa5a6d0c69b160679a42024bd9641d473fb25d8f02bdf0b86bf8402583',
 'Q28_fig2.png':'cedf9717058968d40842b48440f6a09d4286cad9fd4c73ec5afc783086a44478',
 'Q28_fig3.png':'160b1ba0330ba258198850c76e4554e4ef9f039a9268e02a6444795484983210',
 'Q28_fig4.png':'58edb9110c8ce22ce96b867b816e74b89c4058160cbfd3ec17fe14cc7fce055b',
}
with zipfile.ZipFile(R/'images/chemistry-classification-and-nomenclature-ex3-figures.zip') as z:
 for n,digest in rows.items():
  q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][letter] for letter in 'ABCD']]
  assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
  assert q['page']==b['sourcePage']==13 and q['question_number']==b['no']==n
  assert q['correct_answer']=='C' and b['a']==3 and b['acceptedCorrect']==[2] and [b['q'],*b['o']]==text
  assert q['question_text']==r.CLASSIFICATION_III_PAGE13_STEMS[n]
  assert tuple(q['options'][letter] for letter in 'ABCD')==r.CLASSIFICATION_III_PAGE13_OPTIONS[n]
  assert q['figures']==[f'Q{n}_fig{i}.png' for i in range(1,5)]
  assert q['option_figures']=={letter:[f'Q{n}_fig{i}.png'] for i,letter in enumerate('ABCD',1)}
  assert b['img']==[] and b['optionImages']==[[f'pdf-figures/chemistry-classification-and-nomenclature-ex3-Q{n}_fig{i}.png'] for i in range(1,5)]
  for f in q['figures']:
   raw=z.read(f)
   assert hashlib.sha256(raw).hexdigest()==figures[f],f
   assert (R/'images/pdf-figures'/f'chemistry-classification-and-nomenclature-ex3-{f}').read_bytes()==raw
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,695,503)
print('PASS Classification III p.13 Q27–28: complete printed key and eight separately assigned compounds')
