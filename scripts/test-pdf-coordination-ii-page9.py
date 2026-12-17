#!/usr/bin/env python3
"""Coordination Compounds Exercise II PDF p.9 Q1–12 and printed p.12 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_coordination_ii_page9_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-coordination-compounds-ex2.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-coordination-compounds-allen-pdf-coordination-compounds-ex2.json').read_text())['questions']
key='DDBCCACDDABDABBBDBCADCBDCCCDBCD'
assert len(src)==len(bank)==len(key)==31 and ''.join(q['correct_answer'] for q in src)==key
assert r.COORDINATION_II_PAGE9_KEYS==key[0:12]
rows={1: '1453d8b152b87e665a98d628ba697fa96e5d9c1d5a24cecddfcf12f85c45bf97',
 2: '6421a056e1a5aa3f71034fc8e7808230f03bb7de40364127af1b72b1643331cb',
 3: '1ee3e71b05dca6521ac8e2b2f2b1b0a7ecbe60a9b623ea06052464cd8de9b565',
 4: '8cecdccc738576ca6f8149971a3119ff6c27fe0ca82d62e90c843eb22cf113d3',
 5: 'baff413961e0e139cbc85ae93a924174962a0d99ed44e64c6f2bb996cc7a9d68',
 6: '3c5b35dcf8dec14e0cff7926afcbaaff9fb37e7bd608513be8b70a1ad1339bbb',
 7: 'dcc129740adcc8237c0b63e6fabf59c76c50c18db85e2d6a18921dbc508c4223',
 8: '2c50b2f5935610926a3250efdb87a625b7e9e3cbf7a9494e0642dd5231611a80',
 9: '796982856803b122241dec20158f327d3b815ab8706b37181c36b509700a5693',
 10: '814d581d315cd6b101572a1e22613e2433007c7deae9aa77008d858d74d42bd6',
 11: '1c44b21159cf6c82f0f8778530569223e743b9d4364c620b40898338d94b6ab6',
 12: '46cf4f37daa4ef0958dc73bd21449c3876ddbef167e000723f281cc928b8b779'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==9 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,695,503)
print('PASS Coordination Compounds II p.9: 12 printed rows and complete key grid')
