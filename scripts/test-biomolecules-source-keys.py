#!/usr/bin/env python3
"""Compare independently read, printed answer grids to the untrusted draft.

Digit rows were transcribed from rendered PDF pp.5, 7, 11; these are not
computed from the parser's extracted keys. A matching key does not validate
stems, options or figures.
"""
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE- BIOMOLECULES (2).pdf'
SHA='d9b70c944fe54d9a345bd680f047882b3173f08f73dbe7c1ee2e5bfa14ec451a'
PRINTED={
  1:('123122131443144','231444343211133','222121144221111'),
  2:('432411314324112','12324'),
  3:('411434431322343','121132144412332','444'),
}
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SHA
for ex,rows in PRINTED.items():
 digits=''.join(rows);expected=(45,20,33)[ex-1]
 assert len(digits)==expected,(ex,len(digits))
 draft=json.loads((ROOT/f'.cache/pdf-drafts/chemistry-biomolecules/data/chemistry-biomolecules-ex{ex}.json').read_text())
 assert len(draft['questions'])==expected
 for n,(q,key) in enumerate(zip(draft['questions'],digits),1):
  assert q['question_number']==n and q['correct_answer']=='ABCD'[int(key)-1],(ex,n,key,q['correct_answer'])
 print(f'PASS Exercise {ex}: {expected} printed key cells independently match the draft')
