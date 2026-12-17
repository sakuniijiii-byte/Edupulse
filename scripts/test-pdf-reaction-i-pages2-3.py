#!/usr/bin/env python3
"""Printed p.2–3 reaction mechanism source rows, p.7 key, figure bytes and Practice mapping."""
import hashlib,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'scripts'))
from pdf_reaction_i_page2_overrides import REACTION_I_PAGE2_KEYS
from pdf_reaction_i_page3_overrides import REACTION_I_PAGE3_KEYS
src=json.loads((R/'data/chemistry-reaction-mechanism-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-general-organic-chemistry-allen-pdf-reaction-mechanism-ex1.json').read_text())['questions']
ROWS={1: '6b7662176bf07625f10523e1897d4322d3e9fb7b6bce07c2c53c6042851b9830', 2: '42b9fe8c2089754e72e93539f1635920c01b6ca00d4a2e09d9d9460d7c2ec541', 3: '8f855dfdaa1e064df1bf7aeaf33d28fa4f0aafbc6293cb600b4b61ff25ba4fcd', 4: '0de19379fc6d121b3d163b2eefa8f30138b46e3d605a2637c6078c5f9b47a667', 5: '3c48fba8c3ca902ad6f8b78fa68c2a435a235ebf13842337b028c951229b3077', 6: '2cc0b931ce8aaff9d88f464c13f15b70f2a901d702ade3992926e9764f90beca', 7: '42be36620521fd889abe004c48018f97493f5b599e6065077673fd68d971fccd', 8: 'dc595600d50d1f05ca33e6b538bad116843c579d743cda8888fd124c2a26ef46', 9: 'd442a7792d5de0eb71b8b39996885b74ebf1276b02ee2030f6a1c7d6167e6e3f', 10: '35276badfca47962c2f61af58b19a23151a38693afabb8a6edd5716d99fa50a1', 11: 'f47ff1efab9ad4773fcccdf041fe38d2f023d7454ebc7898b83259141929c2c7', 12: '3ac48202b83511cb2cac3cccbd10606c4d590701d87523f3fdf8957e45122c64', 13: '4340fcbdddc55c27318df4ffe1d9945201ac93638e9ada37287a2c90625cd954', 14: 'd6677d92ccc965d61e549ac25b52b4c1b697f9e529e60b79b396264e97b3a295', 15: '3b33e4243191b9d6a8e2e8555eaa1f9c8b0f426e7f79f58e2f4f847d31354c4e', 16: '6f58521c3a10e9b3b8c448483f1454bc936aa8f31d4c9f2e01eb09266d3cb6f3', 17: '5de5a4efea94653393c4102a1d686ddcacc4ec8d710643fed72b6859ae14bcaa', 18: '2b7bc901042ceb4fcaa25b838d5119f5998dbd895c493086eafa40482d255ddb', 19: '48c258f51d8f8963d70d8e3f3183263a204bc954da6d7f6099adb879ebc17cb8', 20: '297d83c00d57eec1d3d3958b818428ee6fe639b1231ffeedad888c37e59a3b0a', 21: 'd651108fbe2b25d74af9851647f080a0243908228c0096a2fb54dcbc753f0bd2', 22: '481d7ad19b8f606fb29c5bd2fdd35fe99916121a7eb1d7e46c648e89de7ffe5b', 23: 'a469fb1a92ab9912de7b6e28d574ba722ba24330e65bdd5d7b083351324c09af', 24: '3e919138065ebd94f1d93a09ed27cb39fcfeacf98f7c6baf83acfb4e46f56da7'}
FIGURES={'chemistry-reaction-mechanism-ex1-Q5_fig1.png': '1122ba54928e56b0ff7f04c945f12b85e71f9399277013f2957b49c100715e68', 'chemistry-reaction-mechanism-ex1-Q9_fig1.png': '162a558fc6f3fb94baa9573974a23385a9dbcc1276928209ddeff7c7800490e8', 'chemistry-reaction-mechanism-ex1-Q9_fig2.png': 'ef20c8878ac8ff189bd8ba3406dca68ca75aecba7136959a800c726324287c64', 'chemistry-reaction-mechanism-ex1-Q10_fig1.png': '82bb489d3b3754c60e5d20d7522457b540b11b25b214eb69f7f730661363b27a', 'chemistry-reaction-mechanism-ex1-Q21_fig1.png': '6e68bbeaddfca2b1c79c41a738286dbc65405924594cb91be95e4c9935729da2', 'chemistry-reaction-mechanism-ex1-Q21_fig2.png': 'ba867157135c3113671105cbf84046486ffd2353c50274bbf9674df8654eb120', 'chemistry-reaction-mechanism-ex1-Q21_fig3.png': '1d11c5b30a3ef710b5d1b48cf6dbdf4e7aad1a2adb314a59f39dcdc5fef55682', 'chemistry-reaction-mechanism-ex1-Q21_fig4.png': '7ccf18ec5158e243a3e7f9a87885a130e207499662d79366f7a5a55dd0bb12e4', 'chemistry-reaction-mechanism-ex1-Q22_fig4.png': '97365ea53aa2e5e54488e2c18c795858540dbc165a949af2a1dbeeddf8e0bda2', 'chemistry-reaction-mechanism-ex1-Q22_fig1.png': 'dab0e75a992bca4184d70f7b81b0415b3577eb1623a664fca9d5603d52a33553', 'chemistry-reaction-mechanism-ex1-Q22_fig2.png': '4404f66a8fd10ddb5f4efb69622988e81ae0c56449333719ed19bcedcf5135a9', 'chemistry-reaction-mechanism-ex1-Q22_fig3.png': 'a547b929758732582d337a33b0f8eed242caacee22250d6c111b7e90534fed4f', 'chemistry-reaction-mechanism-ex1-Q24_fig1.png': 'fc528b81af531b0eae104448534dd80cd277bb35fa40a5ef98d42a932ed4a6a8', 'chemistry-reaction-mechanism-ex1-Q24_fig2.png': 'fe4534b93c40339f82d23b629e1988fa9638ae504cb2f55be3633dabdda33eb6', 'chemistry-reaction-mechanism-ex1-Q24_fig3.png': '27409eff1d79304a6407ab67805e3408b681a549a9d646d640d37acd04df56de', 'chemistry-reaction-mechanism-ex1-Q24_fig4.png': '77ff455455e96c412b58961d3f3d009d704dd8e031ab336a097e62a0dcb48863'}
assert len(src)==len(bank)==58
assert ''.join(q['correct_answer'] for q in src[:11])==REACTION_I_PAGE2_KEYS
assert ''.join(q['correct_answer'] for q in src[11:24])==REACTION_I_PAGE3_KEYS
for n,expected in ROWS.items():
 q,b=src[n-1],bank[n-1];row=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(row,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==expected,n
 assert (q['page'],b['sourcePage'],q['question_number'],b['no'])==(2 if n<=11 else 3,2 if n<=11 else 3,n,n)
 assert [b['q'],*b['o']]==row and b['a']=='ABCD'.index(q['correct_answer'])+1
 assert b['acceptedCorrect']==[b['a']-1]
 assert len(b['img'])==len([f for f in q['figures'] or [] if f not in [v for refs in (q['option_figures'] or {}).values() for v in refs]])
 for i,c in enumerate('ABCD'):
  refs=(q['option_figures'] or {}).get(c,[])
  assert len(b['optionImages'][i])==len(refs)
  assert all(Path(f).name.endswith('-'+ref) for f,ref in zip(b['optionImages'][i],refs))
assert src[8]['option_figures']=={'C':['Q9_fig1.png'],'D':['Q9_fig2.png']}
assert src[17]['figures'] is None
assert src[21]['option_figures']=={c:[f'Q22_fig{i}.png'] for i,c in enumerate('ABCD',1)}
for filename,digest in FIGURES.items():
 assert hashlib.sha256((R/'images/pdf-figures'/filename).read_bytes()).hexdigest()==digest,filename
print('PASS Reaction Mechanism I pp.2–3: 24 printed rows and independently cropped diagrams')
