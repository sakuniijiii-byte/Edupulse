#!/usr/bin/env python3
"""p-Block Exercise I printed pp.5–6 Q46–72 and p.6 answer grid."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_pblock_i_pages5_6_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-p-block-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-p-block-elements-allen-pdf-p-block-ex1.json').read_text())['questions']
key='BBACDDDDACCADBBCBBCABCCCBACDDCCBCADBABDCDCCCDDAABACADAAACBCABBCACACDBCAD'
assert len(src)==len(bank)==len(key)==72 and ''.join(q['correct_answer'] for q in src)==key
assert r.PBLOCK_I_PAGE5_KEYS==key[45:57] and r.PBLOCK_I_PAGE6_KEYS==key[57:72]
rows={46: 'aed81722b267f96d780bc86653f63ba41dbe07a7369be5f68a05cabd96db0fa7',
 47: 'f95fb536bacabfd37ac7f18e91fd31cae104a2ab17ebf4cf7eec99d9ac3faa57',
 48: '3c5833617e0c498e892605a63e722fab5fe2f3c9da7a43f73a916ada2257c2c4',
 49: '06829ea0339aa04f05b74cc781dff62bf2477a7871a7725b91ec7b7b534464f4',
 50: '10182cd512f2f1436a3d0d5ccd2948fd3528a3f328019112b48d2578c163c2d1',
 51: 'c50ad697646ae2e0f18a05c2858e2a44917362420dfa2c677ad38e26a2ca2101',
 52: 'efd0adf72de60ba0371fc9e3361d8bd310a843f391e80b530b501f24e5c425b9',
 53: '9398fe61c3fd1a12a7859fdcc495d5c7062af8eb3f6aa5c8d01965e031c2f657',
 54: '5244b76128680d76640a40ad007001b4abac37522274272d8942aed36c4155c7',
 55: 'e6aba3c0d582c9a84f005965ac3bdfb223681616f02926df209fd7b55fcb081b',
 56: '60e95dd6dea585d96dbe6d0e60152ec1cc60f99aaca58e83fd4d7581b0e6d7f8',
 57: '3493d0936e457bee4c1af4479938aa750983bd648427c1b8c87c2987bcc525fa',
 58: '810514568f6a34ba405f314901a4c060d7cdf487be249a31cf7c80f0d5f38927',
 59: '1fc132fee006aabd2961fdbd4a494ab1fdd951f7d53013cb487c7a1365582480',
 60: '5e49e9168c117ab0bc17d24904a06beb259834888919cc1a9573b6e172a9821c',
 61: 'ba8f26c6198161cd964f44f48360ca7e181adc02afdf55b1f363d66d09011cca',
 62: '02a835be9f00c217603ce5f2c70b92ca2ec059cd662510e0d7e58b68d9565342',
 63: 'c49f10c4c8b6ff76c9926d8cf28174305fa6ea6a0ba91a905f0acae9a0e0751d',
 64: 'fd400174225f60e25d74f7237fefced1731a54a936f59748a59fd6996167875c',
 65: '3d1f5db5b30b9e99ed3980197b3d8439797392209e6d040039d052a40a940951',
 66: '9eb38e5a71db87d47c3350947f70444aff1cf1055622eb90516c7d54797e2ac2',
 67: '3104a6cb7dd64f452dfaf520517f4fb354c5f09b871dc279d34cd79bc73bee8c',
 68: '69e3e4afcf2f36b5f203265a834dbad7ed89165f0b6b00f40d294205166086d6',
 69: '314f4385f2eca675a1dd7167f948e04ac76a0c2482445395a71a42de28456c05',
 70: '75c5c2783de6be8189d45772c518f1a39251822b9db20753611d34812bf6f709',
 71: 'f5bab4d8e93b0a07f1d45f22582e556a78f76e365321f6734fa74c18505e46fa',
 72: '11e8e50eed157e9ed5178fb79bbf3d20313f97e24b366fefea3a23f971ced333'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==(5 if n<=57 else 6) and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures'] and b['img']==[]
 assert b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,707,511)
print('PASS p-Block I pp.5–6: 27 printed rows, full key and noble-gas ion charges')
