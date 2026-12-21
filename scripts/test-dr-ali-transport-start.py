#!/usr/bin/env python3
"""Guard the source-reviewed start of Volume 1 Chapter 11; unresolved cells remain unscored."""
import hashlib
import json
from pathlib import Path

R=Path(__file__).resolve().parents[1]
sha=lambda raw:hashlib.sha256(raw).hexdigest()
canon=lambda obj:json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
name='biology-transport-in-plants-dr-ali-ex1b.json'
ledger=json.loads((R/'review-data/biology-transport-in-plants-dr-ali-v1-q1-29.json').read_text())
bank=json.loads((R/'data'/name).read_text())
source='DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf';chapter='Transport in Plants'
assert (bank['sourceId'],bank['sourcePdf'],bank['chapter'],bank['subject'])==('dr-ali',source,chapter,'Biology')
assert bank['exerciseLabel']=='Volume 1 · Chapter 11 · source-reviewed Q1–Q264 (fifty-one holds excluded)'
assert ledger['status']=='PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert ledger['source_pdf']==source and ledger['source_sha256']=='f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert ledger['source_render_manifest_git_blob_shas']=={'281-296':'ad0df0ae196db1aee23a92ebb3946f830155401b','313-313':'699cf8bc23a3790ccbe6be2002e70ae0ab7d370f'}
assert ledger['chapter']==chapter and ledger['bank_file']==name
assert ledger['source_question_span']==[1,29] and ledger['source_pdf_pages']==[285,286,287]
assert ledger['source_page_render_sha256']=={'285':'8af2cfdf7c1f7a73171ded629fbeabdb05999c700d43d6f94e54f85dbf636db5','286':'30479d7c8c9cc31ba6878cdfb4f63baf1bda5d8f91e1c97829294e7a8bf139a7','287':'fe0a3d23a608c14b65ea721b61983e4e33c5a7f1a91c0e9498510c5ee3f21c4a'}
assert ledger['printed_key_pdf_page']==313 and ledger['printed_key_render_sha256']=='4d4695c813f864f2a53a30c1637116d0ca4498c89276dd8466eeee20c446c6f5'
keys={1:'b',2:'c',3:'d',4:'d',5:'a',6:'d',7:'c',8:'a',9:'a',10:'b',11:'d',12:'a',13:'d',14:'c',15:'b',16:'d',17:'d',18:'d',19:'d',20:'c',21:'d',22:'a',23:'a',24:'c',25:'b',26:'a',27:'b',28:'d',29:'b'}
assert ledger['verified_printed_keys']=={str(n):keys[n] for n in range(1,30)}
held={4,5,7,9,12,13,14,26}
assert list(ledger['numbered_holds'])==[str(n) for n in sorted(held)]
assert sha(canon(ledger['numbered_holds']))=='405114973e9103fd312296d46b9a935c95c37d9b93612ce7fd07472489a56a24'
def pages(n):return [285,286] if n==8 else [286,287] if n==19 else [285] if n<=7 else [286] if n<=18 else [287]
for n in held:
    h=ledger['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages(n) and h['printed_key']==keys[n] and h['reason']
assert ledger['figures']=={}
cards=[q for q in bank['questions'] if q['no']<=29]
assert [q['no'] for q in cards]==[n for n in range(1,30) if n not in held]
assert ledger['batch_questions_sha256']==sha(canon(cards))=='878c6c94d7d9baba2e19ed6ac3a2a1c0d9526f79babc7dc68d276a9b44bdc91d'
assert [row['printed_question'] for row in ledger['published']]==[q['no'] for q in cards]
for q,row in zip(cards,ledger['published']):
    n=q['no'];pg=pages(n)[0]
    assert q['id']==q['qKey']==row['id']==f'transport-plants-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in ledger['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-281-296/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
image=R/'source-pdfs/dr-ali-review/volume-1-review-313-313/pdf-page-0313.jpg'
if image.exists():assert sha(image.read_bytes())==ledger['printed_key_render_sha256']
second=json.loads((R/'review-data/biology-transport-in-plants-dr-ali-v1-q30-55.json').read_text())
keys2={30:'c',31:'d',32:'b',33:'a',34:'b',35:'c',36:'c',37:'a',38:'c',39:'a',40:'c',41:'b',42:'c',43:'d',44:'d',45:'d',46:'a',47:'c',48:'b',49:'c',50:'d',51:'c',52:'d',53:'d',54:'a',55:'b'}
assert second['status']==ledger['status'] and second['source_pdf']==source and second['source_sha256']==ledger['source_sha256']
assert second['source_render_manifest_git_blob_shas']==ledger['source_render_manifest_git_blob_shas']
assert second['chapter']==chapter and second['bank_file']==name
assert second['source_question_span']==[30,55] and second['source_pdf_pages']==[288,289,290]
assert second['source_page_render_sha256']=={'288':'2a354af763eafb9e4b7f55a1f1412646abe780b95ad5d096c7f4672093e39fb5','289':'0e6ca62f53884b56423bca20cb64b18a41d9a1b76633f8ced3925b17745a1372','290':'56a45afda6b9c3b84e60f71d65217898621c600d37d891c06ab5f0c54ea5c247'}
assert second['printed_key_pdf_page']==313 and second['printed_key_render_sha256']==ledger['printed_key_render_sha256']
assert second['verified_printed_keys']=={str(n):keys2[n] for n in range(30,56)}
held2={31,35,36,39,41,47,49,55}
assert list(second['numbered_holds'])==[str(n) for n in sorted(held2)]
assert sha(canon(second['numbered_holds']))=='6e45fcb537c30f6f1d5500c5f5747433aef7fc3ccf11f5acef70e70c289abb5f'
def pages2(n):return [288,289] if n==42 else [289,290] if n==50 else [288] if n<=41 else [289] if n<=49 else [290]
for n in held2:
    h=second['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages2(n) and h['printed_key']==keys2[n] and h['reason']
refs2={48:'pdf-figures/biology-transport-dr-ali-v1-q48-osmosis.png',50:'pdf-figures/biology-transport-dr-ali-v1-q50-transport-modes.png'}
assert second['figures']=={refs2[48]:'945b232068ed3045941ebd4c100c3f48a0df7152f6b4ba9124de8403541dc2d1',refs2[50]:'3a43b0adb9a9328a34df704aa550f1492e3017ce567d7a468f3ac99ff031dbf0'}
for ref,digest in second['figures'].items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards2=[q for q in bank['questions'] if 30<=q['no']<=55]
assert [q['no'] for q in cards2]==[n for n in range(30,56) if n not in held2]
assert second['batch_questions_sha256']==sha(canon(cards2))=='4bca322549b422805aefb6327f0879acd44bfe6dbb53cbdbfdfbe9321c94ddc5'
assert [row['printed_question'] for row in second['published']]==[q['no'] for q in cards2]
for q,row in zip(cards2,second['published']):
    n=q['no'];pg=pages2(n)[0];imgs=[refs2[n]] if n in refs2 else []
    assert q['id']==q['qKey']==row['id']==f'transport-plants-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys2[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages2(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in second['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-281-296/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=55} | held | held2)==list(range(1,56))
assert len([q for q in bank['questions'] if q['no']<=55])==39
third=json.loads((R/'review-data/biology-transport-in-plants-dr-ali-v1-q56-78.json').read_text())
keys3={56:'c',57:'c',58:'a',59:'b',60:'d',61:'d',62:'a',63:'c',64:'b',65:'d',66:'d',67:'c',68:'d',69:'a',70:'d',71:'c',72:'c',73:'b',74:'a',75:'c',76:'a',77:'c',78:'c'}
assert third['status']==ledger['status'] and third['source_pdf']==source and third['source_sha256']==ledger['source_sha256']
assert third['source_render_manifest_git_blob_shas']==ledger['source_render_manifest_git_blob_shas']
assert third['chapter']==chapter and third['bank_file']==name
assert third['source_question_span']==[56,78] and third['source_pdf_pages']==[290,291,292]
assert third['source_page_render_sha256']=={'290':'56a45afda6b9c3b84e60f71d65217898621c600d37d891c06ab5f0c54ea5c247','291':'30ddc77513b6b432e9cd2358895675beeec545462f5e1fb5ea418674c65956d9','292':'92e1d303a1f470fa02826ee73295c64b5704844aa9454a84162f7e84e506841e'}
assert third['printed_key_pdf_page']==313 and third['printed_key_render_sha256']==ledger['printed_key_render_sha256']
assert third['verified_printed_keys']=={str(n):keys3[n] for n in range(56,79)}
held3={57,69,71}
assert list(third['numbered_holds'])==[str(n) for n in sorted(held3)]
assert sha(canon(third['numbered_holds']))=='084c5acd4708e27fe14bce2f4850cafb415683f65dbd19889c8b468705a897ee'
def pages3(n):return [290,291] if n==56 else [291] if n<=63 else [291,292] if n==64 else [292]
for n in held3:
    h=third['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages3(n) and h['printed_key']==keys3[n] and h['reason']
refs3={58:'pdf-figures/biology-transport-dr-ali-v1-q58-selective-membrane.png'}
assert third['figures']=={refs3[58]:'5381c632059b14a4d4db0e761971a98540dbccb94b5ca74cd55164de24cdb186'}
for ref,digest in third['figures'].items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards3=[q for q in bank['questions'] if 56<=q['no']<=78]
assert [q['no'] for q in cards3]==[n for n in range(56,79) if n not in held3]
assert third['batch_questions_sha256']==sha(canon(cards3))=='48341a4d54a48c3fdb086ede8238fbf7fd1940f2bc5e11513d3c763ce7167b25'
assert [row['printed_question'] for row in third['published']]==[q['no'] for q in cards3]
for q,row in zip(cards3,third['published']):
    n=q['no'];pg=pages3(n)[0];imgs=[refs3[n]] if n in refs3 else []
    assert q['id']==q['qKey']==row['id']==f'transport-plants-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys3[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages3(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in third['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-281-296/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=78} | held | held2 | held3)==list(range(1,79))
assert len([q for q in bank['questions'] if q['no']<=78])==59
fourth=json.loads((R/'review-data/biology-transport-in-plants-dr-ali-v1-q79-102.json').read_text())
keys4={79:'d',80:'d',81:'b',82:'a',83:'d',84:'a',85:'c',86:'d',87:'b',88:'d',89:'b',90:'a',91:'d',92:'d',93:'d',94:'b',95:'a',96:'b',97:'d',98:'b',99:'b',100:'b',101:'a',102:'b'}
assert fourth['status']==ledger['status'] and fourth['source_pdf']==source and fourth['source_sha256']==ledger['source_sha256']
assert fourth['source_render_manifest_git_blob_shas']==ledger['source_render_manifest_git_blob_shas']
assert fourth['chapter']==chapter and fourth['bank_file']==name
assert fourth['source_question_span']==[79,102] and fourth['source_pdf_pages']==[292,293,294]
assert fourth['source_page_render_sha256']=={'292':'92e1d303a1f470fa02826ee73295c64b5704844aa9454a84162f7e84e506841e','293':'3f985dd03ee0cc9e18138f80cb9525aa742e5f220ca8fa44b5e49c66ac4b669d','294':'578dcc1b9274aa99884218d068c20087a5f44eb3c9b59c74b5b80b2d37e5e49c'}
assert fourth['printed_key_pdf_page']==313 and fourth['printed_key_render_sha256']==ledger['printed_key_render_sha256']
assert fourth['verified_printed_keys']=={str(n):keys4[n] for n in range(79,103)}
held4={79,92}
assert list(fourth['numbered_holds'])==[str(n) for n in sorted(held4)]
assert sha(canon(fourth['numbered_holds']))=='12a21084e454a323182351e60c75868dd63d523c5372201d393c50eab06169c4'
def pages4(n):return [292,293] if n==79 else [293,294] if n==92 else [293] if n<=91 else [294]
for n in held4:
    h=fourth['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages4(n) and h['printed_key']==keys4[n] and h['reason']
assert fourth['figures']=={}
cards4=[q for q in bank['questions'] if 79<=q['no']<=102]
assert [q['no'] for q in cards4]==[n for n in range(79,103) if n not in held4]
assert fourth['batch_questions_sha256']==sha(canon(cards4))=='5f6580d031f4db299c86b601de9fabd2ae2ddf3e622dd226fb38151c5425856f'
assert [row['printed_question'] for row in fourth['published']]==[q['no'] for q in cards4]
for q,row in zip(cards4,fourth['published']):
    n=q['no'];pg=pages4(n)[0]
    assert q['id']==q['qKey']==row['id']==f'transport-plants-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys4[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages4(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in fourth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-281-296/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=102} | held | held2 | held3 | held4)==list(range(1,103))
assert len([q for q in bank['questions'] if q['no']<=102])==81
fifth=json.loads((R/'review-data/biology-transport-in-plants-dr-ali-v1-q103-127.json').read_text())
keys5={103:'a',104:'a',105:'c',106:'d',107:'c',108:'a',109:'d',110:'b',111:'a',112:'d',113:'a',114:'c',115:'d',116:'b',117:'a',118:'a',119:'c',120:'a',121:'d',122:'a',123:'b',124:'d',125:'c',126:'d',127:'c'}
assert fifth['status']==ledger['status'] and fifth['source_pdf']==source and fifth['source_sha256']==ledger['source_sha256']
assert fifth['source_render_manifest_git_blob_shas']==ledger['source_render_manifest_git_blob_shas']
assert fifth['chapter']==chapter and fifth['bank_file']==name
assert fifth['source_question_span']==[103,127] and fifth['source_pdf_pages']==[294,295,296]
assert fifth['source_page_render_sha256']=={'294':'578dcc1b9274aa99884218d068c20087a5f44eb3c9b59c74b5b80b2d37e5e49c','295':'0398d35ea729ba2b246ca6788fedb6b39e252d12ccba62bac4bbb3297b50aec4','296':'ad00fdbc2478b27d302728717b1ea155765ffb797d6b676decf443724dab4cd7'}
assert fifth['printed_key_pdf_page']==313 and fifth['printed_key_render_sha256']==ledger['printed_key_render_sha256']
assert fifth['verified_printed_keys']=={str(n):keys5[n] for n in range(103,128)}
held5={110,113,118,125}
assert list(fifth['numbered_holds'])==[str(n) for n in sorted(held5)]
assert sha(canon(fifth['numbered_holds']))=='9f81bbc4d93a8cd95fadd5f04931f5171aa109afa41cf5b5ea45a9ec23b01b64'
def pages5(n):return [294,295] if n==103 else [295,296] if n==118 else [295] if n<=117 else [296]
for n in held5:
    h=fifth['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages5(n) and h['printed_key']==keys5[n] and h['reason']
assert fifth['figures']=={}
cards5=[q for q in bank['questions'] if 103<=q['no']<=127]
assert [q['no'] for q in cards5]==[n for n in range(103,128) if n not in held5]
assert fifth['batch_questions_sha256']==sha(canon(cards5))=='1893502345055c39217a4ecd61524e172b0497506d509e5df84c6706930a2a9d'
assert [row['printed_question'] for row in fifth['published']]==[q['no'] for q in cards5]
for q,row in zip(cards5,fifth['published']):
    n=q['no'];pg=pages5(n)[0]
    assert q['id']==q['qKey']==row['id']==f'transport-plants-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys5[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages5(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in fifth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-281-296/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=127} | held | held2 | held3 | held4 | held5)==list(range(1,128))
assert len([q for q in bank['questions'] if q['no']<=127])==102
sixth=json.loads((R/'review-data/biology-transport-in-plants-dr-ali-v1-q128-148.json').read_text())
keys6={128:'b',129:'b',130:'a',131:'d',132:'d',133:'d',134:'b',135:'c',136:'d',137:'c',138:'d',139:'d',140:'d',141:'c',142:'a',143:'d',144:'b',145:'d',146:'c',147:'a',148:'d'}
assert sixth['status']==ledger['status'] and sixth['source_pdf']==source and sixth['source_sha256']==ledger['source_sha256']
assert sixth['source_render_manifest_git_blob_shas']=={'281-296':'ad0df0ae196db1aee23a92ebb3946f830155401b','297-312':'4498eaf61d1ca78139cb94f99ade97ce1d23fce0','313-313':'699cf8bc23a3790ccbe6be2002e70ae0ab7d370f'}
assert sixth['chapter']==chapter and sixth['bank_file']==name
assert sixth['source_question_span']==[128,148] and sixth['source_pdf_pages']==[296,297,298]
assert sixth['source_page_render_sha256']=={'296':'ad00fdbc2478b27d302728717b1ea155765ffb797d6b676decf443724dab4cd7','297':'eccf3605df1c13df23c9c2980832043a1efa3760cda6f1dd5e0a4225c1ecf038','298':'c473bf10d3d1c8cbd1df424a1496308f6f4eaa6ff89a73f6d618330bf3d7edd9'}
assert sixth['printed_key_pdf_page']==313 and sixth['printed_key_render_sha256']==ledger['printed_key_render_sha256']
assert sixth['verified_printed_keys']=={str(n):keys6[n] for n in range(128,149)}
held6={131,134,138,142,148}
assert list(sixth['numbered_holds'])==[str(n) for n in sorted(held6)]
assert sha(canon(sixth['numbered_holds']))=='237d60f83992b09a98f8aba7ffba318f039e2d20699f89b8508d13b586cbbe0e'
def pages6(n):return [296,297] if n==128 else [297,298] if n==138 else [297] if n<=137 else [298]
for n in held6:
    h=sixth['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages6(n) and h['printed_key']==keys6[n] and h['reason']
assert sixth['figures']=={}
cards6=[q for q in bank['questions'] if 128<=q['no']<=148]
assert [q['no'] for q in cards6]==[n for n in range(128,149) if n not in held6]
assert sixth['batch_questions_sha256']==sha(canon(cards6))=='9c3c95564bb393d84c8bddfd54fb574eb9d43fa50ee592bb33236b333066dbe6'
assert [row['printed_question'] for row in sixth['published']]==[q['no'] for q in cards6]
for q,row in zip(cards6,sixth['published']):
    n=q['no'];pg=pages6(n)[0]
    assert q['id']==q['qKey']==row['id']==f'transport-plants-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys6[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages6(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in sixth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-{"281-296" if int(page)==296 else "297-312"}/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=148} | held | held2 | held3 | held4 | held5 | held6)==list(range(1,149))
assert len([q for q in bank['questions'] if q['no']<=148])==118
seventh=json.loads((R/'review-data/biology-transport-in-plants-dr-ali-v1-q149-168.json').read_text())
keys7={149:'b',150:'b',151:'c',152:'b',153:'d',154:'c',155:'c',156:'a',157:'b',158:'d',159:'a',160:'b',161:'a',162:'c',163:'b',164:'a',165:'b',166:'d',167:'a',168:'d'}
assert seventh['status']==ledger['status'] and seventh['source_pdf']==source and seventh['source_sha256']==ledger['source_sha256']
assert seventh['source_render_manifest_git_blob_shas']=={'297-312':'4498eaf61d1ca78139cb94f99ade97ce1d23fce0','313-313':'699cf8bc23a3790ccbe6be2002e70ae0ab7d370f'}
assert seventh['chapter']==chapter and seventh['bank_file']==name
assert seventh['source_question_span']==[149,168] and seventh['source_pdf_pages']==[298,299,300]
assert seventh['source_page_render_sha256']=={'298':'c473bf10d3d1c8cbd1df424a1496308f6f4eaa6ff89a73f6d618330bf3d7edd9','299':'677b42e58a1ef61419a538a27a62269efcc8f7e64b81496334df5aa2b45487b2','300':'1c09c3dec7fbfba15ab7544056ca232f23306b841207e24f89fac4b5b3642d53'}
assert seventh['printed_key_pdf_page']==313 and seventh['printed_key_render_sha256']==ledger['printed_key_render_sha256']
assert seventh['verified_printed_keys']=={str(n):keys7[n] for n in range(149,169)}
held7={152,155,159,160,167,168}
assert list(seventh['numbered_holds'])==[str(n) for n in sorted(held7)]
assert sha(canon(seventh['numbered_holds']))=='ee342b2ca3afbdea0fc673e03dc03618750bf189494dbed10c795a10a6761b5f'
def pages7(n):return [298,299] if n==149 else [299] if n<=159 else [300]
for n in held7:
    h=seventh['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages7(n) and h['printed_key']==keys7[n] and h['reason']
assert seventh['figures']=={}
cards7=[q for q in bank['questions'] if 149<=q['no']<=168]
assert [q['no'] for q in cards7]==[n for n in range(149,169) if n not in held7]
assert seventh['batch_questions_sha256']==sha(canon(cards7))=='41210bbdf3faff51d17de75b6b5daefe9a7b3a8e109dde856d899823b559e18b'
assert [row['printed_question'] for row in seventh['published']]==[q['no'] for q in cards7]
for q,row in zip(cards7,seventh['published']):
    n=q['no'];pg=pages7(n)[0]
    assert q['id']==q['qKey']==row['id']==f'transport-plants-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys7[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages7(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in seventh['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-297-312/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=168} | held | held2 | held3 | held4 | held5 | held6 | held7)==list(range(1,169))
assert len([q for q in bank['questions'] if q['no']<=168])==132
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert name in index['files'] and index['chapterCounts']['Biology|Transport in Plants']==216

eighth=json.loads((R/'review-data/biology-transport-in-plants-dr-ali-v1-q169-184.json').read_text())
keys8={169:'a',170:'c',171:'d',172:'a',173:'b',174:'b',175:'b',176:'a',177:'a',178:'a',179:'a',180:'d',181:'a',182:'c',183:'a',184:'b'}
assert eighth['status']==ledger['status'] and eighth['source_pdf']==source and eighth['source_sha256']==ledger['source_sha256']
assert eighth['source_render_manifest_git_blob_shas']==seventh['source_render_manifest_git_blob_shas']
assert eighth['chapter']==chapter and eighth['bank_file']==name
assert eighth['source_question_span']==[169,184] and eighth['source_pdf_pages']==[300,301,302,303]
assert eighth['source_page_render_sha256']=={'300':'1c09c3dec7fbfba15ab7544056ca232f23306b841207e24f89fac4b5b3642d53','301':'b417309459d6f290810c41aa04e45c132c6db01a7651b9186c083ae6246deabf','302':'4b6c5c70c4a551c7b1ff4c5cbf8bd954022d474f51a60850db4e1cd932221031','303':'be0635ceef8c9a6b4227dd517dd0d53045450d9450b0d94476fdc59bc1744652'}
assert eighth['printed_key_pdf_page']==313 and eighth['printed_key_render_sha256']==ledger['printed_key_render_sha256']
assert eighth['verified_printed_keys']=={str(n):keys8[n] for n in range(169,185)}
held8={173}
assert list(eighth['numbered_holds'])==['173']
assert sha(canon(eighth['numbered_holds']))=='64d2b462856a154f6ced18b790124e3efe3358064a30ca691e7f2c69a6a2a109'
def pages8(n):return [300,301] if n==169 else [301,302] if n==173 else [302,303] if n==177 else [301] if n<=172 else [302] if n<=176 else [303]
assert eighth['numbered_holds']['173']['source_pdf_pages']==pages8(173)
assert eighth['numbered_holds']['173']['printed_key']==keys8[173] and eighth['numbered_holds']['173']['reason']
refs8={n:f'pdf-figures/biology-transport-dr-ali-v1-q{n}-{stem}.png' for n,stem in {169:'potato-osmosis',170:'plant-cells',171:'root-pathways',172:'thistle-funnel',174:'membrane-transport',175:'stomata',176:'neighbor-cells',178:'plasmolysis',184:'potato'}.items()}
assert set(eighth['figures'])==set(refs8.values())
for ref,digest in eighth['figures'].items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards8=[q for q in bank['questions'] if 169<=q['no']<=184]
assert [q['no'] for q in cards8]==[n for n in range(169,185) if n not in held8]
assert eighth['batch_questions_sha256']==sha(canon(cards8))=='a32154bc43c65d84896820cd55adf8a1b9a76f38fab03e943721943930427fd9'
assert [row['printed_question'] for row in eighth['published']]==[q['no'] for q in cards8]
for q,row in zip(cards8,eighth['published']):
    n=q['no'];pg=pages8(n)[0];imgs=[refs8[n]] if n in refs8 else []
    assert q['id']==q['qKey']==row['id']==f'transport-plants-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys8[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages8(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in eighth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-297-312/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=184} | held | held2 | held3 | held4 | held5 | held6 | held7 | held8)==list(range(1,185))
assert len([q for q in bank['questions'] if q['no']<=184])==147

ninth=json.loads((R/'review-data/biology-transport-in-plants-dr-ali-v1-q185-202.json').read_text())
keys9={185:'a',186:'b',187:'a',188:'d',189:'d',190:'b',191:'c',192:'b',193:'a',194:'d',195:'c',196:'a',197:'a',198:'b',199:'d',200:'a',201:'c',202:'b'}
assert ninth['status']==ledger['status'] and ninth['source_pdf']==source and ninth['source_sha256']==ledger['source_sha256']
assert ninth['source_render_manifest_git_blob_shas']==eighth['source_render_manifest_git_blob_shas']
assert ninth['chapter']==chapter and ninth['bank_file']==name
assert ninth['source_question_span']==[185,202] and ninth['source_pdf_pages']==[304,305,306]
assert ninth['source_page_render_sha256']=={'304':'b5e7156c4fa00017f8c73ba1ea205efdc1072e2d8623aa4da0925bb5487993d5','305':'7fcc7e6ec202692c14b81cb3a9f71a66a0f83843512bac77c6c64686828878c3','306':'29a00936043b95e68d863950a3de3a96a8512d9a29c29be94e5ea77ae3978f86'}
assert ninth['printed_key_pdf_page']==313 and ninth['printed_key_render_sha256']==ledger['printed_key_render_sha256']
assert ninth['verified_printed_keys']=={str(n):keys9[n] for n in range(185,203)}
held9={187,192,194,199}
assert list(ninth['numbered_holds'])==[str(n) for n in sorted(held9)]
assert sha(canon(ninth['numbered_holds']))=='0beb2c33a681d3e27f2869b70de4f5f6c2592ae4e3d1fa9e35b0a4a0127f4dd3'
def pages9(n):return [304,305] if n==193 else [304] if n<=190 else [305] if n<=192 else [306]
for n in held9:
    h=ninth['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages9(n) and h['printed_key']==keys9[n] and h['reason']
refs9={185:'pdf-figures/biology-transport-dr-ali-v1-q185-root-pathways.png',190:'pdf-figures/biology-transport-dr-ali-v1-q190-potato-graph.png'}
assert set(ninth['figures'])==set(refs9.values())
for ref,digest in ninth['figures'].items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards9=[q for q in bank['questions'] if 185<=q['no']<=202]
assert [q['no'] for q in cards9]==[n for n in range(185,203) if n not in held9]
assert ninth['batch_questions_sha256']==sha(canon(cards9))=='f4c0e4b6276162a6e7ac0c0e38e2aee7ca72619b43182b725f38d099a1570e2a'
assert [row['printed_question'] for row in ninth['published']]==[q['no'] for q in cards9]
for q,row in zip(cards9,ninth['published']):
    n=q['no'];pg=pages9(n)[0];imgs=[refs9[n]] if n in refs9 else []
    assert q['id']==q['qKey']==row['id']==f'transport-plants-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys9[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages9(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in ninth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-297-312/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=202} | held | held2 | held3 | held4 | held5 | held6 | held7 | held8 | held9)==list(range(1,203))
assert len([q for q in bank['questions'] if q['no']<=202])==161

tenth=json.loads((R/'review-data/biology-transport-in-plants-dr-ali-v1-q203-232.json').read_text())
keys10={203:'c',204:'b',205:'d',206:'d',207:'c',208:'c',209:'a',210:'b',211:'a',212:'c',213:'d',214:'d',215:'b',216:'d',217:'d',218:'a',219:'c',220:'c',221:'b',222:'c',223:'a',224:'a',225:'a',226:'b',227:'d',228:'d',229:'d',230:'b',231:'d',232:'c'}
assert tenth['status']==ledger['status'] and tenth['source_pdf']==source and tenth['source_sha256']==ledger['source_sha256']
assert tenth['source_render_manifest_git_blob_shas']==ninth['source_render_manifest_git_blob_shas']
assert tenth['chapter']==chapter and tenth['bank_file']==name
assert tenth['source_question_span']==[203,232] and tenth['source_pdf_pages']==[306,307,308,309]
assert tenth['source_page_render_sha256']=={'306':'29a00936043b95e68d863950a3de3a96a8512d9a29c29be94e5ea77ae3978f86','307':'6764695985b23b7ae494a2767d3fa89af2870fb8bebdb64fd91c5d2469269af8','308':'7baa46ab40d385f7192528ee30b9812db13193b0074f83e183387dae496c31fb','309':'09a0973421d5f446d35fb917e1769f84b5f28f7fce5aeeed4b29ea5611087355'}
assert tenth['printed_key_pdf_page']==313 and tenth['printed_key_render_sha256']==ledger['printed_key_render_sha256']
assert tenth['verified_printed_keys']=={str(n):keys10[n] for n in range(203,233)}
held10={208,209,217,218,219,222}
assert list(tenth['numbered_holds'])==[str(n) for n in sorted(held10)]
assert sha(canon(tenth['numbered_holds']))=='f883c52ed2325f7bd46a5ca6c71ac1e3b3fadca48a873e6d2bbd204e71a7b012'
def pages10(n):return [306,307] if n==203 else [307,308] if n==214 else [307] if n<=213 else [308] if n<=221 else [309]
for n in held10:
    h=tenth['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages10(n) and h['printed_key']==keys10[n] and h['reason']
refs10={220:'pdf-figures/biology-transport-dr-ali-v1-q220-water-potentials.png',221:'pdf-figures/biology-transport-dr-ali-v1-q221-pathways-table.png',226:'pdf-figures/biology-transport-dr-ali-v1-q226-sucrose.png'}
assert set(tenth['figures'])==set(refs10.values())
for ref,digest in tenth['figures'].items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards10=[q for q in bank['questions'] if 203<=q['no']<=232]
assert [q['no'] for q in cards10]==[n for n in range(203,233) if n not in held10]
assert tenth['batch_questions_sha256']==sha(canon(cards10))=='054a92ec4e44dfd9079d6e06ae3d296f7e80c3b516995c5daa97b49a74017da5'
assert [row['printed_question'] for row in tenth['published']]==[q['no'] for q in cards10]
for q,row in zip(cards10,tenth['published']):
    n=q['no'];pg=pages10(n)[0];imgs=[refs10[n]] if n in refs10 else []
    assert q['id']==q['qKey']==row['id']==f'transport-plants-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys10[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages10(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in tenth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-297-312/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=232} | held | held2 | held3 | held4 | held5 | held6 | held7 | held8 | held9 | held10)==list(range(1,233))
assert len([q for q in bank['questions'] if q['no']<=232])==185

eleventh=json.loads((R/'review-data/biology-transport-in-plants-dr-ali-v1-q233-264.json').read_text())
keys11={233:'d',234:'b',235:'d',236:'c',237:'a',238:'b',239:'b',240:'b',241:'c',242:'a',243:'b',244:'d',245:'b',246:'b',247:'d',248:'a',249:'b',250:'a',251:'b',252:'b',253:'c',254:'d',255:'a',256:'c',257:'d',258:'b',259:'a',260:'c',261:'d',262:'d',263:'d',264:'d'}
assert eleventh['status']=='CHAPTER SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert eleventh['source_pdf']==source and eleventh['source_sha256']==ledger['source_sha256']
assert eleventh['source_render_manifest_git_blob_shas']==tenth['source_render_manifest_git_blob_shas']
assert eleventh['chapter']==chapter and eleventh['bank_file']==name
assert eleventh['source_question_span']==[233,264] and eleventh['source_pdf_pages']==[310,311,312]
assert eleventh['source_page_render_sha256']=={'310':'6e572aa69a18e6933e88fc9e57adbc99fb500425ff52eb9f7550f9c8209c3f31','311':'b86af9a74f73953a62aab9e5cd40855ae77eb625c41503b08bc91dac674cf59e','312':'1b72b6a5c2d79125cdab5b7dd150c814807c1fce49df6af9a50b376e2b18f51d'}
assert eleventh['printed_key_pdf_page']==313 and eleventh['printed_key_render_sha256']==ledger['printed_key_render_sha256']
assert eleventh['verified_printed_keys']=={str(n):keys11[n] for n in range(233,265)}
held11={234,243,244,251}
assert list(eleventh['numbered_holds'])==[str(n) for n in sorted(held11)]
assert sha(canon(eleventh['numbered_holds']))=='0cc8b0a011a6eb9fc04a16b22e59a4cc05d763cf9e509e564a4342ba87b216cb'
def pages11(n):return [310] if n<=244 else [311] if n<=253 else [312]
for n in held11:
    h=eleventh['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages11(n) and h['printed_key']==keys11[n] and h['reason']
ref11='pdf-figures/biology-transport-dr-ali-v1-q257-ion-kinetics.png'
assert eleventh['figures']=={ref11:'017259277255100c6e30e831b0581b2b1d6ccd098f8d9998fa70459e48fddb81'}
assert sha((R/'images'/ref11).read_bytes())==eleventh['figures'][ref11]
cards11=[q for q in bank['questions'] if 233<=q['no']<=264]
assert [q['no'] for q in cards11]==[n for n in range(233,265) if n not in held11]
assert eleventh['batch_questions_sha256']==sha(canon(cards11))=='e87542d1a6dfe59894eb34d4f50acb975506a592ae86d3edc59f3b9278c4dc0b'
assert [row['printed_question'] for row in eleventh['published']]==[q['no'] for q in cards11]
for q,row in zip(cards11,eleventh['published']):
    n=q['no'];pg=pages11(n)[0];imgs=[ref11] if n==257 else []
    assert q['id']==q['qKey']==row['id']==f'transport-plants-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys11[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages11(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in eleventh['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-297-312/pdf-page-{int(page):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
all_holds=set().union(held,held2,held3,held4,held5,held6,held7,held8,held9,held10,held11)
assert len(all_holds)==51 and len(bank['questions'])==213
assert sorted({q['no'] for q in bank['questions']} | all_holds)==list(range(1,265))
print('PASS Volume 1 Transport in Plants Q1–Q264: 213 scored, fifty-one numbered holds; chapter fully enumerated, remaining Volume 1 chapters unreviewed')
