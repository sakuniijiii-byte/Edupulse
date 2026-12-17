#!/usr/bin/env python3
"""Pinned printed rows, p.18 answer grid and five visually reviewed diagrams for Coordination III."""
import hashlib, importlib, json
from pathlib import Path
R = Path(__file__).resolve().parents[1]
src = json.loads((R/'data/chemistry-coordination-compounds-ex3.json').read_text())['questions']
bank = json.loads((R/'data/chemistry-coordination-compounds-allen-pdf-coordination-compounds-ex3.json').read_text())['questions']
import sys
sys.path.insert(0,str(R/'scripts'))
from pdf_coordination_iii_page18_overrides import COORDINATION_III_PRINTED_KEY
assert len(src)==len(bank)==len(COORDINATION_III_PRINTED_KEY)==64
assert ''.join(q['correct_answer'] for q in src)==COORDINATION_III_PRINTED_KEY
ROWS = {1: 'eeba30fd8f7d834db6b9d4fac8ea068c0e0da37954abd53423345c49f0cd79ad', 2: '8bbd58595ec2b678d510bf0a322e797985d460b8bb9dec8f536c3e3ccb0cff29', 3: '112c0c5ecabb23d32b641293d378737f3d832694c30f0682416d16adaffc22b7', 4: '71a39146da1576a10c1e3a1c79169f848225f6f25d488200c749b6e4b717f1ca', 5: '4b06625501754d29efa2eb04b466a1c053e50cc6dc6a5471b682b217a8290e08', 6: 'b90e5bfddba87239462667a2eedbe38d7a220777197ca400f9d7cc3fc28baf7a', 7: 'b8091544c3dc815ca5b77a934dc8a2dc18b81d23b4cf3ace9b50f072ea53fc22', 8: 'e8d8850e96209b305947324241bd0520bd7f62c850232ba5e6128c366b5bd511', 9: '91cac7c21ddd35d0885f9b166984a93326fcdcc0b523d5db6a5150283a3efbcf', 10: '713b911aad4fabd73d57d752d7632b92bb0f7146aa74a44cb3244604fbffde79', 11: 'e8694b570b543f760816f077ec0728acd399bcce1eace40238d9edc83cb72a1c', 12: '1d976f26f00e4ddc65b659a80312934fa2b203a57ac4f4675c430cad897100d7', 13: '58ee50af3e6067faa0c4c5f248a3b6b435318033039c4e214d01529070d14eb2', 14: '474a478795bc867782ce20431152764bacadc89bf424a2c26b0362a972b0e6ad', 15: '4b7628867b054cfa1be3947ff38a0c00bf2b93128703d14dc9b593fb8454623c', 16: 'c74f33755fcd937f967c8faa4114275fd1fa9100a4ecdd9dac66a68f829c24c4', 17: '4fbbd37c9085cb2a03900a5cb6bbc5f550777f61d39353fd345ea31d63e9f9fd', 18: '43915e69d2eef7e494551dcc82ccecdadfefbaedcf07c14412e950d47a697dcd', 19: '24800f4bd465a03a12648c4352f9a6fdd859e7ced7315a96ab12b759fe612a78', 20: 'f96230cb51d2eead07a7094760743acd14950f97ef7a266a1481c4300d2265bc', 21: '6ce89da276ddc401856e00396f5791d15c4e7cb79d6840e90c167565e87f4e22', 22: '6d428cd6b440e82ac70f027b1d88cc8a4b08cc6bcfdcfe9d3a64e78708b63a03', 23: '8119b24e1c49595a6b983023bc780844ac73039e3ef98c86252e3eccd3f7826d', 24: '58a280f7b4ab30c2ef7356aae13968996ee23bb5e639cb91683d916724fd1809', 25: '457bfb7fa779ba34356dacccf116298368e9fa82a8faab774179dfdeb330fa68', 26: 'c8053f9656aada0497b71e4503b2b68f31dbd87ce29d4f3b00809d7b47a5c73f', 27: 'dc8ff1933a50276dbc8f8fc686cb33f719e9e80de49d1a4ec2e3ad5ba35f1e7d', 28: 'bf1b8bf2d56be5f65c10404aaa3b7ca8e0c65525f70c99b47ad06d58a954826e', 29: '4d8cf40aea7196405dde60b966688e375184d3f51fe00764a0b6041aa379cdd1', 30: 'a8d91a3c645d3fd43896d0dd78fe2afaf810c4b1699608983f1aa521f51a24e5', 31: 'f5d21269bf09ebdcad6f68dbf1adbd0d25a114743eef8901405adc25f71986a6', 32: 'ae30818e00628a5736abfd308ead3ec9cde5dea63895922bd75bb73c31a4ccc1', 33: 'cd208a507606a15e8afb4c5b58ebbea240e7649b43c9684865f1cc9cf23bb0b1', 34: '2c838561ca131bad9368ac2eb5637ee8b7f43e857029e5ee1e53d455171152d7', 35: '0793706fe193eccff5f5a75569f72e7c870e7c964d7990e4946e387705e1f492', 36: '8611883a90280c53a3718f277019ad4f3f6b1a39ae572eb4a0fe4d3a92b46ded', 37: 'a89562bd3dd61e4438c2f848eda355ff3a711ebe380d7e967508ee126401791c', 38: 'f06142c762f4cc53cfe9329a1137da437846bfa7c697b38b3a026eb96212e7f0', 39: '702044899be353558f17811aa50a998cafad32bf93832a376f4ab9113e3ce58c', 40: '18b8c457c44021269aacc16a2610b58187b9f61e30c4a23293c83aded0b1ebbd', 41: '537e3246a1879e62814038ad9a77ffdbb0738517622c973b708a6820b60c4522', 42: '3c9cec488ff29baf8804bd52ef80b7a7d3251cdb31f0fed41425134a320fe93d', 43: 'dde52b98b5a74569880d8627900644ca739eb6130e49eb6ef85e0c95cfd1f993', 44: 'df6f9e077d8222f30a3c6106897a43bf9a67e0d78aff232dcfb7c768a2b41f5b', 45: '1246633410b48a287830aa3fc72d5ea07c8a751a8a0da0b96be4933913b92c5e', 46: '140140d3ea8d04821824e431105848ca1627aa1a11699ab95b94e16f33745023', 47: '209b99498e90bdb3c3ac5d51a4639cb233a411f0ec48b1e483799738634c3812', 48: 'b59af3f5e958efdfd21548a3520d468d22cd27368b285103950336f6ad5ff52a', 49: 'f02438309b697c4aeaf134f003d66861d830a9e12573eff3dd5f17d496f8f55a', 50: '33e48de42812e43e31f1ccd464009b4e6a229bc3a4c867abccf8afa59d8b9528', 51: 'f5af51f22183c7eae755337568056286cbb08bb5d0bb7715713aee507af69953', 52: 'd94d471fae2f97f3a5bb93d29f255ea5bfef1f320387d0424a363ea691fa6f0e', 53: '3a40cbe32c2180d2f1a6a829f65b33fe368a64e41716f630047e22ceee3e2a36', 54: '4bcbd68f990deb3526f36a9edbc3c1402f1f3274c4cd0d9d7e57e184a176107b', 55: '3cce5494d1bda1c4ffb1d35d85d6bdab02cb77de3df6c0091e6e38988abf9344', 56: '52825c839619ff5f718dc9ff0cc1d44dfb67715e4ac3c9d9af223f3ec1a7779a', 57: '871d799f18041c93e57dd78686ee4cd18bbb463f9bfa88270d46b122ccef9654', 58: '04aff989f1361396a74e767bbf01f7c2eff0d1b789793de3f2e0fef195f1c8cb', 59: '41b66ecdc4ffcc1227b2eba2c4252445e9bd5effcebab9ab7122c31b6960df9f', 60: 'b1d719eded6de8ce48f0780600de3b58bf982dd9302bfcaaee3f3c134699e91c', 61: '065e9b414b8d82e9d4bf604636df1af21bf0ced7249d406652cc9072b98b51f8', 62: '3d47a710a0f380d3b8a356d25d8f46a5d482207e06df0a2961bd969111ff9ea5', 63: '5c947276e4fb7e11005386203c4d801e5396e4101c23e8f65c132f7680b1e339', 64: '72510d076629a06629d3c9bbcc88edf3e4d89f9f05f83386dd2b8b9b4e920460'}
FIGURES = {'chemistry-coordination-compounds-ex3-Q7_fig1.png': '19bb4af68e960bc1c685bfba5f7962d130bd15bc419196feb3a541d15e8547b3', 'chemistry-coordination-compounds-ex3-Q7_fig2.png': '751cd44e799ae94dcc7887397e9f65b69c2f25b25ac8697c058e73a51507e166', 'chemistry-coordination-compounds-ex3-Q7_fig3.png': 'f2da74f3318c0676f27d1b4f58b23c5cb23c2e164bae06c9822bdd77cc70a762', 'chemistry-coordination-compounds-ex3-Q7_fig4.png': 'a9e05b27bb9af0478cb22f51e5e6bb7e6062097fb3fa84affdd2923a18574595', 'chemistry-coordination-compounds-ex3-Q61_fig1.png': '58318ca0923dba04770da033a8dba1983ce9ab91ee4550f61376497f45cff1c5'}
pages={13:(1,12,'pdf_coordination_iii_page13_overrides','COORDINATION_III_PAGE13_KEYS'),
 14:(13,26,'pdf_coordination_iii_page14_overrides','COORDINATION_III_PAGE14_KEYS'),
 15:(27,35,'pdf_coordination_iii_page15_overrides','COORDINATION_III_PAGE15_KEYS'),
 16:(36,45,'pdf_coordination_iii_page16_17_overrides','COORDINATION_III_PAGE16_KEYS'),
 17:(46,59,'pdf_coordination_iii_page16_17_overrides','COORDINATION_III_PAGE17_KEYS'),
 18:(60,64,'pdf_coordination_iii_page18_overrides','COORDINATION_III_PAGE18_KEYS')}
for page,(start,end,module,constant) in pages.items():
 assert getattr(importlib.import_module(module),constant)==COORDINATION_III_PRINTED_KEY[start-1:end]
 for n in range(start,end+1):
  q,b=src[n-1],bank[n-1]
  row=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
  actual=hashlib.sha256(json.dumps(row,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
  assert actual==ROWS[n],(page,n)
  assert (q['page'],q['question_number'],b['sourcePage'],b['no'])==(page,n,page,n)
  assert q['correct_answer']==COORDINATION_III_PRINTED_KEY[n-1]
  assert b['a']=='ABCD'.index(q['correct_answer'])+1 and b['acceptedCorrect']==[b['a']-1]
  assert [b['q'],*b['o']]==row
  if n==61:
   assert len(b['img'])==1 and Path(b['img'][0]).name.endswith('-'+q['figures'][0])
  else:
   assert not b['img']
  for i,c in enumerate('ABCD'):
   expected=(q['option_figures'] or {}).get(c,[])
   assert len(b['optionImages'][i])==len(expected)
   assert all(Path(f).name.endswith('-'+e) for f,e in zip(b['optionImages'][i],expected))
assert all(not (q['figures'] or q['option_figures']) for q in src if q['question_number'] not in (7,61))
assert len(bank[6]['optionImages'])==4 and all(len(i)==1 for i in bank[6]['optionImages'])
assert len(bank[60]['img'])==1
for filename,digest in FIGURES.items():
 assert hashlib.sha256((R/'images/pdf-figures'/filename).read_bytes()).hexdigest()==digest,filename
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,695,503)
print('PASS Coordination Compounds III: all 64 printed rows, complete key and 5 figure placements')
