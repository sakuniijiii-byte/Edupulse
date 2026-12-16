#!/usr/bin/env python3
"""Printed Classification Exercise II p.9 Q16–17, entire 17-cell grid."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('overrides',R/'scripts/pdf_classification_ii_page9_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-classification-and-nomenclature-ex2.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-general-organic-chemistry-allen-pdf-classification-and-nomenclature-ex2.json').read_text())['questions']
keys='BADDCDBACAADDAABB'
rows={
 16: 'bc0a64c5c757e137d537756e908280734931c60ed28d71fab44f7379dedc8b46',
 17: '0c0c4f078ad7c93e47ec999ea0343577223e0e3500c5ac4f68f4b44c3765a75a',
 }
assert len(src)==len(bank)==17 and keys==r.CLASSIFICATION_II_PRINTED_KEY
assert ''.join(q['correct_answer'] for q in src)==keys and set(rows)=={16,17}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1]
 text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==9 and q['question_number']==b['no']==n,n
 assert q['correct_answer']==keys[n-1] and b['a']=='ABCD'.index(keys[n-1])+1,n
 assert b['acceptedCorrect']==[b['a']-1] and [b['q'],*b['o']]==text,n
 assert q['figures']==(['Q17_fig1.png'] if n==17 else None) and not q['option_figures'],n
 assert b['img']==(['pdf-figures/chemistry-classification-and-nomenclature-ex2-Q17_fig1.png'] if n==17 else []),n
 assert b['optionImages']==[[],[],[],[]],n
assert src[16]['question_text']==r.CLASSIFICATION_II_Q17_STEM
assert r.CLASSIFICATION_II_Q17_COMPOUND==(333,88,466,154)
with zipfile.ZipFile(R/'images/chemistry-classification-and-nomenclature-ex2-figures.zip') as z:
 raw=z.read('Q17_fig1.png')
 assert hashlib.sha256(raw).hexdigest()=='343cd2f745d1fde75eb4241db0b4545c2e36fead8605e6eb611a3291e326c24e'
 assert 'Q17_fig2.png' not in z.namelist()
 assert (R/'images/pdf-figures/chemistry-classification-and-nomenclature-ex2-Q17_fig1.png').read_bytes()==raw
assert not (R/'images/pdf-figures/chemistry-classification-and-nomenclature-ex2-Q17_fig2.png').exists()
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,710,511)
print('PASS Classification II p.9 Q16–17, complete printed 17-answer grid and whole aryl-alkene image')
