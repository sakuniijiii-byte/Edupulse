#!/usr/bin/env python3
"""Guard the bounded, incomplete Volume 1 Biomolecules source/key review."""
import hashlib
import json
from pathlib import Path

R=Path(__file__).resolve().parents[1]
sha=lambda raw:hashlib.sha256(raw).hexdigest()
canon=lambda obj:json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
name='biology-biomolecules-dr-ali-ex1b.json'
bank=json.loads((R/'data'/name).read_text())
audit=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q1-16.json').read_text())
source='DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
assert (bank['sourceId'],bank['sourcePdf'],bank['chapter'],bank['subject'])==('dr-ali',source,'Biomolecules','Biology')
assert bank['exerciseLabel']=='Volume 1 · Chapter 9 · source-reviewed (Q1–Q287; 51 holds excluded)'
assert len(bank['questions'])==236
assert audit['status']=='PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert audit['source_pdf']==source and audit['source_sha256']=='f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert audit['source_render_manifest_git_blob_shas']=={'217-232':'ab05c5aec54aedcbd0c0b072b3d38f038d1f0794','249-264':'22887a01639520ccf5ab5997f611e10b379263b5'}
assert audit['chapter']==bank['chapter'] and audit['bank_file']==name
assert audit['source_question_span']==[1,16] and audit['source_pdf_pages']==[217,218]
assert audit['source_page_render_sha256']=={'217':'e31053726a91fa240b6ba443656bf711755d56b22e957ac5f4c81c0a74aad2bf','218':'8553e7003729411ff8bcc1434822d3c6c874899cfb97a28d348327c96f007f64'}
assert audit['printed_key_pdf_page']==249 and audit['printed_key_render_sha256']=='e6fbf3d8a3b4f07722510f336ab7e828668e750face1759e343dd0a2b349a554'
keys='dacdacaba ccadacb'.replace(' ','')
assert audit['verified_printed_keys']=={str(n):keys[n-1] for n in range(1,17)}
assert list(audit['numbered_holds'])==['1','11']
assert sha(canon(audit['numbered_holds']))=='a0f2e3f67f740b613066b87807fe941c3c60096ec59e0d9064662875b0dd863c'
for n,page in ((1,217),(11,218)):
    h=audit['numbered_holds'][str(n)]
    assert h['printed_key']==keys[n-1] and h['reason'] and h['source_pdf_pages']==[page]
refs={3:'pdf-figures/biology-biomolecules-dr-ali-v1-q003-fractions-table.png',9:'pdf-figures/biology-biomolecules-dr-ali-v1-q009-composition-table.png',16:'pdf-figures/biology-biomolecules-dr-ali-v1-q016-peptide-groups.png'}
expected={refs[3]:'02cd63286572dc4b65f6ccf7bb196707b86fe1d9c85a526d2f49de116856d7e4',refs[9]:'f43d4a81411398ca000c86eb439cc9fa8bdb551292e7c9e3ae4a23b8b9861e32',refs[16]:'52877324a815c6be0551e76e387d8fccda92ecd2e7a28e79214a4cdaffa7ed54'}
assert audit['figures']==expected
for ref,digest in expected.items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards=[q for q in bank['questions'] if q['no']<=16]
assert [q['no'] for q in cards]==[n for n in range(1,17) if n not in (1,11)]
assert audit['batch_questions_sha256']==sha(canon(cards))=='4637e23ed66bd2844d47d4ae68d9bb57d686351303235bb619aab978c5bdd22a'
assert [row['printed_question'] for row in audit['published']]==[q['no'] for q in cards]
for q,row in zip(cards,audit['published']):
    n=q['no'];page=217 if n<=5 else 218;pages=[217,218] if n==6 else [page];imgs=[refs[n]] if n in refs else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys[n-1])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in audit['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-217-232/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
key=R/'source-pdfs/dr-ali-review/volume-1-review-249-264/pdf-page-0249.jpg'
if key.exists():assert sha(key.read_bytes())==audit['printed_key_render_sha256']
# Q17–Q37 inspected source crops, printed keys and one ribozyme hold.
later=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q17-37.json').read_text())
keys2=dict(zip(range(17,38),'dacbaadbcabbadabcadda'))
assert len(keys2)==21
assert later['status']==audit['status'] and later['source_pdf']==source and later['source_sha256']==audit['source_sha256']
assert later['source_render_manifest_git_blob_shas']==audit['source_render_manifest_git_blob_shas']
assert later['chapter']==bank['chapter'] and later['bank_file']==name
assert later['source_question_span']==[17,37] and later['source_pdf_pages']==[219,220]
assert later['source_page_render_sha256']=={'219':'74d3fd90dc64e8e11a17b083b548e6c2592387a5d04e54a9f70c4fcd8ff89a42','220':'aba22e86c94bd9de46d6086e3a354a8b2dea5f650d068487d17fb95461ff6dad'}
assert later['printed_key_pdf_page']==249 and later['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert later['verified_printed_keys']=={str(n):keys2[n] for n in range(17,38)}
assert list(later['numbered_holds'])==['33']
assert sha(canon(later['numbered_holds']))=='6f1814438ed42267e444d9091b1bcf4a31451006660e93926c0daaf41b40ce3d'
assert later['numbered_holds']['33']['printed_key']=='c' and later['numbered_holds']['33']['reason'] and later['numbered_holds']['33']['source_pdf_pages']==[220]
refs2={20:'pdf-figures/biology-biomolecules-dr-ali-v1-q020-amino-acid-structures.png',24:'pdf-figures/biology-biomolecules-dr-ali-v1-q024-zwitterion-forms.png'}
expected2={refs2[20]:'c854e5db4f74245231f4819668742dfe2f9eb6e73d6b1a16383b1cbffd89d5b7',refs2[24]:'45390b824dad57ee5893aab3c0837c8324fb70a54df2d7e05f5c9da49f9ddfce'}
assert later['figures']==expected2
for ref,digest in expected2.items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards=[q for q in bank['questions'] if 17<=q['no']<=37]
assert [q['no'] for q in cards]==[n for n in range(17,38) if n!=33]
assert later['batch_questions_sha256']==sha(canon(cards))=='94035abd7ac8a37e5c6c7a5d66ad04f1d2629992f3f446b0ea181d6ae2cee9b8'
assert [row['printed_question'] for row in later['published']]==[q['no'] for q in cards]
for q,row in zip(cards,later['published']):
    n=q['no'];page=219 if n<=26 else 220;pages=[219,220] if n==27 else [page];imgs=[refs2[n]] if n in refs2 else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys2[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in later['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-217-232/pdf-page-{int(page):04}.jpg'
    if image.exists(): assert sha(image.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no']<=37} | {1,11,33}==set(range(1,38))
# Q38–Q57: inspect split-page Q38 and retained Q39/Q53 structures.
third=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q38-57.json').read_text())
keys3=dict(zip(range(38,58),'acccdddbabbddbcccccb'))
assert len(keys3)==20 and keys3[38]=='a' and keys3[57]=='b'
assert third['status']==audit['status'] and third['source_pdf']==source and third['source_sha256']==audit['source_sha256']
assert third['source_render_manifest_git_blob_shas']==audit['source_render_manifest_git_blob_shas']
assert third['chapter']==bank['chapter'] and third['bank_file']==name
assert third['source_question_span']==[38,57] and third['source_pdf_pages']==[220,221,222]
assert third['source_page_render_sha256']=={'220':'aba22e86c94bd9de46d6086e3a354a8b2dea5f650d068487d17fb95461ff6dad','221':'be2d9220af2ae3c363e72f36c27834d8f2e163f44373c0917cbcb87dae086146','222':'dcda3e49b695514cf61fc661eb09def1ced2b6877be362c08c85d459fcc0f9dd'}
assert third['printed_key_pdf_page']==249 and third['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert third['verified_printed_keys']=={str(n):keys3[n] for n in range(38,58)}
assert list(third['numbered_holds'])==['45','50','57']
assert sha(canon(third['numbered_holds']))=='d10083b56993acb0417226966261a084ba3564568060093289199220b18a157d'
for n,page in ((45,221),(50,222),(57,222)):
    h=third['numbered_holds'][str(n)]
    assert h['printed_key']==keys3[n] and h['reason'] and h['source_pdf_pages']==[page]
refs3={39:'pdf-figures/biology-biomolecules-dr-ali-v1-q039-terminal-positions.png',53:'pdf-figures/biology-biomolecules-dr-ali-v1-q053-amino-acid-structures.png'}
expected3={refs3[39]:'1a3f3bacfc30063cc0bdc581609d72216abcf1a4ba4fda4c7f86836164f9aef5',refs3[53]:'feb4d370719afae91898256ad1a71dd5b9b4b13934cb7255a71f6a6341d60943'}
assert third['figures']==expected3
for ref,digest in expected3.items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards=[q for q in bank['questions'] if 38<=q['no']<=57]
assert [q['no'] for q in cards]==[n for n in range(38,58) if n not in (45,50,57)]
assert third['batch_questions_sha256']==sha(canon(cards))=='3cfc290232e7b895f9628fb4b18baa00ec59a88ca3b28e2ffe0ae152d367a91c'
assert [row['printed_question'] for row in third['published']]==[q['no'] for q in cards]
for q,row in zip(cards,third['published']):
    n=q['no'];page=220 if n==38 else 221 if n<=48 else 222;pages=[220,221] if n==38 else [page];imgs=[refs3[n]] if n in refs3 else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys3[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in third['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-217-232/pdf-page-{int(page):04}.jpg'
    if image.exists(): assert sha(image.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no']<=57} | {1,11,33,45,50,57}==set(range(1,58))
# Q58–Q73 lipid and protein structures: four inspected retained source crops.
fourth=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q58-73.json').read_text())
keys4=dict(zip(range(58,74),'cbbdbdcbbbcacadc'))
assert len(keys4)==16 and keys4[58]=='c' and keys4[73]=='c'
assert fourth['status']==audit['status'] and fourth['source_pdf']==source and fourth['source_sha256']==audit['source_sha256']
assert fourth['source_render_manifest_git_blob_shas']==audit['source_render_manifest_git_blob_shas']
assert fourth['chapter']==bank['chapter'] and fourth['bank_file']==name
assert fourth['source_question_span']==[58,73] and fourth['source_pdf_pages']==[223,224]
assert fourth['source_page_render_sha256']=={'223':'5225f249b7051dad936ba072613300cfa55efc78805e040d05ea7fd556272d41','224':'7b6e766d8011253bcc048fd109ecf5795909397ee2e0a74ef9de619f47d1beee'}
assert fourth['printed_key_pdf_page']==249 and fourth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert fourth['verified_printed_keys']=={str(n):keys4[n] for n in range(58,74)}
assert list(fourth['numbered_holds'])==['58','59']
assert sha(canon(fourth['numbered_holds']))=='2e42423b40567579942fdb34a194e817d97e65bcb3d977da79e27581aae2b377'
for n in (58,59):
    h=fourth['numbered_holds'][str(n)]
    assert h['printed_key']==keys4[n] and h['reason'] and h['source_pdf_pages']==[223]
refs4={60:'pdf-figures/biology-biomolecules-dr-ali-v1-q060-peptide-bond.png',68:'pdf-figures/biology-biomolecules-dr-ali-v1-q068-triglyceride.png',70:'pdf-figures/biology-biomolecules-dr-ali-v1-q070-cholesterol.png',72:'pdf-figures/biology-biomolecules-dr-ali-v1-q072-phospholipid.png'}
expected4={refs4[60]:'dfdb2007f8be15f68e479ff92d51cf0a9269f4d4827470ed535e4475e4792f20',refs4[68]:'272ce5de4a35a03d12868b528a259cf792e595e7c620da6018c437ee0adfa2a6',refs4[70]:'25911ed2128c50a714a6355dab1bdfb5c82e1b994eb538589ce07f74ca632611',refs4[72]:'9e0499cd63c9c9a58d58c85474ff913445a4b64663227b0bd193e4f7b05f6c6a'}
assert fourth['figures']==expected4
for ref,digest in expected4.items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards=[q for q in bank['questions'] if 58<=q['no']<=73]
assert [q['no'] for q in cards]==[n for n in range(58,74) if n not in (58,59)]
assert fourth['batch_questions_sha256']==sha(canon(cards))=='f8686c7b4420ef4318a037f63efc6aafee8eb9019d3acb8a45ffd8e34097f9d3'
assert [row['printed_question'] for row in fourth['published']]==[q['no'] for q in cards]
for q,row in zip(cards,fourth['published']):
    n=q['no'];page=223 if n<=67 else 224;pages=[223,224] if n==67 else [page];imgs=[refs4[n]] if n in refs4 else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys4[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in fourth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-217-232/pdf-page-{int(page):04}.jpg'
    if image.exists(): assert sha(image.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no']<=73} | {1,11,33,45,50,57,58,59}==set(range(1,74))
# Q74–Q86: seven page-cropped structures and 13 defended key cells.
fifth=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q74-86.json').read_text())
keys5=dict(zip(range(74,87),'aaacccdadbccb'))
assert len(keys5)==13
assert fifth['status']==audit['status'] and fifth['source_pdf']==source and fifth['source_sha256']==audit['source_sha256']
assert fifth['source_render_manifest_git_blob_shas']==audit['source_render_manifest_git_blob_shas']
assert fifth['chapter']==bank['chapter'] and fifth['bank_file']==name
assert fifth['source_question_span']==[74,86] and fifth['source_pdf_pages']==[225,226]
assert fifth['source_page_render_sha256']=={'225':'37b029071cd2f7d326d7467a560fbf070dd3308de32a5b30d186e861a0864579','226':'ea9bc651dfc4c7a079dfe8784cd2da7015b03cc5a1e10edadde78d4afdef2d1e'}
assert fifth['printed_key_pdf_page']==249 and fifth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert fifth['verified_printed_keys']=={str(n):keys5[n] for n in range(74,87)}
assert fifth['numbered_holds']=={}
refs5={74:'lecithin',76:'lipid-options',79:'bases',80:'nucleotide-options',81:'adenosine',84:'phosphate-ester',86:'base-nucleoside-nucleotide'}
refs5={n:f'pdf-figures/biology-biomolecules-dr-ali-v1-q{n:03}-{name}.png' for n,name in refs5.items()}
expected5=dict(zip(refs5.values(),('95c4ec0d5aecea5ddd58d741801ad5564e3b9f2960e9259c87c3c2f0c495c3c3','96c227da0163b24c7a2ac777a1fbab6459fd224b90bcf949d06c875b31e16f93','e1c3a98f7a0241310588fbd4061e1ae9e3a919553db5752230f43a2b92aa87d2','1c428ed2fa479eed9fde44ba3f31006c8c1024afee9e4a2bdf485fa3d654de25','efd6d61e0869bafb22f79cd4c94c74edd8854547ab47b383c8ebdee3a90bf9b5','a334fee06e19764a08625a08685b7240eadc6ed31e36db84ea6f4ca0e0f03c3b','b2f8fa8eaf9a0fb306886bacd39743e387f7fa21dc03ed7893a2dbc21004f507')))
assert fifth['figures']==expected5
for ref,digest in expected5.items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards=[q for q in bank['questions'] if 74<=q['no']<=86]
assert [q['no'] for q in cards]==list(range(74,87))
assert fifth['batch_questions_sha256']==sha(canon(cards))=='190bd8689790b33430eb0596b3d474041d4b851494620f73fe2ab0d7ea649e12'
assert [row['printed_question'] for row in fifth['published']]==[q['no'] for q in cards]
for q,row in zip(cards,fifth['published']):
    n=q['no'];page=225 if n<=80 else 226;imgs=[refs5[n]] if n in refs5 else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys5[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in fifth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-217-232/pdf-page-{int(page):04}.jpg'
    if image.exists(): assert sha(image.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no']<=86} | {1,11,33,45,50,57,58,59}==set(range(1,87))
# Q87–Q107: secondary metabolites, carbohydrates and one structural hold.
sixth=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q87-107.json').read_text())
keys6=dict(zip(range(87,108),'bccdbbaadcadddbbabcdb'))
assert len(keys6)==21
assert sixth['status']==audit['status'] and sixth['source_pdf']==source and sixth['source_sha256']==audit['source_sha256']
assert sixth['source_render_manifest_git_blob_shas']==audit['source_render_manifest_git_blob_shas']
assert sixth['chapter']==bank['chapter'] and sixth['bank_file']==name
assert sixth['source_question_span']==[87,107] and sixth['source_pdf_pages']==[227,228]
assert sixth['source_page_render_sha256']=={'227':'0b393c38adfd19b3cd76cde6e16d2561f4104ad2a739338c14e4e3d5f903de15','228':'ce30992101b8ec635381c3c8b43b86fcd90d3d61d9a5208529df0089399d98cb'}
assert sixth['printed_key_pdf_page']==249 and sixth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert sixth['verified_printed_keys']=={str(n):keys6[n] for n in range(87,108)}
assert list(sixth['numbered_holds'])==['106']
assert sha(canon(sixth['numbered_holds']))=='936c237a9bf2fd2e2ed3b77da5df653ff72039f7610c818eed014b931ebf1b72'
assert sixth['numbered_holds']['106']['printed_key']=='d' and sixth['numbered_holds']['106']['source_pdf_pages']==[228] and sixth['numbered_holds']['106']['reason']
refs6={103:'pdf-figures/biology-biomolecules-dr-ali-v1-q103-glucose.png',104:'pdf-figures/biology-biomolecules-dr-ali-v1-q104-ribose.png'}
expected6={refs6[103]:'c1246f55bd0e5ab79d4a2265ec992589247ec5ca1749171eea62d7541dc84202',refs6[104]:'04e20213ac50395f592d428da2aca526545d5ec3bc0a0d02a57c839df379d244'}
assert sixth['figures']==expected6
for ref,digest in expected6.items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards=[q for q in bank['questions'] if 87<=q['no']<=107]
assert [q['no'] for q in cards]==[n for n in range(87,108) if n!=106]
assert sixth['batch_questions_sha256']==sha(canon(cards))=='5ff71f4a6a101746728592892b97e893a65ab80270ead06fdea585f8a4a13240'
assert [row['printed_question'] for row in sixth['published']]==[q['no'] for q in cards]
for q,row in zip(cards,sixth['published']):
    n=q['no'];page=227 if n<=97 else 228;pages=[227,228] if n==97 else [page];imgs=[refs6[n]] if n in refs6 else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys6[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in sixth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-217-232/pdf-page-{int(page):04}.jpg'
    if image.exists(): assert sha(image.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no']<=107} | {1,11,33,45,50,57,58,59,106}==set(range(1,108))
# Q108–Q121: glycolytic energy and glycogen diagram; two conceptual holds.
seventh=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q108-121.json').read_text())
keys7=dict(zip(range(108,122),'aabcadcacbddda'))
assert len(keys7)==14
assert seventh['status']==audit['status'] and seventh['source_pdf']==source and seventh['source_sha256']==audit['source_sha256']
assert seventh['source_render_manifest_git_blob_shas']==audit['source_render_manifest_git_blob_shas']
assert seventh['chapter']==bank['chapter'] and seventh['bank_file']==name
assert seventh['source_question_span']==[108,121] and seventh['source_pdf_pages']==[229,230]
assert seventh['source_page_render_sha256']=={'229':'6f15cf3b6d3920acb0f1ce15ea56760d10420815d0ebad93df479a1f650f25ee','230':'901af2ca1ff6405681289fbf9fcdc53d8fef279002ec28389b697ee80dd6a64e'}
assert seventh['printed_key_pdf_page']==249 and seventh['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert seventh['verified_printed_keys']=={str(n):keys7[n] for n in range(108,122)}
assert list(seventh['numbered_holds'])==['120','121']
assert sha(canon(seventh['numbered_holds']))=='df405a0512b6dcaa10e745d42ba17f2e482d6201ae59c93f18cec2c58ed9ab35'
for n in (120,121):
    h=seventh['numbered_holds'][str(n)]
    assert h['printed_key']==keys7[n] and h['source_pdf_pages']==[230] and h['reason']
refs7={108:'pdf-figures/biology-biomolecules-dr-ali-v1-q108-glycogen-branch.png',110:'pdf-figures/biology-biomolecules-dr-ali-v1-q110-condensation.png'}
expected7={refs7[108]:'a0b21e46c317dbfa78f65c746936a4f730bc6843288baee1de3d4e85c7dfc721',refs7[110]:'22d1b3c45c5081e10c56a363d5947f451f7714ef52ab7221e5faab9e4b3f2e49'}
assert seventh['figures']==expected7
for ref,digest in expected7.items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards=[q for q in bank['questions'] if 108<=q['no']<=121]
assert [q['no'] for q in cards]==list(range(108,120))
assert seventh['batch_questions_sha256']==sha(canon(cards))=='ee8570681cd629fa84dfaa6985b5f56e7bbb8afb678732a10622d5290d919671'
assert [row['printed_question'] for row in seventh['published']]==[q['no'] for q in cards]
for q,row in zip(cards,seventh['published']):
    n=q['no'];page=229 if n<=114 else 230;pages=[229,230] if n==114 else [page];imgs=[refs7[n]] if n in refs7 else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys7[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in seventh['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-217-232/pdf-page-{int(page):04}.jpg'
    if image.exists(): assert sha(image.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no']<=121} | {1,11,33,45,50,57,58,59,106,120,121}==set(range(1,122))
# Q122–Q135: source-checked enzyme claims and reaction-energy graphs.
eighth=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q122-135.json').read_text())
keys8=dict(zip(range(122,136),'cdbdaddddcdbbd'))
assert len(keys8)==14
assert eighth['status']==audit['status'] and eighth['source_pdf']==source and eighth['source_sha256']==audit['source_sha256']
assert eighth['source_render_manifest_git_blob_shas']==audit['source_render_manifest_git_blob_shas']
assert eighth['chapter']==bank['chapter'] and eighth['bank_file']==name
assert eighth['source_question_span']==[122,135] and eighth['source_pdf_pages']==[230,231,232]
assert eighth['source_page_render_sha256']=={'230':'901af2ca1ff6405681289fbf9fcdc53d8fef279002ec28389b697ee80dd6a64e','231':'16ead0410efbf8cbf2fefc85beffafaa1a1ca5d0d8fc2403820ede7d1910bdb8','232':'08c23a3c7a337da920a7946f6df2cedbf59b4a6e76298c98849ef80d8de89429'}
assert eighth['printed_key_pdf_page']==249 and eighth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert eighth['verified_printed_keys']=={str(n):keys8[n] for n in range(122,136)}
held=(122,123,124,126,127,130,135)
assert list(eighth['numbered_holds'])==[str(n) for n in held]
assert sha(canon(eighth['numbered_holds']))=='84c9c4b22e9f610b0d59bde13156c62ea5b98c09ba3b925f225bba62503631ea'
for n in held:
    h=eighth['numbered_holds'][str(n)]
    assert h['printed_key']==keys8[n] and h['reason'] and h['source_pdf_pages']==([230,231] if n==122 else [231] if n<=127 else [232])
refs8={129:'pdf-figures/biology-biomolecules-dr-ali-v1-q129-energy-graphs.png',133:'pdf-figures/biology-biomolecules-dr-ali-v1-q133-energy-graph.png'}
expected8={refs8[129]:'49aa671817af16189b65d11eb91cc7b949863d2a2eeed229316a51ee9669a97e',refs8[133]:'50c056d746dea7734808b163f5379dbe81ffb0001fb2ce285f3132b65f3a9e95'}
assert eighth['figures']==expected8
for ref,digest in expected8.items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards=[q for q in bank['questions'] if 122<=q['no']<=135]
assert [q['no'] for q in cards]==[n for n in range(122,136) if n not in held]
assert eighth['batch_questions_sha256']==sha(canon(cards))=='2a82e464d17fa25ca7218fc679ba24a49ef0de1673afead186afdf34429b8cdd'
assert [row['printed_question'] for row in eighth['published']]==[q['no'] for q in cards]
for q,row in zip(cards,eighth['published']):
    n=q['no'];page=231 if n<=129 else 232;imgs=[refs8[n]] if n in refs8 else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys8[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in eighth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-217-232/pdf-page-{int(page):04}.jpg'
    if image.exists(): assert sha(image.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no']<=135} | {1,11,33,45,50,57,58,59,106,120,121,*held}==set(range(1,136))
# Q136–Q156: original pH/temperature/substrate-response figures and current EC7 hold.
ninth=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q136-156.json').read_text())
keys9=dict(zip(range(136,157),'ccddddcbaccaaddcdbcdd'))
assert len(keys9)==21
assert ninth['status']==audit['status'] and ninth['source_pdf']==source and ninth['source_sha256']==audit['source_sha256']
assert ninth['source_render_manifest_git_blob_shas']=={'233-248':'974ba77722ac37234806c9a89bf4f0d921d99c1a','249-264':'22887a01639520ccf5ab5997f611e10b379263b5'}
assert ninth['chapter']==bank['chapter'] and ninth['bank_file']==name
assert ninth['source_question_span']==[136,156] and ninth['source_pdf_pages']==[233,234]
assert ninth['source_page_render_sha256']=={'233':'d716033eebaef6c846c3b16910abc227b38002bd77183799435f5fa1aa022761','234':'68fe7aa91da975118643e314e21b27c20ca39cb3e9efd2baa386b31169833127'}
assert ninth['printed_key_pdf_page']==249 and ninth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert ninth['verified_printed_keys']=={str(n):keys9[n] for n in range(136,157)}
held=(139,140,141,144)
assert list(ninth['numbered_holds'])==[str(n) for n in held]
assert sha(canon(ninth['numbered_holds']))=='5d544df6f9c1dcc89206beaa61bef596693cdfe676e5b10d449c27d90257cfcb'
for n in held:
    h=ninth['numbered_holds'][str(n)]
    assert h['printed_key']==keys9[n] and h['reason'] and h['source_pdf_pages']==[233]
refs9={136:'ph-graphs',137:'temperature-graphs',138:'substrate-graphs'}
refs9={n:f'pdf-figures/biology-biomolecules-dr-ali-v1-q{n:03}-{name}.png' for n,name in refs9.items()}
expected9=dict(zip(refs9.values(),('47d1b87838ff49241046b6570c2526af800c655481469ebfa399d6a1c66f603f','62bb65151d7ddfde0067bc7577944862910cbf3cb03f501a9a29c8c2866e6908','8cec2174f41ca1e433cd8a5d6e5dcd338c1f4d68760b58d802010b0e4aaba782')))
assert ninth['figures']==expected9
for ref,digest in expected9.items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards=[q for q in bank['questions'] if 136<=q['no']<=156]
assert [q['no'] for q in cards]==[n for n in range(136,157) if n not in held]
assert ninth['batch_questions_sha256']==sha(canon(cards))=='809f2f3513ddd6b2e7555c96af34c6d77096e1f47a43943c765bf82663c856f8'
assert [row['printed_question'] for row in ninth['published']]==[q['no'] for q in cards]
for q,row in zip(cards,ninth['published']):
    n=q['no'];page=233 if n<=145 else 234;pages=[233,234] if n==145 else [page];imgs=[refs9[n]] if n in refs9 else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys9[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in ninth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-233-248/pdf-page-{int(page):04}.jpg'
    if image.exists(): assert sha(image.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no']<=156} | {1,11,33,45,50,57,58,59,106,120,121,122,123,124,126,127,130,135,*held}==set(range(1,157))
# Q157–Q166: one retained energy profile, two individually held cofactors/thermal cells.
tenth=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q157-166.json').read_text())
keys10=dict(zip(range(157,167),'bddbbddabd'))
assert len(keys10)==10
assert tenth['status']==audit['status'] and tenth['source_pdf']==source and tenth['source_sha256']==audit['source_sha256']
assert tenth['source_render_manifest_git_blob_shas']==ninth['source_render_manifest_git_blob_shas']
assert tenth['chapter']==bank['chapter'] and tenth['bank_file']==name
assert tenth['source_question_span']==[157,166] and tenth['source_pdf_pages']==[235,236]
assert tenth['source_page_render_sha256']=={'235':'668b1f5d40a23c5e95b7c2e0e988a6d49b41ff37e0a1be4b8c3d5a04433dbeed','236':'2ea242a1b5d844a09904276c2ffea79459292b3744307bd305f82fe4c0a0cc6e'}
assert tenth['printed_key_pdf_page']==249 and tenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert tenth['verified_printed_keys']=={str(n):keys10[n] for n in range(157,167)}
held=(158,162)
assert list(tenth['numbered_holds'])==[str(n) for n in held]
assert sha(canon(tenth['numbered_holds']))=='8938108a5c1d7c88beac462c65269b40830f7ef41be28f4a5837373da92496a5'
for n in held:
    h=tenth['numbered_holds'][str(n)]
    assert h['printed_key']==keys10[n] and h['reason'] and h['source_pdf_pages']==[235 if n==158 else 236]
ref10='pdf-figures/biology-biomolecules-dr-ali-v1-q160-energy-profile.png'
assert tenth['figures']=={ref10:'0b56890f1ac73bc83989ee72dd03c3438fcc7ed993b4fe87df6863cef361e7c1'}
raw=(R/'images'/ref10).read_bytes()
assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==tenth['figures'][ref10]
cards=[q for q in bank['questions'] if 157<=q['no']<=166]
assert [q['no'] for q in cards]==[n for n in range(157,167) if n not in held]
assert tenth['batch_questions_sha256']==sha(canon(cards))=='e44d685e3b35dba6523878ac448c180f3200610d8710679ed702eb0a870366b8'
assert [row['printed_question'] for row in tenth['published']]==[q['no'] for q in cards]
for q,row in zip(cards,tenth['published']):
    n=q['no'];page=235 if n<=161 else 236;imgs=[ref10] if n==160 else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys10[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in tenth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-233-248/pdf-page-{int(page):04}.jpg'
    if image.exists(): assert sha(image.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no']<=166} | {1,11,33,45,50,57,58,59,106,120,121,122,123,124,126,127,130,135,139,140,141,144,*held}==set(range(1,167))
# Q167–Q180: three retained graphs and nine source-identified unscored holds.
eleventh=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q167-180.json').read_text())
keys11=dict(zip(range(167,181),'cdddaabbbdbcbb'))
assert len(keys11)==14
assert eleventh['status']==audit['status'] and eleventh['source_pdf']==source and eleventh['source_sha256']==audit['source_sha256']
assert eleventh['source_render_manifest_git_blob_shas']==ninth['source_render_manifest_git_blob_shas']
assert eleventh['chapter']==bank['chapter'] and eleventh['bank_file']==name
assert eleventh['source_question_span']==[167,180] and eleventh['source_pdf_pages']==[236,237,238]
assert eleventh['source_page_render_sha256']=={'236':'2ea242a1b5d844a09904276c2ffea79459292b3744307bd305f82fe4c0a0cc6e','237':'9626b09fa85f8d3d0789d2bb1a7ad1726f67910d73d33c1a561eb57dfc3b93ce','238':'dad4dc2e15e08e2901ea4f21aa40102b613bbe850fc6b0ceec65544675a1ecf1'}
assert eleventh['printed_key_pdf_page']==249 and eleventh['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert eleventh['verified_printed_keys']=={str(n):keys11[n] for n in range(167,181)}
held=(168,169,170,171,173,176,178,179,180)
assert list(eleventh['numbered_holds'])==[str(n) for n in held]
assert sha(canon(eleventh['numbered_holds']))=='825e155155ecf9c929a47121b19f5a16f93cfcaab1f00ebdac4094050b80bd1a'
for n in held:
    h=eleventh['numbered_holds'][str(n)]
    assert h['printed_key']==keys11[n] and h['reason'] and h['source_pdf_pages']==[237 if n<=171 else 238]
refs11={167:'saturation-labels',172:'inhibition-curves',177:'axis-curve'}
refs11={n:f'pdf-figures/biology-biomolecules-dr-ali-v1-q{n:03}-{name}.png' for n,name in refs11.items()}
expected11=dict(zip(refs11.values(),('37a6e7f807b6150a80d76a71967852d0b546ffe4c7a784160248a573594da0b0','11b67b792c6c8bd23ca00dd333b37348059d7aeda1a52806796346a325aa9a89','c3ad5568c21e5f23f7a30f48bafb767b6647ec1d3c9dcc849e041d84794fab05')))
assert eleventh['figures']==expected11
for ref,digest in expected11.items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards=[q for q in bank['questions'] if 167<=q['no']<=180]
assert [q['no'] for q in cards]==[n for n in range(167,181) if n not in held]
assert eleventh['batch_questions_sha256']==sha(canon(cards))=='b555465d3b3deba0aab25d499514ab10faf0e89427865f09f4b938017f9ddbc0'
assert [row['printed_question'] for row in eleventh['published']]==[q['no'] for q in cards]
for q,row in zip(cards,eleventh['published']):
    n=q['no'];page=236 if n==167 else 237 if n<=172 else 238;pages=[236,237] if n==167 else [237,238] if n==172 else [page];imgs=[refs11[n]] if n in refs11 else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys11[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in eleventh['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-233-248/pdf-page-{int(page):04}.jpg'
    if image.exists(): assert sha(image.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no']<=180} | {1,11,33,45,50,57,58,59,106,120,121,122,123,124,126,127,130,135,139,140,141,144,158,162,*held}==set(range(1,181))
# Q181–Q195: nucleotides, DNA and fatty acids with three unscored overclaims.
twelfth=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q181-195.json').read_text())
keys12=dict(zip(range(181,196),'dcbadbbdacadcad'))
assert len(keys12)==15
assert twelfth['status']==audit['status'] and twelfth['source_pdf']==source and twelfth['source_sha256']==audit['source_sha256']
assert twelfth['source_render_manifest_git_blob_shas']==ninth['source_render_manifest_git_blob_shas']
assert twelfth['chapter']==bank['chapter'] and twelfth['bank_file']==name
assert twelfth['source_question_span']==[181,195] and twelfth['source_pdf_pages']==[239,240]
assert twelfth['source_page_render_sha256']=={'239':'281c23cd8c350c16baede0bd90952a9cca6b7d84fced084972b83a0cdbfe682d','240':'047d2ce508c853b8a0a0eb689266ddb394977420452ec134ecae33a37be7cda4'}
assert twelfth['printed_key_pdf_page']==249 and twelfth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert twelfth['verified_printed_keys']=={str(n):keys12[n] for n in range(181,196)}
held=(182,185,188)
assert list(twelfth['numbered_holds'])==[str(n) for n in held]
assert sha(canon(twelfth['numbered_holds']))=='74f3543d0d4ec8d6ff2fd1cd20036febd47d2bbf52baadab1e622f06799451e1'
for n in held:
    h=twelfth['numbered_holds'][str(n)]
    assert h['printed_key']==keys12[n] and h['reason'] and h['source_pdf_pages']==[239]
refs12={186:'dadp',191:'atp',193:'dna-components',195:'nucleoside'}
refs12={n:f'pdf-figures/biology-biomolecules-dr-ali-v1-q{n:03}-{name}.png' for n,name in refs12.items()}
expected12=dict(zip(refs12.values(),('3259d7489e9083c0f8ef71ad50f0899cfc0512b6012635d04405727af430a893','21c058f805a364a30850052ab7888ca8917884f5924cd6b928f68144ebd70fa7','1ebcc8699b4ad99c2e73cb51203b7599ffaf099600644b341c8cd82f5114b501','07dc1eafec67a6e1964c48493e7ac508eabead50fa34962d5fea388ad4199378')))
assert twelfth['figures']==expected12
for ref,digest in expected12.items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards=[q for q in bank['questions'] if 181<=q['no']<=195]
assert [q['no'] for q in cards]==[n for n in range(181,196) if n not in held]
assert twelfth['batch_questions_sha256']==sha(canon(cards))=='7db1d81c4e8ac4155990598d01b4573cda690950cf73d9951520b95a0c1ef3d6'
assert [row['printed_question'] for row in twelfth['published']]==[q['no'] for q in cards]
for q,row in zip(cards,twelfth['published']):
    n=q['no'];page=239 if n<=191 else 240;pages=[239,240] if n==191 else [page];imgs=[refs12[n]] if n in refs12 else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys12[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in twelfth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-233-248/pdf-page-{int(page):04}.jpg'
    if image.exists(): assert sha(image.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no']<=195} | {1,11,33,45,50,57,58,59,106,120,121,122,123,124,126,127,130,135,139,140,141,144,158,162,168,169,170,171,173,176,178,179,180,*held}==set(range(1,196))
# Q196–Q219: two labelled amino-acid figures and four scientifically held cells.
thirteenth=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q196-219.json').read_text())
keys13=dict(zip(range(196,220),'cbdcccbbcbdbddcaabbabdca'))
assert len(keys13)==24
assert thirteenth['status']==audit['status'] and thirteenth['source_pdf']==source and thirteenth['source_sha256']==audit['source_sha256']
assert thirteenth['source_render_manifest_git_blob_shas']==ninth['source_render_manifest_git_blob_shas']
assert thirteenth['chapter']==bank['chapter'] and thirteenth['bank_file']==name
assert thirteenth['source_question_span']==[196,219] and thirteenth['source_pdf_pages']==[241,242]
assert thirteenth['source_page_render_sha256']=={'241':'3916e1f8290382c061cc9ec67782473cd3d793f94f6cb6c32c9995ddcda1b1fe','242':'930a23f5fb584d0487713e5b77c66b2e48e955068ab305b19f2b74425aac0328'}
assert thirteenth['printed_key_pdf_page']==249 and thirteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert thirteenth['verified_printed_keys']=={str(n):keys13[n] for n in range(196,220)}
held=(201,214,215,218)
assert list(thirteenth['numbered_holds'])==[str(n) for n in held]
assert sha(canon(thirteenth['numbered_holds']))=='bca7dccfdb7bd5e9c7793b4caa1634060d26ba16bd94619ab024c1393ee6bb2a'
for n in held:
    h=thirteenth['numbered_holds'][str(n)]
    assert h['printed_key']==keys13[n] and h['reason'] and h['source_pdf_pages']==[241 if n==201 else 242]
refs13={197:'pdf-figures/biology-biomolecules-dr-ali-v1-q197-amino-acids.png',205:'pdf-figures/biology-biomolecules-dr-ali-v1-q205-tetrapeptide.png'}
expected13={refs13[197]:'a388c6adeb485426d2e30bac02ce2e4792fcb6d0dd74d78900c38d0ca6d9001b',refs13[205]:'e25c2eb27f1fee6a26a98a5236dedd697f2ef7543da6e23d8b75f5f015273947'}
assert thirteenth['figures']==expected13
for ref,digest in expected13.items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards=[q for q in bank['questions'] if 196<=q['no']<=219]
assert [q['no'] for q in cards]==[n for n in range(196,220) if n not in held]
assert thirteenth['batch_questions_sha256']==sha(canon(cards))=='5fa04a53e84efcbc22cb4738f41aaeca1171fe4e0b1ffd514e49b10956ac92d1'
assert [row['printed_question'] for row in thirteenth['published']]==[q['no'] for q in cards]
for q,row in zip(cards,thirteenth['published']):
    n=q['no'];page=241 if n<=205 else 242;pages=[241,242] if n==205 else [page];imgs=[refs13[n]] if n in refs13 else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys13[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in thirteenth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-233-248/pdf-page-{int(page):04}.jpg'
    if image.exists(): assert sha(image.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no']<=219} | {1,11,33,45,50,57,58,59,106,120,121,122,123,124,126,127,130,135,139,140,141,144,158,162,168,169,170,171,173,176,178,179,180,182,185,188,*held}==set(range(1,220))
# Q220–Q242: ribose and nucleotide alternatives; five unscored scientific ambiguities.
fourteenth=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q220-242.json').read_text())
keys14=dict(zip(range(220,243),'addaaddccdbcbccddaddbda'))
assert len(keys14)==23
assert fourteenth['status']==audit['status'] and fourteenth['source_pdf']==source and fourteenth['source_sha256']==audit['source_sha256']
assert fourteenth['source_render_manifest_git_blob_shas']==ninth['source_render_manifest_git_blob_shas']
assert fourteenth['chapter']==bank['chapter'] and fourteenth['bank_file']==name
assert fourteenth['source_question_span']==[220,242] and fourteenth['source_pdf_pages']==[243,244]
assert fourteenth['source_page_render_sha256']=={'243':'2cf9c64a05f4e4b6a10340193efe6e4bf48b39ed1e2e0d618f1f81ab782e26bd','244':'e185ffd94e143384b30993b27d9deecc7cf9a69755ffcdaa4ab09ca19391f0d7'}
assert fourteenth['printed_key_pdf_page']==249 and fourteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert fourteenth['verified_printed_keys']=={str(n):keys14[n] for n in range(220,243)}
held=(221,226,228,241,242)
assert list(fourteenth['numbered_holds'])==[str(n) for n in held]
assert sha(canon(fourteenth['numbered_holds']))=='876a5b57e76954db71395cfcac66f60251478aade9f42a947ee914b4b8303e8e'
for n in held:
    h=fourteenth['numbered_holds'][str(n)]
    assert h['printed_key']==keys14[n] and h['reason'] and h['source_pdf_pages']==[243 if n<=228 else 244]
refs14={230:'ribose',231:'amino-acids',232:'nucleotides'}
refs14={n:f'pdf-figures/biology-biomolecules-dr-ali-v1-q{n:03}-{name}.png' for n,name in refs14.items()}
expected14=dict(zip(refs14.values(),('d0e42b338c23e633d3b8fad7eadbd667d4ab0813b7a13368da1b7aeb53d41edd','af24ea5caad03a42bc5c41936c006abc49372e08ff6f33ba84a136051789b4c1','77518e34ce6076399b2004da93539e9006cfcac96be2e031fe195a1ac5bd6e4b')))
assert fourteenth['figures']==expected14
for ref,digest in expected14.items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards=[q for q in bank['questions'] if 220<=q['no']<=242]
assert [q['no'] for q in cards]==[n for n in range(220,243) if n not in held]
assert fourteenth['batch_questions_sha256']==sha(canon(cards))=='7eabfc199968a83e1db80cd6595fb7ce69cb65dee3e463aa102fe6d8b4247374'
assert [row['printed_question'] for row in fourteenth['published']]==[q['no'] for q in cards]
for q,row in zip(cards,fourteenth['published']):
    n=q['no'];page=243 if n<=231 else 244;imgs=[refs14[n]] if n in refs14 else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys14[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in fourteenth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-233-248/pdf-page-{int(page):04}.jpg'
    if image.exists(): assert sha(image.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no']<=242} | {1,11,33,45,50,57,58,59,106,120,121,122,123,124,126,127,130,135,139,140,141,144,158,162,168,169,170,171,173,176,178,179,180,182,185,188,201,214,215,218,*held}==set(range(1,243))
# Q243–Q270: page-spanning competitive inhibition and four keyed holds.
fifteenth=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q243-270.json').read_text())
keys15=dict(zip(range(243,271),'babcbddbbdbdbcccacabbdcacaab'))
assert len(keys15)==28
assert fifteenth['status']==audit['status'] and fifteenth['source_pdf']==source and fifteenth['source_sha256']==audit['source_sha256']
assert fifteenth['source_render_manifest_git_blob_shas']==ninth['source_render_manifest_git_blob_shas']
assert fifteenth['chapter']==bank['chapter'] and fifteenth['bank_file']==name
assert fifteenth['source_question_span']==[243,270] and fifteenth['source_pdf_pages']==[244,245,246]
assert fifteenth['source_page_render_sha256']=={'244':'e185ffd94e143384b30993b27d9deecc7cf9a69755ffcdaa4ab09ca19391f0d7','245':'ca677617fdb8d19ac5eeb425ef91ad59d56289b5ab620c386c0551ce29c20b25','246':'2dc8ef169149a30067812dd78f1307571b87bc6359761e347e5988186856b97a'}
assert fifteenth['printed_key_pdf_page']==249 and fifteenth['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert fifteenth['verified_printed_keys']=={str(n):keys15[n] for n in range(243,271)}
held=(255,257,264,265)
assert list(fifteenth['numbered_holds'])==[str(n) for n in held]
assert sha(canon(fifteenth['numbered_holds']))=='abb4861652efe774fbf91a3dd5089da7c5af7c9728b3e6f7c4fefc9dc94c27fc'
for n in held:
    h=fifteenth['numbered_holds'][str(n)]
    assert h['printed_key']==keys15[n] and h['reason'] and h['source_pdf_pages']==[245 if n==255 else 246]
ref15='pdf-figures/biology-biomolecules-dr-ali-v1-q252-activation-energy.png'
assert fifteenth['figures']=={ref15:'28eb9324bc86f9e07d9575f5bf621d28aa69d256dddf4f1f78386b407b61ba2d'}
raw=(R/'images'/ref15).read_bytes()
assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==fifteenth['figures'][ref15]
cards=[q for q in bank['questions'] if 243<=q['no']<=270]
assert [q['no'] for q in cards]==[n for n in range(243,271) if n not in held]
assert fifteenth['batch_questions_sha256']==sha(canon(cards))=='fd23fceb9ee02c7128129dc0058d861749d442834ae40a5214001763f1e0fe8a'
assert [row['printed_question'] for row in fifteenth['published']]==[q['no'] for q in cards]
for q,row in zip(cards,fifteenth['published']):
    n=q['no'];page=244 if n==243 else 245 if n<=256 else 246;pages=[244,245] if n==243 else [page];imgs=[ref15] if n==252 else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys15[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in fifteenth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-233-248/pdf-page-{int(page):04}.jpg'
    if image.exists(): assert sha(image.read_bytes())==digest
assert {q['no'] for q in bank['questions'] if q['no']<=270} | {1,11,33,45,50,57,58,59,106,120,121,122,123,124,126,127,130,135,139,140,141,144,158,162,168,169,170,171,173,176,178,179,180,182,185,188,201,214,215,218,221,226,228,241,242,*held}==set(range(1,271))
# Q271–Q287 closes printed chapter numbering without certifying held cards or PDF.
last=json.loads((R/'review-data/biology-biomolecules-dr-ali-v1-q271-287.json').read_text())
keys_last=dict(zip(range(271,288),'dddcaacacacbdcccd'))
assert len(keys_last)==17
assert last['status']=='COMPLETE CHAPTER-NUMBERING SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert last['source_pdf']==source and last['source_sha256']==audit['source_sha256']
assert last['source_render_manifest_git_blob_shas']==ninth['source_render_manifest_git_blob_shas']
assert last['chapter']==bank['chapter'] and last['bank_file']==name
assert last['source_question_span']==[271,287] and last['source_pdf_pages']==[247,248]
assert last['source_page_render_sha256']=={'247':'7f6e18e8ec24600f9a7a2f5d2d7da1a85dd5d7d362e777c4d7db30729cf1f9d8','248':'3050e0ffb64b2a0250643503324a81c51f68f9f14ce6e7ea5464892a1b267f7e'}
assert last['printed_key_pdf_page']==249 and last['printed_key_render_sha256']==audit['printed_key_render_sha256']
assert last['verified_printed_keys']=={str(n):keys_last[n] for n in range(271,288)}
assert list(last['numbered_holds'])==['281','287']
assert sha(canon(last['numbered_holds']))=='a712242cc9a99d6bbfffce850c158002ab81f35c10583b4334eb4d11655858fa'
for n,page in ((281,247),(287,248)):
    h=last['numbered_holds'][str(n)]
    assert h['printed_key']==keys_last[n] and h['reason'] and h['source_pdf_pages']==[page]
ref_last='pdf-figures/biology-biomolecules-dr-ali-v1-q277-uncatalyzed-curves.png'
assert last['figures']=={ref_last:'33efd52c362a294635c83a8ef3185cd6189837e47ad169e6b6b405df53da9fc6'}
raw=(R/'images'/ref_last).read_bytes()
assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==last['figures'][ref_last]
cards=[q for q in bank['questions'] if 271<=q['no']<=287]
assert [q['no'] for q in cards]==[n for n in range(271,288) if n not in (281,287)]
assert last['batch_questions_sha256']==sha(canon(cards))=='6d4f67f21622ab14e1f84ea3e12ebfc39acfcd5c8cc80f03cdd75d64bddcd7cf'
assert [row['printed_question'] for row in last['published']]==[q['no'] for q in cards]
for q,row in zip(cards,last['published']):
    n=q['no'];page=247 if n<=283 else 248;imgs=[ref_last] if n==277 else []
    assert q['id']==q['qKey']==row['id']==f'biomolecules-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys_last[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==bank['chapter'] and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in last['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-233-248/pdf-page-{int(page):04}.jpg'
    if image.exists(): assert sha(image.read_bytes())==digest
ledgers=sorted((R/'review-data').glob('biology-biomolecules-dr-ali-v1-q*.json'),key=lambda p:int(p.stem.split('-q')[-1].split('-')[0]))
assert len(ledgers)==16
all_holds={int(n) for path in ledgers for n in json.loads(path.read_text())['numbered_holds']}
assert len(all_holds)==51 and len(bank['questions'])==236
assert sorted({q['no'] for q in bank['questions']} | all_holds)==list(range(1,288))
assert not ({q['no'] for q in bank['questions']} & all_holds)
idx=json.loads((R/'data/practice-bank-index.json').read_text())
assert idx['files'].count(name)==1 and idx['chapterCounts']['Biology|Biomolecules']==1386
print('PASS Volume 1 Biomolecules Q1–Q287: 236 cards, fifty-one holds; chapter and PDF incomplete')
