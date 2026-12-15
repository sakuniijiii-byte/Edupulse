#!/usr/bin/env python3
"""Guard the visually reviewed Alcohols III source pages (11–13).

This verifies exact source/bank assignments, crop contents/positions and the
printed answer key; it does not imply a review of other exercises.
"""
import importlib.util
import io
import json
import zipfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('pages', ROOT / 'scripts/pdf_alcohols_iii_source_overrides.py')
pages = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pages)
source = json.loads((ROOT / 'data/chemistry-alcohols-phenols-and-ethers-ex3.json').read_text())
bank = json.loads((ROOT / 'data/chemistry-oxygen-containing-compounds-allen-pdf-alcohols-phenols-and-ethers-ex3.json').read_text())
assert len(source['questions']) == len(bank['questions']) == len(pages.ALCOHOLS_III_SOURCE_KEYS) == 16
with zipfile.ZipFile(ROOT / 'images' / source['document_metadata']['figure_archive']) as archive:
    for number, (original, live, printed_key) in enumerate(zip(source['questions'], bank['questions'], pages.ALCOHOLS_III_SOURCE_KEYS), 1):
        assert original['question_number'] == live['no'] == number
        assert original['page'] == live['sourcePage'] == (11 if number <= 5 else 12 if number <= 13 else 13)
        assert original['correct_answer'] == 'ABCD'[printed_key - 1] and live['a'] == printed_key
        assert original['question_text'] == live['q']
        assert list(original['options'].values()) == live['o']
        if number in pages.ALCOHOLS_III_TEXT:
            stem, choices = pages.ALCOHOLS_III_TEXT[number]
            assert original['question_text'] == stem
            if choices is not None:
                assert list(original['options'].values()) == choices
        assert live['img'] == [f'pdf-figures/chemistry-alcohols-phenols-and-ethers-ex3-{n}'
                               for n in original['figures'] or []
                               if n not in sum((v for v in (original['option_figures'] or {}).values()), [])]
        assert live['optionImages'] == [[f'pdf-figures/chemistry-alcohols-phenols-and-ethers-ex3-{n}'
                                        for n in (original['option_figures'] or {}).get(label, [])]
                                       for label in 'ABCD']
        if number in pages.ALCOHOLS_III_PANELS:
            names = [f'Q{number}_fig{i}.png' for i in range(1, len(pages.ALCOHOLS_III_PANELS[number]) + 1)]
            assert original['figures'] == names
            assert original['option_figures'] == {
                label: [names[i - 1]] for label, i in pages.ALCOHOLS_III_OPTION_IMAGES.get(number, {}).items()
            } or (not pages.ALCOHOLS_III_OPTION_IMAGES.get(number) and not original['option_figures'])
            for name in names:
                image = Image.open(io.BytesIO(archive.read(name)))
                assert image.width > 100 and image.height > 50, name
        if number in (11, 13, 16):
            assert not original['figures']
    q4 = source['questions'][3]
    assert q4['figures'] == ['Q4_fig1.png', 'Q4_fig2.png'] and not q4['option_figures']
    assert '(b) Reaction shown in the first figure' in q4['question_text']
    assert '(e) Reaction shown in the second figure' in q4['question_text']
    assert all(archive.getinfo(name).file_size > 2000 for name in q4['figures'])
    q15 = source['questions'][14]
    assert q15['option_figures'] == {label: [f'Q15_fig{index}.png']
                                      for index, label in enumerate('ABCD', 2)}
print('PASS: Alcohols III all 16 source-page keys, text, choices and stem/answer image assignments')
