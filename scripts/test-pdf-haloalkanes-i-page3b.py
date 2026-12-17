#!/usr/bin/env python3
"""Haloalkanes Exercise I p.3 Q20–23 and p.5 source key."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('overrides',R/'scripts/pdf_haloalkanes_i_page3b_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-allen-pdf-haloalkanes-and-haloarenes-ex1.json').read_text())['questions']
printed='CBBDBBBDCCDDACADCDADACACCDBACDDD'
assert len(src)==len(bank)==32 and ''.join(q['correct_answer'] for q in src)==printed
assert r.HALOALKANES_I_PAGE3_Q20_23_KEYS==printed[19:23]=='DACA'
assert r.HALOALKANES_I_Q21_CHOICE_PANELS==[(346,319,505,360),(346,359,540,394),(347,394,539,436),(347,437,540,470)]
assert r.HALOALKANES_I_Q22_CHOICE_PANELS==[(458,517,515,556),(347,557,423,580),(460,557,510,581)]
rows={20:'deeb0392977856a205e7fbe03355cb9440d3614f39641b83b8094ead41bc7fb6',
      21:'1f16c606f627bd535b3aed52233f2cefd617b218b2f2090107759d24364ba6ce',
      22:'56d849c40b6c1ba476fb59e41e0aaed6aea91a90c29277a07a64924458b58982',
      23:'9bda9417c53e1ebb27b379765e3affc270b66ee48f726b1c6dc540fd6b0d9c21'}
figures={
 'Q20_fig1.png':'d582f6fa63a818edb36af1e4c21ae188e9cecf682869b0be6e757702135c7d86',
 'Q20_fig2.png':'3d1157d3e6b2ee52f3f254df6505471e274f599d6db1c4810ce2cd148b2de211',
 'Q20_fig3.png':'0a98121d5dd3219cc95b692736c36007b12b581ad289ee42fc23107269331bef',
 'Q20_fig4.png':'010ea87a13f0179eb97788ccbc383427bcb407d5c5820b706f4b5c227bfed720',
 'Q21_fig1.png':'e1102d185e0fb2ba57ba51169db155defd00a5a093dbe90f6a33fe3ba471b39a',
 'Q21_fig2.png':'0bc1b27e8f8a6c9ecb5b56ebc9b0b5145e5a55cd69c89cd2a2820f12211d7bec',
 'Q21_fig3.png':'172b0eddc014ae8fd2a4500851449926f06f46b66d1df0085bea581bd34ff0b3',
 'Q21_fig4.png':'ca983da29346e0f6d5697d5d57049505765fdf111bc0e42462019e83cbb28b3d',
 'Q22_fig1.png':'452a22153835a5bfab14f269fd72f8c7b53997dc6e085a6571c022db8fac5c25',
 'Q22_fig2.png':'ad542b235827a979b7ba97d7bce2c13124ef35a74d66379e46b05be125df7786',
 'Q22_fig3.png':'ac5e0c99428e2da08e8918322f664499e4fb7efda0be67f37e13ec442d468bff',
 'Q23_fig1.png':'1fe7ae601fbae37bee260c632f328b3d0abba20f2e1202968dd2e4fc6acdf26c',
 'Q23_fig2.png':'2fec4c5e0286a93e232e5615f2314f8b0a36710ac850462873dc981ddfa2779d',
 'Q23_fig3.png':'800a53456bfd80a324069aeea8bdb04fd613bb25df5c6317acdd9c1a07fffc17',
}
expected={20:{letter:[f'Q20_fig{i}.png'] for i,letter in enumerate('ABCD',1)},
          21:{letter:[f'Q21_fig{i}.png'] for i,letter in enumerate('ABCD',1)},
          22:{letter:[f'Q22_fig{i}.png'] for i,letter in enumerate('BCD',1)},
          23:{'A':['Q23_fig2.png'],'B':['Q23_fig1.png'],'C':['Q23_fig3.png']}}
with zipfile.ZipFile(R/'images/chemistry-haloalkanes-and-haloarenes-ex1-figures.zip') as z:
 for n,digest in rows.items():
  q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][letter] for letter in 'ABCD']]
  assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
  assert q['page']==b['sourcePage']==3 and q['question_number']==b['no']==n
  assert q['correct_answer']==printed[n-1] and b['a']=='ABCD'.index(printed[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
  assert [b['q'],*b['o']]==text and q['option_figures']==expected[n]
  count={20:4,21:4,22:3,23:3}[n]
  assert q['figures']==[f'Q{n}_fig{i}.png' for i in range(1,count+1)]
  ref=lambda f:'pdf-figures/chemistry-haloalkanes-and-haloarenes-ex1-'+f
  assert b['img']==[] and b['optionImages']==[[ref(f) for f in expected[n].get(letter,[])] for letter in 'ABCD']
  for f in q['figures']:
   raw=z.read(f)
   assert hashlib.sha256(raw).hexdigest()==figures[f],f
   assert (R/'images'/ref(f)).read_bytes()==raw
 assert 'Q21_fig5.png' not in z.namelist()
assert tuple(src[20]['options'][letter] for letter in 'ABCD')==r.HALOALKANES_I_Q21_VISUAL_CHOICES
assert tuple(src[21]['options'][letter] for letter in 'BCD')==('','','')
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,687,503)
print('PASS Haloalkanes I p.3 Q20–23: all printed keys and complete separately assigned reactions/halides')
