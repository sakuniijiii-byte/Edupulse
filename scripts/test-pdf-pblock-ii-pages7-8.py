#!/usr/bin/env python3
"""p-Block Exercise II printed pp.7–8 Q1–20 and p.6 answer grid."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_pblock_ii_pages7_8_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-p-block-ex2.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-p-block-elements-allen-pdf-p-block-ex2.json').read_text())['questions']
key='CBDBBADAACADCBBACCADBCCABABBCBABD'
assert len(src)==len(bank)==len(key)==33 and ''.join(q['correct_answer'] for q in src)==key
assert r.PBLOCK_II_PAGE7_KEYS==key[:12] and r.PBLOCK_II_PAGE8_KEYS==key[12:20]
rows={1: 'd107438ffe097825d02ede57b71cb8ac16adba555af1e8b89cd18d009c13a9ef',
 2: '6ad8568a051239b8d7d95ae3c3730eeb7baf2d2de63d5647dee88788d6dc498d',
 3: '7af7f637893adf9619937169870a3b6a73890404ab4276dfd484d294b079ee9b',
 4: '900bec6f98609c4e764ef8d53b50a23a82b5d5a3e12401feb97263b62216681b',
 5: '774473d78849ece0d0ef532cc962b9020662e1d9b33ce55f147b15784bacd4e9',
 6: '5d6b8890eecdc3de8798482bd4cc6ab8e4ed830f06fc36abf55585654ed55f82',
 7: '3dfa647f3c3e688cd1f6262de782c4580190ace110534d97685a41d382f3c806',
 8: 'c081afd0e75740b78ed1ecbcd2227a0b8e00351a534c69da699fd487c8c5f755',
 9: '7f95f99e6707a0d439182a061540c939a1fd9f55cefa881d91140b608e4e4f64',
 10: 'ab59f965c22f8ef5ee29e74b833372d20c05ce73c62b95c23646fb433e1b65d0',
 11: '5773110afa512c27e54f6c822f8ee92432ad1b73d6e5ea31e3a7698a320d1bbc',
 12: '25c670208850f1863e20e6ecc0b61c598af88b06ef0f8655c91b33eaa44bdcc1',
 13: '0833e94567ee30896cb036dce84ae7a2c604a046546052ff39c950bef4f7bdca',
 14: 'aa2747efcd0a0fb495ba9e63c09e7abf62758a164351f6aeb243d83839012fb9',
 15: '695fa391f8e38842a84cf267b9b8108a694ca939823d9a6d6be176764b0797f0',
 16: '1ed6938954c8c888d8e8d55a4fd985589433905efca5d6c9562a96d00c063aef',
 17: '435c1880f147ce8a4d4005b70e8c4882108d6983fe1b5ee89c3abdcf568a1eec',
 18: 'f5d2a3c1e16ad97b10394d50c6503ef50e7d2bd84c83fac30f0cb52203ba2f59',
 19: 'b932489eac14263a7e29f09c70621abb694a1cd82bdb594d8accabbed2d7563d',
 20: '0240db8a519a9bb859d271f1e7597908fe47ccecdc3d1ebafa72dcc8a3d10ad7'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==(7 if n<=12 else 8) and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures'] and b['img']==[]
 assert b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,710,511)
print('PASS p-Block II pp.7–8: twenty printed rows, full answer grid and ionic formulas')
