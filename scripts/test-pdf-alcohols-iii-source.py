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
# Whole source-panel bytes inspected against pp.11–13, including all four
# independently numbered Q15 alkene/bromide product pairs.
assert 'Electrophilic addition' in source['questions'][3]['question_text']
assert 'treatment with hot concentrated HI' in source['questions'][15]['question_text']
checks={
    'Q1_fig1.png': 'b88f8af5358d1c10ce862e8b5e9f6c415e200873b0cd9eb5534d8c13a9cdb6d6',
    'Q1_fig2.png': '8349411732d2add5dd2608e4e443e5e90afa5f001cbaa35761838fd1f23a4457',
    'Q1_fig3.png': '70fa008b2783e03767997b15054cca7c5522430488bf007328a2f4c549e64487',
    'Q1_fig4.png': 'c9fe0b8c8b7033f7b82c31585780f137b63d702fdd4fdaf2247f2878d1ed99b8',
    'Q1_fig5.png': '879600587052466bbe9500fec007bf5b50a290192c8b164ff727dd040bb42c79',
    'Q2_fig1.png': 'c59f88198d441a89396930905abe2eab99308dc07b79dc805ad4454afccf36eb',
    'Q4_fig1.png': 'a860b7c9ba3b59ef1924c99b402eaefb56ba4a447fa6e6336ec5bfc6513a105e',
    'Q4_fig2.png': '16150cafd3c222211df300edd27570c0236915368452eaa520320e87d09f4ed4',
    'Q5_fig1.png': '462192b2bdd3326d5de6cd8d872d546c60d515faa63b494ecf1a95be8e5a262d',
    'Q5_fig2.png': 'ac25574b7a2f0ad7f68cbed07411b0d91591658597c3b4f000eb1b51e2532535',
    'Q5_fig3.png': '4983bd4322322557501bc125359cfcacead62c1c3b2351d31f88a0eecc463f40',
    'Q5_fig4.png': '72db878f858ec818874566bf7da1d6ef947dbce22e35723da40782d2a13d1e43',
    'Q5_fig5.png': '7ffe86bb491eef027a7858f7cf9e40cb0895b5f36d48374fabcbd9043277afb4',
    'Q8_fig1.png': '81cd4b77b6f638405043ae896ec2ad30cc12bdf999f90adefe426f25c86eeb25',
    'Q8_fig2.png': 'a42f7d34cf205963de76fd12c1b1c3fb0a506b57e33e77457c74658785151755',
    'Q8_fig3.png': '66edae22c9ee23c145cb2d02f2706f0b73210decef1ee68335ccec5c7687776d',
    'Q8_fig4.png': '67bde96f4515a28f646c75c1a1820b0f6889a9ef862f4a797bffb4e627a0480b',
    'Q8_fig5.png': '756a8a6642703fdfcbb344f0b242271da4051f9dc1e9909ae2b517876e52c445',
    'Q9_fig1.png': '0999e449ca886e191f869c548bd2bced05e951a574dff3c8f23fdca43baf28b8',
    'Q10_fig1.png': '9889c5d9070b1bd922317d3aea20bef5b28e2efe545927cee684275d4fb66e67',
    'Q10_fig2.png': 'b10a6507878d061290c7e3e4282f00ad2e8953ede61af2ed0989037939a20929',
    'Q10_fig3.png': '49753d8abcd4598e9bc7f0da88ce43708b5b06b65f1b0d1d47278639062c6b98',
    'Q10_fig4.png': '5b597c9ab53685c6534d8cc71e1ea5b04fdde2946eed968c8c0dae3d1fe4ce6c',
    'Q10_fig5.png': '9e9ecf22844181ef8116aa3ed2bd9a7d3d9fc7ce7fd64f1ed3ca977e30f615db',
    'Q15_fig1.png': '774859a7b14ee991d268b7fa41abf2a338f9e0dbdc72f5448080ce8232653dbc',
    'Q15_fig2.png': '8024b58e9a2be4430e99460706ce278ba72d85692b6c4c0a78c2852dabb6da16',
    'Q15_fig3.png': 'ff774e6c5bfd08ded7e40eee30e2b5330c5d0f4d646b89bb357ef904e0b6088d',
    'Q15_fig4.png': '92b9c67a8b6fef1942b4585b191d2e384002eabe94d73abd3aecfce5ebd5ad8b',
    'Q15_fig5.png': 'e61af3e5c9816deeb4303fb0f729578e9e77caaf5884e1dbe518f772f126dead',
}
assert len(checks)==29
with zipfile.ZipFile(ROOT/'images'/source['document_metadata']['figure_archive']) as z:
    for name,digest in checks.items():
        raw=z.read(name)
        assert __import__('hashlib').sha256(raw).hexdigest()==digest,name
        assert (ROOT/'images/pdf-figures'/('chemistry-alcohols-phenols-and-ethers-ex3-'+name)).read_bytes()==raw,name
print('PASS: Alcohols III all 16 source-page keys, text, choices and stem/answer image assignments')
