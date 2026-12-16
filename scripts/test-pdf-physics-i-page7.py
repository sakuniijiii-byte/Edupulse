#!/usr/bin/env python3
"""Source-reviewed Physics Exercise I PDF p.7 Q67–79, printed p.8 keys."""
import hashlib, importlib.util, json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('source',R/'scripts/pdf_physics_i_page7_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/physics-basic-mathematics-and-vectors-ex1.json').read_text())['questions']
bank=json.loads((R/'data/physics-basic-mathematics-and-vectors-allen-pdf-basic-mathematics-and-vectors-ex1.json').read_text())['questions']
assert len(src)==len(bank)==88
assert r.PHYSICS_I_PAGE7_KEY=='ADDCCDDBADBAA'
# Pinned independent source-checked [stem,A,B,C,D] fixture, compact UTF-8 JSON.
checks={
 67:'0b4c4dfc29e48a321dda16a0e24e1bf256f4634b5d2d606e2f7c48a244de2ce4',
 68:'f8a46a49d1e2eaaf5e66db3dc283ee3469d071d9f51197577afffb8815aa8748',
 69:'d7925aedd1451a8f70ddade06b08bb3c3ee5f5c349d9bc92126bc24ea2e268f6',
 70:'a4411317349980fa0aa2a397957a7c8559291fbaabe44ae74f009a3e6ad3ced1',
 71:'fcfb410c95fbf30d4acba62061f2e5f86e3fe83f969f9e6c2752f2cd188d87c7',
 72:'08a80416253c54a4f182cbd6309ee5056ac73aceec1c9d349d6027ea09cb77ae',
 73:'ca0ae93f0e0d89de20434872bdbb6754cd71248da50c2273a4941f64cea03925',
 74:'d923baa353ac61372009758f1485a57ac1dcb699ddc40dbeebe96c8accaaf564',
 75:'47cb2d77a0b1813d503495ced806368fd8a76b6dad118d14d4239b6bb64ba4ec',
 76:'a38cafc79705bbb1cbd3c4c761140ea9a8e24b5915203db9497f49fc63c2e31f',
 77:'24d9a8fc70157e60ca5a1268b00ba80af6f2d033c4e0038fd979305891443708',
 78:'c7445d42725b7c6ddc095d652abf91a8bc3c4482288b52a6d9442978e7518ba9',
 79:'7b5ef3c1e7c481f6e20b4c013de6153d8405b04d6ad7f69014eda2a249bc7333',
}
assert set(checks)==set(range(67,80))
for n,digest in checks.items():
    q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
    assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
    assert q['question_number']==b['no']==n and q['page']==b['sourcePage']==7,n
    assert q['correct_answer']==r.PHYSICS_I_PAGE7_KEY[n-67] and b['a']=='ABCD'.index(q['correct_answer'])+1,n
    assert b['acceptedCorrect']==[b['a']-1] and [b['q'],*b['o']]==text,n
    assert not q['figures'] and not q['option_figures'] and not b['img'],n
    assert b['optionImages']==[[],[],[],[]],n
# P-hat versus P-arrow in the printed fourth fraction must not be homogenized.
assert src[73]['options']['D']==r.PHYSICS_I_Q74_D
assert src[73]['options']['B']==r'$\frac{\hat P\times\hat Q}{\sin\theta}$'
assert src[73]['options']['A']==r'$\frac{\vec P\times\vec Q}{\vec P\cdot\vec Q}$'
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,715,524)
print('PASS Physics Exercise I p.7 Q67–79, all 52 choices, keys and Q74 mixed-vector fraction')
