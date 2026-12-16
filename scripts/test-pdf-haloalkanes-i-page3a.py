#!/usr/bin/env python3
"""Haloalkanes Exercise I p.3 Q14–19 and printed p.5 key."""
import hashlib,importlib.util,json,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('overrides',R/'scripts/pdf_haloalkanes_i_page3_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-ex1.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-haloalkanes-and-haloarenes-allen-pdf-haloalkanes-and-haloarenes-ex1.json').read_text())['questions']
printed='CBBDBBBDCCDDACADCDADACACCDBACDDD'
assert len(src)==len(bank)==len(printed)==32
assert ''.join(q['correct_answer'] for q in src)==printed
assert r.HALOALKANES_I_PAGE3_Q14_19_KEYS==printed[13:19]=='CADCDA'
assert r.HALOALKANES_I_Q14_REACTION==(82,72,294,107)
rows={14:'f25eca3eb560aac54a5f82d9700581c52618161883cb0ccca11686d74d26601f',
 15:'94192678c232a78c58a14bc5beac9d87706371c7cdb24e758b74d4d6df676e62',
 16:'dc1250a737b0c054df5b4bd534449d82e1d8b454ae50eaf82f7a68d3d9d9ad35',
 17:'9713a937cb4b8dc3e1cddc6e312e9616d9e95d9ba0356edf6bd1590602cc60bc',
 18:'1809f820cbe82e2abe9a21aedaa4e7760347ca7dfb577a66b7bb17e1f2cf6179',
 19:'2db30178e3015af781223b7d01a086d705c54ba1bcf68642288ffbbd738798a4'}
figures={
 'Q14_fig1.png':'24d316f6ca168ce1be8e0e1ba94dc980c576e97fc29723d7e2fb58794addf2cd',
 'Q16_fig1.png':'78998be37fd2e68affcdfa125874d61355341c2482c59038357c249c5909f61c',
 'Q16_fig2.png':'a397b48eadb65a870f71c88f163587da7480821fb2ec1059b5f99e6892337345',
 'Q16_fig3.png':'a1e610f6e81fbec25e7fb1b2ce92fc418c528c2edf0c8e4e5929f2e53adec3fa',
 'Q18_fig1.png':'53533660ac1d3388d6910904166125c4a6cb5e5967677417481ebf1edab2fc2e',
 'Q18_fig2.png':'c5cd0069aae113ffa52581f6674464a621bdecbc12d127ecfddc43c67bbc9f7e',
 'Q18_fig3.png':'0c76f7269a2fd6854171e5bdc9e6c863ab47e87dda907d712b63a07768515ee9',
 'Q18_fig4.png':'557d90a0f18c36322ca862765f20970a631c4c06ae770df04851baf0c0e46a81',
}
expected={14:['Q14_fig1.png'],16:[f'Q16_fig{i}.png' for i in range(1,4)],18:[f'Q18_fig{i}.png' for i in range(1,5)]}
with zipfile.ZipFile(R/'images/chemistry-haloalkanes-and-haloarenes-ex1-figures.zip') as z:
 for n,digest in rows.items():
  q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][letter] for letter in 'ABCD']]
  assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
  assert q['page']==b['sourcePage']==3 and q['question_number']==b['no']==n
  assert q['correct_answer']==printed[n-1] and b['a']=='ABCD'.index(printed[n-1])+1 and b['acceptedCorrect']==[b['a']-1]
  assert [b['q'],*b['o']]==text and q['figures']==expected.get(n) and (q['figure_labels'] if n==16 else [])==(['(b)','(c)','(d)'] if n==16 else []),n
  mapping={'A':['Q18_fig2.png'],'B':['Q18_fig1.png'],'C':['Q18_fig4.png'],'D':['Q18_fig3.png']} if n==18 else None
  assert q['option_figures']==mapping,n
  ref=lambda f:'pdf-figures/chemistry-haloalkanes-and-haloarenes-ex1-'+f
  assert b['img']==([ref(f) for f in q['figures']] if q['figures'] and n!=18 else []),n
  assert b['optionImages']==([[ref(f) for f in mapping.get(letter,[])] for letter in 'ABCD'] if mapping else [[],[],[],[]]),n
  for name in q['figures'] or []:
   raw=z.read(name)
   assert hashlib.sha256(raw).hexdigest()==figures[name],name
   assert (R/'images'/ref(name)).read_bytes()==raw
assert tuple(src[17]['options'][letter] for letter in 'ABCD')==r.HALOALKANES_I_Q18_VISUAL_CHOICES
assert src[15]['options']['A']=='a > c > b > a'  # publisher's duplicated a, not silently corrected
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,710,511)
print('PASS Haloalkanes I p.3 Q14–19: printed key, complete Grignard arrows and four hydrolysis choices')
