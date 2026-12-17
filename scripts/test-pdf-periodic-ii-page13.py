#!/usr/bin/env python3
"""Periodic Table Exercise II PDF p.13 Q20–27 and printed p.14 key."""
import hashlib,importlib.util,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('review',R/'scripts/pdf_periodic_ii_page13_overrides.py')
r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
src=json.loads((R/'data/chemistry-periodic-table-ex2.json').read_text())['questions']
bank=json.loads((R/'data/chemistry-classification-of-elements-and-periodicity-allen-pdf-periodic-table-ex2.json').read_text())['questions']
key=('B',
 'B',
 'A',
 'A',
 'B',
 'A',
 'B',
 'C',
 'B',
 'B,C',
 'A',
 'B',
 'D',
 'D',
 'B',
 'A',
 'D',
 'A',
 'C',
 'B',
 'B',
 'A',
 'A',
 'D',
 'C',
 'A',
 'C',
 'C',
 'B',
 'C',
 'D',
 'C',
 'D')
assert len(src)==len(bank)==len(key)==33 and tuple(q['correct_answer'] for q in src)==key
assert tuple(r.PERIODIC_II_PAGE13_KEYS)==key[19:27]
rows={20: '124f1f3113d377e2591d88394d304d3d20c87e648108c78ee729ab6cc3fc2643',
 21: '7fa31f26058f8cd7e31ac88476c4fb630f54824c0224c8908ee0251402fdbec8',
 22: '88a14a86d7460a378f5d2acba1196cf86c88579eea30dc1baa16d992f10cd25b',
 23: 'f68b0f4eb4e2a246bf6432e22a59707969439a325d1a7ef2cb394cd936bc10ff',
 24: 'd9242366bd688a2b3fbf451a5d1012b705ab4fc6f21c12bfc5a65f079cd69213',
 25: '744b6bc7971a2fa56cfa20d578fec43415358d29ee574324839cbb0f8d1cf0cc',
 26: '3a8f0d8a85d7fcf15cb27206ff4a540331d571348934dfc67ce0fb440c4eac1a',
 27: '9135ceda4ea2beb614d3e91dd4fdff1350dbac7cf2bce4bdc690cebc7e37381e'}
for n,digest in rows.items():
 q,b=src[n-1],bank[n-1];text=[q['question_text'],*[q['options'][c] for c in 'ABCD']]
 assert hashlib.sha256(json.dumps(text,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==digest,n
 assert q['page']==b['sourcePage']==13 and q['question_number']==b['no']==n
 assert q['correct_answer']==key[n-1] and b['a']=='ABCD'.index(key[n-1][0])+1 and b['acceptedCorrect']==['ABCD'.index(c) for c in key[n-1].split(',')]
 assert [b['q'],*b['o']]==text and not q['figures'] and not q['option_figures']
 assert b['img']==[] and b['optionImages']==[[],[],[],[]]
m=json.loads((R/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,686,500)
print('PASS Periodic Table II p.13: 8 printed rows and dual-key Q10')
