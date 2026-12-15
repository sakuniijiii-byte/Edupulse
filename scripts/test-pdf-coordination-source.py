#!/usr/bin/env python3
"""Source PDF p.3/p.16 Coordination notation and printed-key regression."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source', ROOT / 'scripts/pdf_coordination_source_overrides.py')
source = importlib.util.module_from_spec(spec)
spec.loader.exec_module(source)
assert len(source.COORDINATION_REVIEWED) == 19
for ex, (first, printed) in {1: (14, '423321111322234'), 3: (36, '1333213322')}.items():
    doc = json.loads((ROOT / f'data/chemistry-coordination-compounds-ex{ex}.json').read_text())
    bank = json.loads((ROOT / f'data/chemistry-coordination-compounds-allen-pdf-coordination-compounds-ex{ex}.json').read_text())
    for i, digit in enumerate(printed):
        n = first+i
        q, live = doc['questions'][n-1], bank['questions'][n-1]
        assert q['question_number'] == live['no'] == n
        assert q['correct_answer'] == 'ABCD'[int(digit)-1] == 'ABCD'[live['a']-1], (ex, n)
        assert q['question_text'] == live['q'] and list(q['options'].values()) == live['o']
        assert q['page'] == live['sourcePage'] == (3 if ex == 1 else 16)
        if (ex,n) in source.COORDINATION_REVIEWED:
            stem, choices, _ = source.COORDINATION_REVIEWED[ex,n]
            if stem is not None:
                assert q['question_text'] == stem, (ex,n)
            if choices is not None:
                for letter, expected in zip('ABCD', choices):
                    if expected is not None:
                        assert q['options'][letter] == expected, (ex,n,letter)
assert '$t_{2g}^4e_g^2$' in doc['questions'][38]['options']['C']
assert doc['questions'][43]['question_text'].endswith('enantiomers')
print('PASS: Coordination I p.3 and III p.16 source notation, 25 printed keys and live banks')
