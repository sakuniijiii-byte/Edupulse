#!/usr/bin/env python3
"""Pin source-checked Atomic Structure I pp.5–7 answers and level charts."""
import hashlib
import importlib.util
import json
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('spectra', ROOT / 'scripts/pdf_atomic_i_spectra_overrides.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
source = json.loads((ROOT/'data/chemistry-atomic-structure-ex1.json').read_text())['questions']
bank = json.loads((ROOT/'data/chemistry-structure-of-atom-allen-pdf-atomic-structure-ex1.json').read_text())['questions']
assert len(m.ATOMIC_I_SPECTRA) == len(m.ATOMIC_I_SPECTRA_KEYS) == 15
for n, (stem, choices) in m.ATOMIC_I_SPECTRA.items():
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == (5 if n == 57 else 6 if n <= 71 else 7)
    assert q['question_text'] == live['q'] == stem
    assert list(q['options'].values()) == live['o'] == choices
    assert q['correct_answer'] == m.ATOMIC_I_SPECTRA_KEYS[n] == 'ABCD'[live['a']-1]
    assert live['acceptedCorrect'] == [live['a']-1]
symbol_spec = importlib.util.spec_from_file_location('symbols', ROOT / 'scripts/pdf_atomic_i_quantum_symbols.py')
symbols = importlib.util.module_from_spec(symbol_spec)
symbol_spec.loader.exec_module(symbols)
assert len(symbols.ATOMIC_I_QUANTUM_SYMBOLS) == len(symbols.ATOMIC_I_QUANTUM_KEYS) == 8
for n, (stem, choices) in symbols.ATOMIC_I_QUANTUM_SYMBOLS.items():
    q, live = source[n-1], bank[n-1]
    assert q['question_number'] == live['no'] == n
    assert q['page'] == live['sourcePage'] == (7 if n == 90 else 8 if n <= 105 else 9)
    assert q['question_text'] == live['q'] == stem
    assert list(q['options'].values()) == live['o'] == choices
    assert q['correct_answer'] == symbols.ATOMIC_I_QUANTUM_KEYS[n] == 'ABCD'[live['a']-1]
    assert live['acceptedCorrect'] == [live['a']-1]
for n, digest in {69: '1c6219591e87b5fa815a201aa63b72fbb74c8f7522600c3f29e124c8efc3f89a',
                  71: 'adb9b03b031cc2f5ff067ea63a6723b029f009fe2d26e2535e0381b29dba0089'}.items():
    q, live = source[n-1], bank[n-1]
    name = f'Q{n}_fig1.png'
    assert q['figures'] == [name] and q['has_figure'] and q['option_figures'] is None
    assert live['img'] == [f'pdf-figures/chemistry-atomic-structure-ex1-{name}']
    assert live['optionImages'] == [[], [], [], []]
    with ZipFile(ROOT/'images/chemistry-atomic-structure-ex1-figures.zip') as archive:
        image = archive.read(name)
    assert hashlib.sha256(image).hexdigest() == digest
    assert (ROOT/'images'/live['img'][0]).read_bytes() == image
manifest = json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (manifest['questions'],manifest['figures'],manifest['figures_assigned_to_answer_choices']) == (2642,686,500)
print('PASS: 15 Atomic I spectra/de-Broglie rows, 8 azimuthal-symbol rows, printed keys and two intact level charts in Practice')
