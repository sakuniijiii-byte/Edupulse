#!/usr/bin/env python3
"""Solutions Exercise I PDF p.6 Q59–72 and corresponding printed p.9 keys."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_solutions_i_page6_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.SOLUTIONS_I_PAGE6_PRINTED_KEYS == 'ADACCBCABCDBBD'
source = json.loads((ROOT / 'data/chemistry-solutions-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-solutions-allen-pdf-solutions-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 109
assert set(printed.SOLUTIONS_I_PAGE6_REPAIRS) == {65,68,69,70,71}
for n in range(59, 73):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 6
    assert q['correct_answer'] == printed.SOLUTIONS_I_PAGE6_PRINTED_KEYS[n-59], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    if n in printed.SOLUTIONS_I_PAGE6_REPAIRS:
        assert (stem, options) == printed.SOLUTIONS_I_PAGE6_REPAIRS[n], n
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    assert r'\n' not in stem
assert 'at 15°C' in source[67]['question_text'] and 'at 150C' not in source[67]['question_text']
assert 'at 24°C' in source[68]['question_text'] and 'at 240C' not in source[68]['question_text']
assert 'one litre was found' in source[69]['question_text'] and 'was/found' not in source[69]['question_text']
assert source[71]['options']['D'] == '50000'
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 766 and manifest['figures_assigned_to_answer_choices'] == 566
print('PASS Solutions I PDF p.6 Q59–72, temperatures and printed keys')
