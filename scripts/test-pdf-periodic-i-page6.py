#!/usr/bin/env python3
"""Periodic Table Exercise I PDF p.6 Q55–70 and printed p.10 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_periodic_i_page6_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-periodic-table-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-classification-of-elements-and-periodicity-allen-pdf-periodic-table-ex1.json').read_text())['questions']
key='CBCBBCACACABCCBBACBBCBDBBADACCABCDABBDDDACACBDCACCDACDBBBCBDACCBCABAACCCBBADBCBBCDCBCBBDADCBCCDCCDCBCDDABAADDA'
assert len(src)==len(bank)==len(key)==110 and ''.join(q['correct_answer'] for q in src)==key
assert r.PERIODIC_I_PAGE6_KEYS==key[54:70]
rows={55: '07a38209b869d382c88f594540a9c514c63d0c4a0c6ffc35940747028fd7f208',
 56: '80a4542dfc3b6ad42e65a17e0d6969c6f656a406620f1dcfa4cf37c631935897',
 57: '15914efa2c310a8ffab3f39d26038cd205da9ffba2d70516a44221fc2ae3ce81',
 58: '57016be39754c7ef712ec74d433fa60abb127abec51bd66cf633c83346af40e9',
 59: '72bd32042a34046dc90de84450fa293703eb39ae84779906d3bf9bf60833dce0',
 60: '7d1a3c0e6c08b2cde17fcf0491a3380578a495343fb58dfb458b3fbd4657a419',
 61: '0f6a2347421960fb0e217c02b01b210ba869ab86b3bce748fdf1555218edc16e',
 62: 'a4f53bf6136bfccc110ff462b8f23d6757c4e0d3cc2171ce78f1f136a7bfa6d1',
 63: '8c2b8c597e3fcbe516f7a91b0f889aacba071e5b6551dca840d4d76b9ad4e8ae',
 64: '0c5e3b9ac5ad92fd1aed3e71ff04a7c30798f5505ec21f74457a5b46f592cacc',
 65: '001c7ed6d72b18a4a0aa2fc6e23683fef4399e9b56af9133a3028342402fd69b',
 66: 'cf8945ccd366806bbcaab87eb9fcd7c5ec27d3fce9c75e8770a9bf153c938d67',
 67: '83259ac255de5d4ddee75d1d205d510e13e15eabd5925f313eb63860238d7492',
 68: 'da35e273b99adbf5ec2ae94260d03883f2426182194c1d5cd00b54859d75f538',
 69: '1b53035c5dfe434a5b43cc93dbe168961d786658b2283f61edeb569f8f9a9099',
 70: 'df0beedaab8c7eafc3671e877a8d96c9fd17d7c8e464da953dc96a1d157faae3'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==6 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,685,500)
print('PASS Periodic Table I p.6: sixteen printed rows and complete key grid')
