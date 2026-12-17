#!/usr/bin/env python3
"""Pinned p.4 Reaction Mechanism diagrams, printed key and source-to-Practice rows."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_reaction_i_page4_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-reaction-mechanism-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-general-organic-chemistry-allen-pdf-reaction-mechanism-ex1.json').read_text())['questions']
ROWS={25: 'b54371bebd112ab49b91295d1c9e71f2020c61dc3d4de54b181dcf6b9a368c4c', 26: 'c5f62f9be7899dda08ecc560c5e671f94a934bcd5317482b57d5aa5d0a5568c7', 27: '36793fcaa499f6beb2e62014a8ad0de0d8fadb6297ae9c7428f7000d930ebba0', 28: '0a95f7197a51afb423c50c43a1e7e5363ef4255a7302c65614f2cfa511ce68c9', 29: '366800148d844c26a9cf33f22d752c45377d1bc73c5be3be998face009c51347', 30: '3d19d836dc9e319f0a31ca90ed39480e571c98cbe85e88fb5f7edb4eebee6e91', 31: 'abcf4643ac55c8f2ff5dd2b2a8613f0e0a49bf3d8935967570df6ca8681f659a', 32: '338850c87c0fc7323118b2a85636b15176d1749449edbd18f0fdfa9e23f69006', 33: 'cf4f0cd8e5d9d31aa44b358f00fb258d0a413d3617451c1e269bf6debd674e72', 34: 'fad4522ef2f85a407ba371a30a65eb15153dbf2912cac1c9fd25cc44af802512'}
FIGURES={'chemistry-reaction-mechanism-ex1-Q26_fig4.png': '733743c2b19d81dbfc7ff645b042848fc0923b197715db6d7a6ea2e609de5621', 'chemistry-reaction-mechanism-ex1-Q26_fig1.png': 'b29b39317475fcebb41f2713c7078b3a232d39f4e76123d3fae37afe3a7feab4', 'chemistry-reaction-mechanism-ex1-Q26_fig2.png': '50c451ce0017220890b239c50aea238b2626ecd84f007fd7338d3c872376f362', 'chemistry-reaction-mechanism-ex1-Q26_fig3.png': 'bf1d11f742b46f2aebf0c9089ca067fb583a032af85ff974af0ee65542927ec3', 'chemistry-reaction-mechanism-ex1-Q27_fig1.png': '6acdf5926f43830a7d61caf99d797bc34f7609a45dfebb066046b65321882ec4', 'chemistry-reaction-mechanism-ex1-Q27_fig2.png': 'e095a9193c653df7acaf4b57e11a7a7f54cbd1430c4a4b71fcb99161730612c5', 'chemistry-reaction-mechanism-ex1-Q27_fig3.png': '44c8e2fb305a2c13cccff954deeb8eed9c7deadc930ade0770b96fb50219e050', 'chemistry-reaction-mechanism-ex1-Q27_fig4.png': '696ae49622bb79419c578e49af3d79d5075733896261594444e5ae9b4d64614f', 'chemistry-reaction-mechanism-ex1-Q28_fig1.png': 'c93ff6b268b5786ac77c358cdfcffa920eb5ff81a80617ea8a6b6e378ba4f13e', 'chemistry-reaction-mechanism-ex1-Q28_fig2.png': '63498a845c3fc13adfb4f7879d32d3eaf017a2b8348915cbb922e72113bc3a0b', 'chemistry-reaction-mechanism-ex1-Q28_fig3.png': '5f986633ce99603a34630d836c5b64adbc01d0286d94bfa89bed9f7bb4c39bc1', 'chemistry-reaction-mechanism-ex1-Q28_fig4.png': '696f2e58678c53e0d86ef25429c0e5ac4d37b09981756e857790a7807791decf', 'chemistry-reaction-mechanism-ex1-Q29_fig4.png': '8b16ae0873f24909d7c32480d0474bccde753257bd5bb09313fb63a35b48ada9', 'chemistry-reaction-mechanism-ex1-Q29_fig1.png': '584d85ae60b0e2e3fd9ea1a70eeccad8dd6cf3af325c33aa08412cec9ec4f029', 'chemistry-reaction-mechanism-ex1-Q29_fig2.png': 'e9e28c796355f03f417719debd33dfe96998d6cd91393f61f03c378b089abc23', 'chemistry-reaction-mechanism-ex1-Q29_fig3.png': '2c99d1352a2c3023211d68e8008e411ba4cb5a5d39668ef2153e50dd4e3be54b', 'chemistry-reaction-mechanism-ex1-Q31_fig1.png': 'b49df49bbb97483cc2ea3dc3f5f0552acca6810d0db53a3d15c40584056fa695', 'chemistry-reaction-mechanism-ex1-Q34_fig1.png': '8821b11877ea4802a4fd2b0e1d2cb984195ce4ab84b267ea1935fdf16b1936cf', 'chemistry-reaction-mechanism-ex1-Q34_fig2.png': 'f34a7a6148eba619c41b7796b6d30454d0a5fc67c8018a3052b8d2c910466fdd', 'chemistry-reaction-mechanism-ex1-Q34_fig3.png': 'f267923e638e1e8d457132d3f14a943c3872fb0e71448827a6819a8e33d86d12', 'chemistry-reaction-mechanism-ex1-Q34_fig4.png': 'a9f5993618d4cc0578f19109eda86e5f0ac3b1ff98ac2b63be2429f9839f8b6a'}
assert ''.join(q['correct_answer'] for q in src[24:34])==r.REACTION_I_PAGE4_KEYS
for n,expected in ROWS.items():
 q,b=src[n-1],bank[n-1];row=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(row,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==expected,n
 assert q['page']==b['sourcePage']==4 and q['question_number']==b['no']==n
 assert q['correct_answer']==r.REACTION_I_PAGE4_KEYS[n-25]
 assert b['a']=='ABCD'.index(q['correct_answer'])+1 and b['acceptedCorrect']==[b['a']-1]
 assert [b['q'],*b['o']]==row
 if n in r.REACTION_I_PAGE4_PANELS:
  assert len(q['figures'])==len(r.REACTION_I_PAGE4_PANELS[n])
  if n in (26,27,31):
   assert q['option_figures'] is None and len(b['img'])==len(q['figures'])
  else:
   assert not b['img'] and q['option_figures']=={c:[f'Q{n}_fig{i}.png'] for i,c in enumerate('ABCD',1)}
   assert all(len(refs)==1 and refs[0].endswith(f'Q{n}_fig{i}.png') for i,refs in enumerate(b['optionImages'],1))
for filename,expected in FIGURES.items():
 assert hashlib.sha256((R/'images/pdf-figures'/filename).read_bytes()).hexdigest()==expected,filename
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,695,503)
print('PASS Reaction Mechanism I p.4: 10 printed rows and labelled source diagrams')
