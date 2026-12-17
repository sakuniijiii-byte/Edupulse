#!/usr/bin/env python3
"""Source-checked Amines III pp.13–16 Q17–39, figures and printed key."""
import hashlib, importlib.util, json, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('review',ROOT/'scripts/pdf_amines_iii_pages13_16_overrides.py')
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
source=json.loads((ROOT/'data/chemistry-amines-ex3.json').read_text())['questions']
bank=json.loads((ROOT/'data/chemistry-nitrogen-containing-compounds-allen-pdf-amines-ex3.json').read_text())['questions']
key='DCDBBCCADCACDACBDDACDACAADCDABBDBACACDC'
assert len(key)==39 and set(r.AMINES_III_REPAIRS)==set(range(17,40))
for n in range(17,40):
    q,b=source[n-1],bank[n-1];figs=q['figures'] or [];refs=q['option_figures'] or {}
    assert q['page']==b['sourcePage']==(13 if n<=25 else 14 if n<=31 else 15 if n<=37 else 16),n
    assert q['correct_answer']==key[n-1] and b['acceptedCorrect']==['ABCD'.index(key[n-1])],n
    assert (q['question_text'],list(q['options'].values()))==r.AMINES_III_REPAIRS[n],n
    assert (b['q'],b['o'])==r.AMINES_III_REPAIRS[n],n
    prefix='pdf-figures/chemistry-amines-ex3-'
    assert b['optionImages']==[[prefix+f for f in refs.get(c,[])] for c in 'ABCD'],n
    assert b['img']==[prefix+f for f in figs if f not in sum(refs.values(),[])],n
    if n in r.AMINES_III_PANELS:
        assert figs==[f'Q{n}_fig{i}.png' for i in range(1,len(r.AMINES_III_PANELS[n])+1)],n
        assert refs==({'D':[figs[0]]} if n==23 else {} if n==38 else {c:[figs[i+(len(figs)==5)]] for i,c in enumerate('ABCD')}),n
    if n in (18,19,21,24,25,28,29,32,33,36,37,39): assert not figs and not refs,n
for n in (26,30):
    q=source[n-1];assert q['figures']==[f'Q{n}_fig{i}.png' for i in range(1,6)]
    assert q['option_figures']=={c:[f'Q{n}_fig{i}.png'] for i,c in enumerate('ABCD',2)}
# SHA-256 pins each visually inspected complete reaction/choice panel in the printed order.
checks={
    'Q17_fig1.png': '54f2b4adaa806d68655ee2263fed50a3e8e4936be0102b8fb13c7b591a9b8a51',
    'Q17_fig2.png': 'd2a9c2827e7009faa2c7221d58698fb5d63e5055de192139914e2f8fc494b8bd',
    'Q17_fig3.png': 'bae3417edb84ac3461109a280167c4d521780d5668c52dc4e45c2b20e9b52a94',
    'Q17_fig4.png': 'ba3340e06cdf4831723bc03df5e2836dcc00b3454d5174743f28108ac3c9e061',
    'Q20_fig1.png': '9a4e2e226d3b3ba4f44ecb19474662c8b5a838520e43157f32a33eaf3b27c3e5',
    'Q20_fig2.png': '59a72edca2694726f03e107357fb3b61328a8613e2d9010f9f6777fa9d58b284',
    'Q20_fig3.png': '8569d2930d1cecdc9fa916ccf37c2ef9a8c7c6360e76b4d59b76521d2512d398',
    'Q20_fig4.png': 'e1cdc384320c405ce6d5ddde27f63a15173287b41dc94e23c8265acff5b4a810',
    'Q20_fig5.png': '0222f78cefb6ce19a2b6c81f350f882dd3d8b988bffb573fa990ac82053202d1',
    'Q22_fig1.png': '802ae3ec8b41f9a3b98b98ecb9a12e2629c6eef16e97646deec30c7502bd32c2',
    'Q22_fig2.png': '7fead800850999664db62a5ab8711f5078e856031bcf038f1536617e842a8981',
    'Q22_fig3.png': 'cd3955cf6769f3647df627b492e19039bede6e306dd15e33e2163a204eee0ade',
    'Q22_fig4.png': '9d781f0f136a4774dde95f4290381b871fd5073f902934d9071020c6b44f4703',
    'Q23_fig1.png': 'df10c2550935675a929deebcfb4e646909bdd2cad9b5c89196fd248a3432e27d',
    'Q26_fig1.png': '6b942fb1eb87e5289e6f4e1466a5fc1149c395192026ff0eb8ed5a4f6d2a38ae',
    'Q26_fig2.png': 'bb7f94f1dde577b0b4b4e11bb7a71a7d65be5914fa34f255c24dd3d807488424',
    'Q26_fig3.png': '5546b9ba4b2995861536acfb66879df9943b5d6637f76885c0f843f5020ebf52',
    'Q26_fig4.png': '332e1fe16248198e98880796d383249cbf0689d2b69ecdf3d8fecdc0455837e0',
    'Q26_fig5.png': '0644ab6cb81d911d60d75c354c33dead1b0266fb60795f47a31ed3aaf045afa8',
    'Q27_fig1.png': '290b55fde8bfb9984bece3d7c4d670ff4863bec5fc513eb3fea01ff6081687ca',
    'Q27_fig2.png': 'cbfc5b60e02552dda37c3c630ee59af479ccab01fb5796040b4714a958cf596d',
    'Q27_fig3.png': '11dbf14b03ce0a37a4ff18c01a9a2c56f101aa65b73e24c6dfd259f7a60c92cc',
    'Q27_fig4.png': '4cffbbc70b39eeb020119ddddfdb0050f44c6534fe237fd8fef29eba194e4599',
    'Q30_fig1.png': 'f204a09cc88f4662e4ad056bf910ba6fa1d2c4f4c9eb8b40fa435c4323cf4a5b',
    'Q30_fig2.png': '7a5370597103683d7f65a8e6fa7d085c4a5f42c035e52fc72573fdebe6e2c19c',
    'Q30_fig3.png': 'fefaf1b9a237ec34103f7a2a2597c5b265ef15ddad7511fb6987837aa94ea1f6',
    'Q30_fig4.png': 'd8eb9721832b3b77bef6b2533a3cdcc462da63713a17b0d689f50be63db685db',
    'Q30_fig5.png': 'a25e113730e2c51f27d5eb996a5978d74fefcd315067f94d1c35c63f238ad531',
    'Q31_fig1.png': 'dc52daf4b4c9742e0f3dd73cce06728986fa6c1476e6924bcb9c647d43bf2999',
    'Q31_fig2.png': '9eec8dcfcaddc9e0908956a7e14f427fe3279514c65db0dffb48d0c5c2dc0903',
    'Q31_fig3.png': 'e8034b0f27c88cc4e67b5a3ee47517894a170990412a10d6c37488d75adefa88',
    'Q31_fig4.png': '0566c382ab609ee615254e7994f065a99a914caf951446318be05abac9f4a315',
    'Q31_fig5.png': 'fdca532653a43babcb8b508bf11d783cf007ff20945319c86dd1d5f7d0f1d688',
    'Q34_fig1.png': '2d8d3590d296806bf80987426c32c44e8f03a2a8a834d750aab56824f67f9d63',
    'Q34_fig2.png': 'ff3fa8c18dc9afa3ef406ff614e9e3e3361b0e2e14776d215a917ac0626543b8',
    'Q34_fig3.png': '79642b04dc99f64a4fc199b9887558560bda2cc4377b6933818d377516daa164',
    'Q34_fig4.png': '6b9c62b61684553d82dd046981ec74a0cf6dea3b08676dc6da819e1fa43eab72',
    'Q34_fig5.png': 'ce1515d60c25bb708000412c7c9eaa481f6eafc573016ba8e0a2c445b040efcd',
    'Q35_fig1.png': '3e53b86366139da839e46a41db6fc68bc1671f7f2fb93aa0239452cf03fdc23e',
    'Q35_fig2.png': 'd53c8b3269b821f81b9bc65f2ed992c43899cab48e67c8a918cb36cfc96f04ef',
    'Q35_fig3.png': '6a23bd961fc020e5bd157de9aa5642debfd2b07ecaace5c22845be2005071d01',
    'Q35_fig4.png': 'fd78c4c2db29c711e4421180e27e0923af31dd3659ec498645caa04c788a7fe7',
    'Q35_fig5.png': 'eef7f2d1828f95e5868e76aa9b16be37a903eaab0d130fef571aef057e301076',
    'Q38_fig1.png': '853dca549f28465e4e0961e523c354f4b697a64941da7f7b5c5d30c946465d5f',
}
with zipfile.ZipFile(ROOT/'images/chemistry-amines-ex3-figures.zip') as z:
    for name,digest in checks.items():
        raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==digest,name
        assert (ROOT/'images/pdf-figures'/('chemistry-amines-ex3-'+name)).read_bytes()==raw,name
assert len(checks)==44
m=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
assert (m['questions'],m['figures'],m['figures_assigned_to_answer_choices'])==(2642,685,500)
print('PASS Amines III pp.13–16 Q17–39, printed keys, 44 source figure hashes and Practice placement')
