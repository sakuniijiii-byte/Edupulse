#!/usr/bin/env python3
"""Solutions Exercise I PDF p.5 Q45–58 and corresponding printed p.9 keys."""
import importlib.util
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('printed', ROOT / 'scripts/pdf_solutions_i_page5_overrides.py')
printed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(printed)
assert printed.SOLUTIONS_I_PAGE5_PRINTED_KEYS == 'ACCBBDADDBADAB'
source = json.loads((ROOT / 'data/chemistry-solutions-ex1.json').read_text())['questions']
bank = json.loads((ROOT / 'data/chemistry-solutions-allen-pdf-solutions-ex1.json').read_text())['questions']
assert len(source) == len(bank) == 109
assert set(printed.SOLUTIONS_I_PAGE5_REPAIRS) == {46,47,49,52,55}
for n in range(45, 59):
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == 5
    assert q['correct_answer'] == printed.SOLUTIONS_I_PAGE5_PRINTED_KEYS[n-45], n
    assert live['a'] == 'ABCD'.index(q['correct_answer'])+1
    assert live['acceptedCorrect'] == [live['a']-1]
    stem, options = q['question_text'], list(q['options'].values())
    assert stem == live['q'] and options == live['o'], n
    if n in printed.SOLUTIONS_I_PAGE5_REPAIRS:
        assert (stem, options) == printed.SOLUTIONS_I_PAGE5_REPAIRS[n], n
    assert not q['figures'] and not q['option_figures'] and not live['img'] and not any(live['optionImages'])
    assert r'\n' not in stem
assert source[45]['question_text'].count('27°C') == 3
assert source[51]['options']['B'] == '0.512' and source[51]['options']['D'] == '0.0512'
assert source[51]['options']['C'] == r'$\frac{0.512}{1.86}$'
assert 'dissolved is 1000 gm of solution' in source[21]['question_text']  # prior-page source typo retained
assert source[55]['options']['D'] == '96.01 g mol–1'
manifest = json.loads((ROOT / 'data/pdf-site-manifest.json').read_text())
assert manifest['figures'] == 719 and manifest['figures_assigned_to_answer_choices'] == 539
print('PASS Solutions I PDF p.5 Q45–58, freezing-point rows and printed keys')
