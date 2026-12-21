#!/usr/bin/env python3
"""Guard source/key-reviewed Dr. Ali Respiration in Plants Q1–Q26 and holds."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha = lambda raw: hashlib.sha256(raw).hexdigest()
canon = lambda obj: json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
name = 'biology-respiration-in-plants-dr-ali-ex1b.json'
source = 'DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
chapter = 'Respiration in Plants'
bank = json.loads((R/'data'/name).read_text())
a = json.loads((R/'review-data/biology-respiration-dr-ali-v1-q1-26.json').read_text())
assert (bank['sourceId'],bank['sourcePdf'],bank['chapter'],bank['subject']) == ('dr-ali',source,chapter,'Biology')
assert bank['exerciseLabel'] == 'Volume 1 · Chapter 14 · complete chapter-numbering review (Q1–Q192; forty-seven holds excluded)'
assert a['status'] == 'PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert a['source_pdf'] == source and a['source_sha256'] == 'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert a['source_render_manifest_git_blob_shas'] == {'365-380':'056f0407b7c27682fb608bba4f2477b2d9c3df14','381-385':'ddbdac792382af2beda94cbd6aecfd6920e2f50e'}
assert a['chapter'] == chapter and a['bank_file'] == name
assert a['source_question_span'] == [1,26] and a['source_pdf_pages'] == [365,366,367]
assert a['source_page_render_sha256'] == {'365':'18abf34d87b71b00c165e86a0dd7b13dce555e9981c1399ea547211bbe3cf0aa','366':'59c67c492bbdda9f983a8098b29c0c3371ad85dd20bfafa7d6e03ac0d013ec0c','367':'21dd5dc13bf9f08b67b02297464236bdaf53acb9c0bac94fe90e6ead0f22ed02'}
assert a['printed_key_pdf_page'] == 385 and a['printed_key_render_sha256'] == '5b46b265a83ac98c81f4353a16c8856ca7f4fd12ae091e1bbcdaabebf05350c8'
keys = {1:'d',2:'d',3:'a',4:'c',5:'d',6:'d',7:'c',8:'d',9:'d',10:'b',11:'d',12:'a',13:'d',14:'b',15:'d',16:'d',17:'d',18:'d',19:'c',20:'c',21:'a',22:'b',23:'d',24:'b',25:'c',26:'c'}
assert a['verified_printed_keys'] == {str(n):keys[n] for n in range(1,27)}
held = {6,7,9,13,16}
assert list(a['numbered_holds']) == [str(n) for n in sorted(held)]
assert sha(canon(a['numbered_holds'])) == 'cd39671122d358d8e3047dd0e6df8d8026a525b1c1a60f344edf060e15900648'
def pages(n): return [365,366] if n==14 else [366,367] if n==26 else [365] if n<=13 else [366]
for n in held:
    h=a['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages(n) and h['printed_key']==keys[n] and h['reason']
assert a['figures']=={}
cards=[q for q in bank['questions'] if q['no']<=26]
assert len(cards)==21 and [q['no'] for q in cards]==[n for n in range(1,27) if n not in held]
assert a['batch_questions_sha256']==sha(canon(cards))=='742d458f14265dcdd6690b741f8bedbc85bc5ed98568407be7ed3540f407ba8f'
assert [row['printed_question'] for row in a['published']]==[q['no'] for q in cards]
for q,row in zip(cards,a['published']):
    n=q['no'];pp=pages(n)
    assert q['id']==q['qKey']==row['id']==f'respiration-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pp[0] and q['sourcePages']==row['pdf_pages']==pp
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in a['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-365-380/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
image=R/'source-pdfs/dr-ali-review/volume-1-review-381-385/pdf-page-0385.jpg'
if image.exists():assert sha(image.read_bytes())==a['printed_key_render_sha256']
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert name in index['files'] and index['chapterCounts']['Biology|Respiration in Plants']==268
second=json.loads((R/'review-data/biology-respiration-dr-ali-v1-q27-37.json').read_text())
keys2={27:'a',28:'d',29:'b',30:'a',31:'d',32:'c',33:'a',34:'d',35:'a',36:'b',37:'c'}
assert second['verified_printed_keys']=={str(n):keys2[n] for n in range(27,38)}
assert second['status']==a['status'] and second['source_pdf']==source and second['source_sha256']==a['source_sha256']
assert second['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert second['chapter']==chapter and second['bank_file']==name
assert second['source_question_span']==[27,37] and second['source_pdf_pages']==[367]
assert second['source_page_render_sha256']=={'367':a['source_page_render_sha256']['367']}
assert second['printed_key_pdf_page']==385 and second['printed_key_render_sha256']==a['printed_key_render_sha256']
assert list(second['numbered_holds'])==['29']
assert sha(canon(second['numbered_holds']))=='348f655e31036bb524a7842d31ccb155a225bae090e0175ea2fc80db6ff27e57'
assert second['numbered_holds']['29']['source_pdf_pages']==[367] and second['numbered_holds']['29']['printed_key']=='b' and second['numbered_holds']['29']['reason']
assert second['figures']=={}
cards2=[q for q in bank['questions'] if 27<=q['no']<=37]
assert len(cards2)==10 and [q['no'] for q in cards2]==[n for n in range(27,38) if n!=29]
assert second['batch_questions_sha256']==sha(canon(cards2))=='4e3b502e359b9f6262a1165de0bae72a9a3fc9a9d1c3cf8f65fdd28a307aaeaa'
assert [row['printed_question'] for row in second['published']]==[q['no'] for q in cards2]
for q,row in zip(cards2,second['published']):
    n=q['no']
    assert q['id']==q['qKey']==row['id']==f'respiration-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys2[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==367 and q['sourcePages']==row['pdf_pages']==[367]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
batches=[
 ('q38-53',38,53,{38:'a',39:'c',40:'c',41:'a',42:'d',43:'d',44:'b',45:'d',46:'d',47:'d',48:'a',49:'c',50:'a',51:'d',52:'b',53:'d'},
  {39,46,51,52},'cb0a9a85f4d0ac9504355c6de0d4c0b529fb7ac52cc6903dfc1e20b49b75efbc','bea17c1404d19557269f8e6a5017b8ddbf9bb610c0205746520d472486e81b5b',
  {367:'21dd5dc13bf9f08b67b02297464236bdaf53acb9c0bac94fe90e6ead0f22ed02',368:'3517178057bd4bd4ecd8914ff21ef8b4ee44d182cfd6ab731fd279c02e703ce5',369:'ba974d439133c9754fb02d3472fe09c74ee95f8e0a4490b911fcfaa913b9545d'},
  {'pdf-figures/biology-respiration-dr-ali-v1-q48-fermentation.png':'778f736453d8afbcac1d5d9ae1e1c66802a16227bcc682a23e84efcd879c51d6'}),
 ('q54-72',54,72,{54:'d',55:'d',56:'b',57:'b',58:'a',59:'b',60:'a',61:'b',62:'a',63:'b',64:'a',65:'b',66:'c',67:'a',68:'b',69:'d',70:'b',71:'b',72:'d'},
  {65,72},'c5cd5ed5710ae0258e0ff87d7f52a34a53ee92250d15ed669ae9124762c4965f','997b289752f50aa3fa9e1fac12207ec4c2b7b669779ecbaff7d7f19252790454',
  {369:'ba974d439133c9754fb02d3472fe09c74ee95f8e0a4490b911fcfaa913b9545d',370:'1dd4784992fea1b68dfee23f6291486a983abe3dcc4abd0ee90f3719312ba182',371:'2260ada2baabd49c05889052d60794486b61e6ec1043ebe885efdacd78380837'},
  {'pdf-figures/biology-respiration-dr-ali-v1-q54-glycolysis.png':'f1e1d9eefc3666b1ed170938ac14fe80226d4c5dcbe15674cdb054548685e06d'}),
 ('q73-86',73,86,{73:'c',74:'c',75:'b',76:'a',77:'d',78:'a',79:'a',80:'d',81:'c',82:'b',83:'a',84:'d',85:'d',86:'d'},
  {74,76,80,85},'2905f4ae075fa6f17a3b5bafb4b8ac7dffef374b86316659069c69691c6987b8','30cec5d4ba7ecef2ad05e2fc9963df9f619041a70da37e80c29bd22ec1b41b44',
  {371:'2260ada2baabd49c05889052d60794486b61e6ec1043ebe885efdacd78380837',372:'43435513cc8e2007d3ffa401779c1a16e12ea3f855f98cc5134c2e66f0c55bad',373:'4092c33c4c36b4edb674b9e8b82fb14dcf0c72f069c994c7daf896e57a33903d'},
  {'pdf-figures/biology-respiration-dr-ali-v1-q73-tca-markers.png':'5068f187ae35b15420a8d75ecffc60825a669b7fdfd9deeed5a9f8cbfb67a82f','pdf-figures/biology-respiration-dr-ali-v1-q78-tca-carbon.png':'5c2033468dea9482929384a8b59f6dd37359c60636ccf197cb628b5f334dc20d'}),
 ('q87-113',87,113,{87:'b',88:'b',89:'d',90:'c',91:'d',92:'a',93:'d',94:'d',95:'d',96:'b',97:'a',98:'b',99:'d',100:'b',101:'d',102:'a',103:'d',104:'a',105:'b',106:'c',107:'a',108:'a',109:'a',110:'b',111:'c',112:'d',113:'d'},
  {95,100,102,107,108,109,112,113},'715ad355d312b0d1ac0b99ec9a5f870079e62006169a7219dd1752c5f9374a63','9e2defaae54e57d43617d29d87beb4bd59619039c46030a14789933e9316e79e',
  {374:'c58c44077eb1ecb1937fb4c173eebffa687254f828f8fba1b9cfad39df38bca9',375:'d854f9d14ef708b63dff1e722cfe58ee9388375b27ab2bc08e215e56a93c27dd',376:'21e4a14bccb3030b6f8eaa7b8d298b85bc83705e3af4483ee0ef0ebd2edf3c79'},
  {'pdf-figures/biology-respiration-dr-ali-v1-q106-chemiosmosis.png':'ae11f10a280dbcce29fff2bb84f6abf836e17aa24a266080100a796b6ccbfe95'}),
 ('q114-144',114,144,{114:'b',115:'b',116:'b',117:'d',118:'b',119:'c',120:'a',121:'b',122:'b',123:'c',124:'c',125:'a',126:'b',127:'c',128:'a',129:'d',130:'a',131:'b',132:'d',133:'d',134:'d',135:'d',136:'a',137:'d',138:'a',139:'a',140:'b',141:'d',142:'a',143:'d',144:'d'},
  {114,120,121,125,126,127,139,140,141,143},'b2db936c9952e3e1e56fd1637a88d6891c009895d92fb3fc3a7060d07cf64615','a50eb8f7c516956c5446f0a30ce4254a9636c5181170b8add5c2d244f0f247b8',
  {377:'49179056571478a6fd386e9cae6abaa6b492043c65e29a78dfb09fcadcf961f1',378:'0c138acefb58079f3b25976373df7978ab66b02ab08b9b2ad3046b8337d9f999',379:'9c3f1578e4a39a0857c7455edeefe658877dbe953b1d1eecd6127012d576b598',380:'361bee9b0bf01d30d7e6807209f1d892cd056da632acb6a38d77fba39b43fda2'},
  {'pdf-figures/biology-respiration-dr-ali-v1-q116-ets.png':'45012286974e296d34b2f6138541d13f1e4768c95f62ffb67f8fff7936e2ebbb','pdf-figures/biology-respiration-dr-ali-v1-q117-vesicles.png':'78675f7ff4abd0696ea74abcb576f61ed652d6b30d70bdd33fd3be8a4fc85755','pdf-figures/biology-respiration-dr-ali-v1-q131-pathways.png':'2dc33165fcc3c7239a3ff6f606ec54f12a044d8d61cfbe35bcc2e4dde655e11c','pdf-figures/biology-respiration-dr-ali-v1-q142-pep.png':'e224b9e7293f0805bb466b6804b3f90ec7992570578f5dfa21a89a432506b02f'}),
 ('q145-167',145,167,{145:'a',146:'a',147:'d',148:'b',149:'c',150:'a',151:'d',152:'d',153:'a',154:'d',155:'c',156:'d',157:'b',158:'a',159:'b',160:'b',161:'c',162:'c',163:'c',164:'c',165:'c',166:'c',167:'c'},
  {148,150,157,158,166,167},'be97870fee23944fa8b496d53f8591f280efb86a9e4784ef62cd722d79e4039c','1437d8f0cfc549a71490dd78acb386d50594ce7cfb0ae2e2c647a978af8c1263',
  {380:'361bee9b0bf01d30d7e6807209f1d892cd056da632acb6a38d77fba39b43fda2',381:'962e84312728a067829cf1aa8e62fb8c7dacb4acf9e7a069cbbe20094412694a',382:'17e2329c828ca4aa99b945ceccef8ca0fee63984be1d9936f736231d9e1952f1'},
  {'pdf-figures/biology-respiration-dr-ali-v1-q149-yeast.png':'d59e5fc857c6a1fc78b61aa8401ba7e826286270381bffd84dc51eaf104b35d4','pdf-figures/biology-respiration-dr-ali-v1-q162-decarboxylation.png':'a9f3cfb4bc274be79d5f5faf0e626b4c024d46755a99c6c379de17e15e608abd'}),
 ('q168-192',168,192,{168:'d',169:'a',170:'b',171:'c',172:'d',173:'b',174:'c',175:'b',176:'a',177:'c',178:'c',179:'b',180:'b',181:'a',182:'d',183:'b',184:'d',185:'a',186:'b',187:'b',188:'b',189:'b',190:'c',191:'b',192:'b'},
  {169,172,178,181,182,184,189},'8f3f20aa366cd19fc0c8d5b31c32af8df938dc4a5836c1a9d87dac396c2c2a01','6fb14451cc90c29f00bc4980f072ce3ac3a1803a8093965912b4bc2081c9ff04',
  {383:'e9d99b9b76211006d0dbfa1ddedc39e12b0fb6b8e2efac80f545517ea7171caf',384:'c6cb0e69545924da277ca32e95e120e5a3bcd0c80ce520c5cf479fd2a8b236c9'},
  {'pdf-figures/biology-respiration-dr-ali-v1-q176-pep.png':'705b8bbce2b4fdc12baf0133890b3e7a9d1dd199685499796b0fb67fe195920d'}),
]
all_held=held|{29}
for label,first,last,keymap,held_batch,card_digest,hold_digest,page_hashes,figures in batches:
    ledger=json.loads((R/f'review-data/biology-respiration-dr-ali-v1-{label}.json').read_text())
    assert ledger['status']==a['status'] and ledger['source_pdf']==source and ledger['source_sha256']==a['source_sha256']
    assert ledger['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
    assert ledger['chapter']==chapter and ledger['bank_file']==name and ledger['source_question_span']==[first,last]
    assert ledger['source_pdf_pages']==list(page_hashes)
    assert ledger['source_page_render_sha256']=={str(k):v for k,v in page_hashes.items()}
    assert ledger['printed_key_pdf_page']==385 and ledger['printed_key_render_sha256']==a['printed_key_render_sha256']
    assert ledger['verified_printed_keys']=={str(n):keymap[n] for n in range(first,last+1)}
    assert set(map(int,ledger['numbered_holds']))==held_batch
    assert sha(canon(ledger['numbered_holds']))==hold_digest
    for n,h in ledger['numbered_holds'].items():
        assert h['printed_key']==keymap[int(n)] and h['reason'] and h['source_pdf_pages']
        assert set(h['source_pdf_pages']).issubset(page_hashes)
    assert ledger['figures']==figures
    for ref,digest in figures.items():
        image=(R/'images'/ref).read_bytes()
        assert image.startswith(b'\x89PNG\r\n\x1a\n') and sha(image)==digest
    cards_batch=[q for q in bank['questions'] if first<=q['no']<=last]
    assert [q['no'] for q in cards_batch]==[n for n in range(first,last+1) if n not in held_batch]
    assert ledger['batch_questions_sha256']==sha(canon(cards_batch))==card_digest
    assert [entry['printed_question'] for entry in ledger['published']]==[q['no'] for q in cards_batch]
    for q,row in zip(cards_batch,ledger['published']):
        n=q['no'];pp=q['sourcePages']
        assert q['id']==q['qKey']==row['id']==f'respiration-dr-ali-v1-q{n:03}'
        assert q['a']==row['printed_key']==ord(keymap[n])-96 and q['acceptedCorrect']==[q['a']-1]
        assert q['sourcePage']==row['pdf_page']==pp[0] and pp==row['pdf_pages'] and set(pp).issubset(page_hashes)
        assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
        assert q['c']==q['topic']==chapter and q['lockOrder'] is True
        assert q['img']==row['figure_refs'] and set(q['img']).issubset(figures)
        assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    for pg,digest in page_hashes.items():
        image=R/f'source-pdfs/dr-ali-review/{"volume-1-review-365-380" if pg<=380 else "volume-1-review-381-385"}/pdf-page-{pg:04}.jpg'
        if image.exists(): assert sha(image.read_bytes())==digest
    all_held|=held_batch
assert len(bank['questions'])==145
assert sorted({q['no'] for q in bank['questions']}|all_held)==list(range(1,193))
assert len(all_held)==47
print('PASS Volume 1 Respiration Q1–Q192: 145 scored, 47 numbered holds; full chapter numbering, production unverified')
