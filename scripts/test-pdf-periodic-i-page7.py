#!/usr/bin/env python3
"""Periodic Table Exercise I PDF p.7 Q71–81 and printed p.10 key."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_periodic_i_page7_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-periodic-table-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-classification-of-elements-and-periodicity-allen-pdf-periodic-table-ex1.json').read_text())['questions']
key='CBCBBCACACABCCBBACBBCBDBBADACCABCDABBDDDACACBDCACCDACDBBBCBDACCBCABAACCCBBADBCBBCDCBCBBDADCBCCDCCDCBCDDABAADDA'
assert len(src)==len(bank)==len(key)==110 and ''.join(q['correct_answer'] for q in src)==key
assert r.PERIODIC_I_PAGE7_KEYS==key[70:81]
rows={71: 'd5fbc255f888b9ce31061e0b968525acaa4d90709c1a7f51223b7a72fe37d9fa',
 72: '900f798718d8b66bf0d59305ff6903cb17765517897ce66278d50cb10858cb97',
 73: 'ca23254b262db342384e04ce5e61387592a560ca7afcac4308a680874a37d2db',
 74: '4ad3dac65cbbbff570dacb225c2dcd242b6bc40cc216cca24f31ed535d8d6d57',
 75: '35540a536f5c20dc4d757dbf730874cc873113cd36f9154ff9f41d67a384f206',
 76: '0fd9829625cde0a14d6cee04929c1cedadadbcfd94bcf7a4be57f240ecd2ebec',
 77: 'ce5cae4628ce4587f79bfc64b34747f31d2c4cdc51dbf543434a7386c58542a1',
 78: '7c6aa7ab55bbd4f4397003705eed1b0f2f0836a2bd812fc1f8fef9c7d2f36e2c',
 79: '9d4f6860cd0fb71db90222d9f8ebf54f60be1077079e386ebecf97e8ebc2af53',
 80: '777baa4eecc39aed880ea5722899d48c7bb501fc412f66ec3c766f6be1f9c480',
 81: '44249b53e61fbb73043134b24ba663676ab2ceb1c968005a85c415a4fba0e017'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==7 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['option_figures']
 if n==71:
  assert q['figures']==['Q71_fig1.png'] and b['img']==['pdf-figures/chemistry-periodic-table-ex1-Q71_fig1.png']
  with zipfile.ZipFile(R/'images/chemistry-periodic-table-ex1-figures.zip') as z: raw=z.read('Q71_fig1.png')
  assert hashlib.sha256(raw).hexdigest()=='c9b52675b6d588d760455036d6c429d77a0e484ad406faf66bb25bae6257a7b9'
  assert (R/'images/pdf-figures/chemistry-periodic-table-ex1-Q71_fig1.png').read_bytes()==raw
 else:assert not q['figures'] and b['img']==[]
 assert b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,711,511)
print('PASS Periodic Table I p.7: eleven printed rows and complete key grid')
