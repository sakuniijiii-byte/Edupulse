#!/usr/bin/env python3
"""Guard reviewed Mineral Nutrition Q1–Q202 against source/key and numbered holds."""
import hashlib
import json
from pathlib import Path

R=Path(__file__).resolve().parents[1]
sha=lambda raw:hashlib.sha256(raw).hexdigest()
canon=lambda obj:json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
name='biology-mineral-nutrition-dr-ali-ex1b.json'
bank=json.loads((R/'data'/name).read_text())
a=json.loads((R/'review-data/biology-mineral-nutrition-dr-ali-v1-q1-29.json').read_text())
source='DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf';chapter='Mineral Nutrition'
assert (bank['sourceId'],bank['sourcePdf'],bank['chapter'],bank['subject'])==('dr-ali',source,chapter,'Biology')
assert bank['exerciseLabel']=='Volume 1 · Chapter 12 · complete numbering review (Q1–Q202; forty-one holds excluded)'
assert a['status']=='PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert a['source_pdf']==source and a['source_sha256']=='f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert a['source_render_manifest_git_blob_shas']=={'314-329':'3912e37699bf1f34038cc6e26544dad55b4a5577','330-332':'864da128dd6314029c513e2851ca9d4caf6a3181'}
assert a['chapter']==chapter and a['bank_file']==name
assert a['source_question_span']==[1,29] and a['source_pdf_pages']==[314,315]
assert a['source_page_render_sha256']=={'314':'f7a3beabf02e869a901c9706ab3f5a12b981238f7677f6e21d0cb5ca61642a4e','315':'599a29591d69590510d1aab3cea1a85e3593b6466cd9e8c87bf78c77b1adf6d4'}
assert a['printed_key_pdf_page']==332 and a['printed_key_render_sha256']=='ee303c5a3fcb6fee30f508e68e4709322bff45f1f928897c29a6f4680656620f'
keys=dict(zip(map(str,range(1,30)),'baac caabbadbdabccdbbaabacacbc'.replace(' ','')))
assert len(keys)==29 and a['verified_printed_keys']==keys
held={3,7,20,21}
assert list(a['numbered_holds'])==[str(n) for n in sorted(held)]
assert sha(canon(a['numbered_holds']))=='47e67ffc4ee3a564433a1512d3b75c892ede342a44263300a43ce2fb127ea915'
for n in held:
    h=a['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==([314] if n<=13 else [315]) and h['printed_key']==keys[str(n)] and h['reason']
assert a['figures']=={}
cards=[q for q in bank['questions'] if q['no']<=29]
assert len(cards)==25 and [q['no'] for q in cards]==[n for n in range(1,30) if n not in held]
assert a['batch_questions_sha256']==sha(canon(cards))=='a9ba649e3cd2e41283549e48e8b6ba09853ccaecd7d5a81b6fb186b6f3c64839'
assert [row['printed_question'] for row in a['published']]==[q['no'] for q in cards]
for q,row in zip(cards,a['published']):
    n=q['no'];pg=314 if n<=13 else 315
    assert q['id']==q['qKey']==row['id']==f'mineral-nutrition-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys[str(n)])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==[pg]
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in a['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-314-329/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
image=R/'source-pdfs/dr-ali-review/volume-1-review-330-332/pdf-page-0332.jpg'
if image.exists():assert sha(image.read_bytes())==a['printed_key_render_sha256']
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert name in index['files'] and index['chapterCounts']['Biology|Mineral Nutrition']==165


second=json.loads((R/'review-data/biology-mineral-nutrition-dr-ali-v1-q30-50.json').read_text())
keys2=dict(zip(map(str,range(30,51)), 'caaadc aadacbbac abccdd'.replace(' ','')))
assert len(keys2)==21 and second['verified_printed_keys']==keys2
assert second['status']==a['status'] and second['source_pdf']==source and second['source_sha256']==a['source_sha256']
assert second['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert second['chapter']==chapter and second['bank_file']==name
assert second['source_question_span']==[30,50] and second['source_pdf_pages']==[315,316,317]
assert second['source_page_render_sha256']=={'315':'599a29591d69590510d1aab3cea1a85e3593b6466cd9e8c87bf78c77b1adf6d4','316':'3972e528607dcfb144cfc18b0338ece2bd855f486ea9a682dcba837bfeb53574','317':'1a6bdc2ac9ccad2e0f987892ee93ccd99aa8cd18f533900d0ea0a7d6175d2a92'}
assert second['printed_key_pdf_page']==332 and second['printed_key_render_sha256']==a['printed_key_render_sha256']
held2={32,36,38,39}
assert list(second['numbered_holds'])==[str(n) for n in sorted(held2)]
assert sha(canon(second['numbered_holds']))=='64850a891707ecc015e9460eceb8ba56ff7db188cc666fad0023941adf0514d0'
def pages2(n):return [315,316] if n==30 else [316,317] if n==42 else [316] if n<=41 else [317]
for n in held2:
    h=second['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages2(n) and h['printed_key']==keys2[str(n)] and h['reason']
ref='pdf-figures/biology-mineral-dr-ali-v1-q43-match.png'
assert second['figures']=={ref:'4ae825c9d9227032903300c2d0651589b07d2f47698575690553dde1eda1113d'}
assert sha((R/'images'/ref).read_bytes())==second['figures'][ref]
cards2=[q for q in bank['questions'] if 30<=q['no']<=50]
assert len(cards2)==17 and [q['no'] for q in cards2]==[n for n in range(30,51) if n not in held2]
assert second['batch_questions_sha256']==sha(canon(cards2))=='10ddd8471d5425e7b8aff086d4b630381ea87d0e1e69ae7e2ab532586f72c3c2'
assert [row['printed_question'] for row in second['published']]==[q['no'] for q in cards2]
for q,row in zip(cards2,second['published']):
    n=q['no'];pg=pages2(n)[0];imgs=[ref] if n==43 else []
    assert q['id']==q['qKey']==row['id']==f'mineral-nutrition-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys2[str(n)])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages2(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in second['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-314-329/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=50} | held | held2)==list(range(1,51))
assert len([q for q in bank['questions'] if q['no']<=50])==42


third=json.loads((R/'review-data/biology-mineral-nutrition-dr-ali-v1-q51-76.json').read_text())
keys3={51:'d',52:'c',53:'a',54:'c',55:'d',56:'a',57:'d',58:'a',59:'c',60:'a',61:'b',62:'c',63:'a',64:'c',65:'d',66:'c',67:'b',68:'c',69:'a',70:'c',71:'b',72:'c',73:'b',74:'c',75:'d',76:'b'}
assert third['verified_printed_keys']=={str(n):keys3[n] for n in range(51,77)}
assert third['status']==a['status'] and third['source_pdf']==source and third['source_sha256']==a['source_sha256']
assert third['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert third['chapter']==chapter and third['bank_file']==name
assert third['source_question_span']==[51,76] and third['source_pdf_pages']==[318,319]
assert third['source_page_render_sha256']=={'318':'edf8347e3ccbeb677f93d193ee4442690296579e396214a623f66877c289222f','319':'152619753669e96031cb701eb8b323166f2c61b91f58734de65352f5e7367e96'}
assert third['printed_key_pdf_page']==332 and third['printed_key_render_sha256']==a['printed_key_render_sha256']
held3={57,60,63,69}
assert list(third['numbered_holds'])==[str(n) for n in sorted(held3)]
assert sha(canon(third['numbered_holds']))=='dd18a4b0e12f054bdc7e04ae88c1a7c63a3b33d31d28ef068fe67bba32e763cf'
def pages3(n):return [318,319] if n==59 else [318] if n<=58 else [319]
for n in held3:
    h=third['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages3(n) and h['printed_key']==keys3[n] and h['reason']
assert third['figures']=={}
cards3=[q for q in bank['questions'] if 51<=q['no']<=76]
assert len(cards3)==22 and [q['no'] for q in cards3]==[n for n in range(51,77) if n not in held3]
assert third['batch_questions_sha256']==sha(canon(cards3))=='0b0f805984ee2334f35bb31deeda0665ad66f247c1c9379a8b5ee8417bdad4fa'
assert [row['printed_question'] for row in third['published']]==[q['no'] for q in cards3]
for q,row in zip(cards3,third['published']):
    n=q['no'];pg=pages3(n)[0]
    assert q['id']==q['qKey']==row['id']==f'mineral-nutrition-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys3[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages3(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in third['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-314-329/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=76} | held | held2 | held3)==list(range(1,77))
assert len([q for q in bank['questions'] if q['no']<=76])==64


fourth=json.loads((R/'review-data/biology-mineral-nutrition-dr-ali-v1-q77-104.json').read_text())
keys4={77:'c',78:'d',79:'a',80:'a',81:'d',82:'d',83:'b',84:'c',85:'a',86:'b',87:'c',88:'a',89:'c',90:'b',91:'d',92:'b',93:'d',94:'a',95:'c',96:'b',97:'c',98:'d',99:'d',100:'c',101:'b',102:'c',103:'c',104:'c'}
assert fourth['verified_printed_keys']=={str(n):keys4[n] for n in range(77,105)}
assert fourth['status']==a['status'] and fourth['source_pdf']==source and fourth['source_sha256']==a['source_sha256']
assert fourth['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert fourth['chapter']==chapter and fourth['bank_file']==name
assert fourth['source_question_span']==[77,104] and fourth['source_pdf_pages']==[320,321]
assert fourth['source_page_render_sha256']=={'320':'d60deeeab411e6bc0bbe82b087cb83581122e708c4a7ba0cb86dc48304c143c6','321':'c500f2aad7f958874df781b301c6e3606cbfd6d4c25f45fce9f96f4133332dbb'}
assert fourth['printed_key_pdf_page']==332 and fourth['printed_key_render_sha256']==a['printed_key_render_sha256']
held4={80,81,95,102}
assert list(fourth['numbered_holds'])==[str(n) for n in sorted(held4)]
assert sha(canon(fourth['numbered_holds']))=='11838c0d588b6e4fa6f543b8bc6bdff2f25328860c608fdaf349ceb2078ae090'
def pages4(n):return [320] if n<=92 else [321]
for n in held4:
    h=fourth['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages4(n) and h['printed_key']==keys4[n] and h['reason']
assert fourth['figures']=={}
cards4=[q for q in bank['questions'] if 77<=q['no']<=104]
assert len(cards4)==24 and [q['no'] for q in cards4]==[n for n in range(77,105) if n not in held4]
assert fourth['batch_questions_sha256']==sha(canon(cards4))=='c9c07faf0f4e680796de3b28a10b1e074d301c6ac45712f41b90f9ceec136747'
assert [row['printed_question'] for row in fourth['published']]==[q['no'] for q in cards4]
for q,row in zip(cards4,fourth['published']):
    n=q['no'];pg=pages4(n)[0]
    assert q['id']==q['qKey']==row['id']==f'mineral-nutrition-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys4[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages4(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in fourth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-314-329/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=104} | held | held2 | held3 | held4)==list(range(1,105))
assert len([q for q in bank['questions'] if q['no']<=104])==88


fifth=json.loads((R/'review-data/biology-mineral-nutrition-dr-ali-v1-q105-132.json').read_text())
keys5={105:'d',106:'b',107:'c',108:'d',109:'b',110:'b',111:'c',112:'d',113:'d',114:'c',115:'b',116:'a',117:'d',118:'d',119:'a',120:'a',121:'a',122:'d',123:'d',124:'b',125:'c',126:'d',127:'d',128:'d',129:'c',130:'d',131:'d',132:'a'}
assert fifth['verified_printed_keys']=={str(n):keys5[n] for n in range(105,133)}
assert fifth['status']==a['status'] and fifth['source_pdf']==source and fifth['source_sha256']==a['source_sha256']
assert fifth['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert fifth['chapter']==chapter and fifth['bank_file']==name
assert fifth['source_question_span']==[105,132] and fifth['source_pdf_pages']==[321,322,323,324]
assert fifth['source_page_render_sha256']=={'321':'c500f2aad7f958874df781b301c6e3606cbfd6d4c25f45fce9f96f4133332dbb','322':'cd3c576a3157c4b5880954f41b33060c9ca5fdaa3971db7631e5fc4591316504','323':'030a44a4fdec20756822c579eacfc6ffd641eebe8480b00a3ace3fde954cfd83','324':'a5ccec0adb5d1ec2661f01c3f940e808eaa4a322094396e1943b9faac8ed0db1'}
assert fifth['printed_key_pdf_page']==332 and fifth['printed_key_render_sha256']==a['printed_key_render_sha256']
held5={109,116,124,125,126,127,128}
assert list(fifth['numbered_holds'])==[str(n) for n in sorted(held5)]
assert sha(canon(fifth['numbered_holds']))=='2ad66df9aea44559a9b2f6d1cb4bd3b4d8da2b6ae46789ad3d94109445f44cd0'
def pages5(n):return [321,322] if n==105 else [322,323] if n==117 else [323,324] if n==132 else [322] if n<=116 else [323]
for n in held5:
    h=fifth['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages5(n) and h['printed_key']==keys5[n] and h['reason']
ref='pdf-figures/biology-mineral-dr-ali-v1-q117-nitrogen-assimilation.png'
assert fifth['figures']=={ref:'36ff445d9f0197548def8692c789f2dca5db3f19c7611c16b01ee9b89b90762a'}
assert sha((R/'images'/ref).read_bytes())==fifth['figures'][ref]
cards5=[q for q in bank['questions'] if 105<=q['no']<=132]
assert len(cards5)==21 and [q['no'] for q in cards5]==[n for n in range(105,133) if n not in held5]
assert fifth['batch_questions_sha256']==sha(canon(cards5))=='e54d91b682c1998e21820306b8bc1205330546e1aff44a1677173995fcc55d89'
assert [row['printed_question'] for row in fifth['published']]==[q['no'] for q in cards5]
for q,row in zip(cards5,fifth['published']):
    n=q['no'];pg=pages5(n)[0];imgs=[ref] if n==117 else []
    assert q['id']==q['qKey']==row['id']==f'mineral-nutrition-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys5[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages5(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in fifth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-314-329/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=132} | held | held2 | held3 | held4 | held5)==list(range(1,133))
assert len([q for q in bank['questions'] if q['no']<=132])==109


sixth=json.loads((R/'review-data/biology-mineral-nutrition-dr-ali-v1-q133-148.json').read_text())
keys6={133:'b',134:'d',135:'d',136:'d',137:'a',138:'d',139:'b',140:'a',141:'a',142:'c',143:'a',144:'d',145:'a',146:'d',147:'d',148:'a'}
assert sixth['verified_printed_keys']=={str(n):keys6[n] for n in range(133,149)}
assert sixth['status']==a['status'] and sixth['source_pdf']==source and sixth['source_sha256']==a['source_sha256']
assert sixth['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert sixth['chapter']==chapter and sixth['bank_file']==name
assert sixth['source_question_span']==[133,148] and sixth['source_pdf_pages']==[324,325]
assert sixth['source_page_render_sha256']=={'324':'a5ccec0adb5d1ec2661f01c3f940e808eaa4a322094396e1943b9faac8ed0db1','325':'3c581847d7968d8787df04f7dd115d843c2c39873187a841e2f94fd1037c2872'}
assert sixth['printed_key_pdf_page']==332 and sixth['printed_key_render_sha256']==a['printed_key_render_sha256']
held6={135,144,147,148}
assert list(sixth['numbered_holds'])==[str(n) for n in sorted(held6)]
assert sha(canon(sixth['numbered_holds']))=='ae205ef2faf4325dc49d8edb491007460a650722f06989e691cb57ca4beb39ef'
def pages6(n):return [324] if n<=138 else [325]
for n in held6:
    h=sixth['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages6(n) and h['printed_key']==keys6[n] and h['reason']
refs6={133:'pdf-figures/biology-mineral-dr-ali-v1-q133-nitrogen-cycle.png',137:'pdf-figures/biology-mineral-dr-ali-v1-q137-hydroponics.png',138:'pdf-figures/biology-mineral-dr-ali-v1-q138-pump.png',145:'pdf-figures/biology-mineral-dr-ali-v1-q145-match.png'}
assert set(sixth['figures'])==set(refs6.values())
for ref,digest in sixth['figures'].items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards6=[q for q in bank['questions'] if 133<=q['no']<=148]
assert len(cards6)==12 and [q['no'] for q in cards6]==[n for n in range(133,149) if n not in held6]
assert sixth['batch_questions_sha256']==sha(canon(cards6))=='a07c41e2ffc2b44504a13ed34c0de2c7a09524b30773c2fdf8d7e7554ebd6482'
assert [row['printed_question'] for row in sixth['published']]==[q['no'] for q in cards6]
for q,row in zip(cards6,sixth['published']):
    n=q['no'];pg=pages6(n)[0];imgs=[refs6[n]] if n in refs6 else []
    assert q['id']==q['qKey']==row['id']==f'mineral-nutrition-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys6[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages6(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in sixth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-314-329/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=148} | held | held2 | held3 | held4 | held5 | held6)==list(range(1,149))
assert len([q for q in bank['questions'] if q['no']<=148])==121


seventh=json.loads((R/'review-data/biology-mineral-nutrition-dr-ali-v1-q149-166.json').read_text())
keys7={149:'b',150:'d',151:'c',152:'c',153:'d',154:'c',155:'c',156:'d',157:'d',158:'c',159:'c',160:'b',161:'a',162:'b',163:'c',164:'c',165:'c',166:'c'}
assert seventh['verified_printed_keys']=={str(n):keys7[n] for n in range(149,167)}
assert seventh['status']==a['status'] and seventh['source_pdf']==source and seventh['source_sha256']==a['source_sha256']
assert seventh['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert seventh['chapter']==chapter and seventh['bank_file']==name
assert seventh['source_question_span']==[149,166] and seventh['source_pdf_pages']==[326,327]
assert seventh['source_page_render_sha256']=={'326':'c4833197f29bc800cf23560693db8089f5785296196dca9f312ea2f3a5d7ecb3','327':'01153ecaeda3d25e4c10b217298fc5897f5e3c6cefb1e8ba6797616fa3d43d13'}
assert seventh['printed_key_pdf_page']==332 and seventh['printed_key_render_sha256']==a['printed_key_render_sha256']
held7={149,151,155,156}
assert list(seventh['numbered_holds'])==[str(n) for n in sorted(held7)]
assert sha(canon(seventh['numbered_holds']))=='6cc269ca4fb05345edb2294d3026f048e1917dc873446088c199941371a82207'
def pages7(n):return [326] if n<=159 else [326,327] if n==160 else [327]
for n in held7:
    h=seventh['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages7(n) and h['printed_key']==keys7[n] and h['reason']
refs7={160:'pdf-figures/biology-mineral-dr-ali-v1-q160-nodule.png',161:'pdf-figures/biology-mineral-dr-ali-v1-q161-nitrogenase.png'}
assert set(seventh['figures'])==set(refs7.values())
for ref,digest in seventh['figures'].items():
    raw=(R/'images'/ref).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
cards7=[q for q in bank['questions'] if 149<=q['no']<=166]
assert len(cards7)==14 and [q['no'] for q in cards7]==[n for n in range(149,167) if n not in held7]
assert seventh['batch_questions_sha256']==sha(canon(cards7))=='cba6130a46c92fe792fe8c802dbabdda5e0d7b758374754b171d279b41792aa0'
assert [row['printed_question'] for row in seventh['published']]==[q['no'] for q in cards7]
for q,row in zip(cards7,seventh['published']):
    n=q['no'];pg=pages7(n)[0];imgs=[refs7[n]] if n in refs7 else []
    assert q['id']==q['qKey']==row['id']==f'mineral-nutrition-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys7[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages7(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in seventh['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-314-329/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=166} | held | held2 | held3 | held4 | held5 | held6 | held7)==list(range(1,167))
assert len([q for q in bank['questions'] if q['no']<=166])==135


eighth=json.loads((R/'review-data/biology-mineral-nutrition-dr-ali-v1-q167-184.json').read_text())
keys8={167:'a',168:'b',169:'a',170:'a',171:'c',172:'d',173:'d',174:'b',175:'a',176:'a',177:'c',178:'c',179:'a',180:'a',181:'b',182:'c',183:'c',184:'a'}
assert eighth['verified_printed_keys']=={str(n):keys8[n] for n in range(167,185)}
assert eighth['status']==a['status'] and eighth['source_pdf']==source and eighth['source_sha256']==a['source_sha256']
assert eighth['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert eighth['chapter']==chapter and eighth['bank_file']==name
assert eighth['source_question_span']==[167,184] and eighth['source_pdf_pages']==[328,329]
assert eighth['source_page_render_sha256']=={'328':'e0349d4e71e9c1647eebfaf18ebf95d30776aa11f5e6e5252b1a2d96c931ae55','329':'4efc0832be788e73aea59b8c4b74e518b1eb534036bebc30baa856272d643ee8'}
assert eighth['printed_key_pdf_page']==332 and eighth['printed_key_render_sha256']==a['printed_key_render_sha256']
held8={167,168,171}
assert list(eighth['numbered_holds'])==[str(n) for n in sorted(held8)]
assert sha(canon(eighth['numbered_holds']))=='56a0e5918262acf5b1cb94d82513c090cdc1ffb451bd281a6be988f121c10b0d'
def pages8(n):return [328] if n<=171 else [328,329] if n==172 else [329]
for n in held8:
    h=eighth['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages8(n) and h['printed_key']==keys8[n] and h['reason']
ref8='pdf-figures/biology-mineral-dr-ali-v1-q178-nitrification.png'
assert eighth['figures']=={ref8:'89ff4a933064b02e8b86e871218f4fe138b0f5c992b08b93a65be3524881c51c'}
assert sha((R/'images'/ref8).read_bytes())==eighth['figures'][ref8]
cards8=[q for q in bank['questions'] if 167<=q['no']<=184]
assert len(cards8)==15 and [q['no'] for q in cards8]==[n for n in range(167,185) if n not in held8]
assert eighth['batch_questions_sha256']==sha(canon(cards8))=='75de813486468aa7fc618a70120de1be528c038525babfff04bacb1455442024'
assert [row['printed_question'] for row in eighth['published']]==[q['no'] for q in cards8]
for q,row in zip(cards8,eighth['published']):
    n=q['no'];pg=pages8(n)[0];imgs=[ref8] if n==178 else []
    assert q['id']==q['qKey']==row['id']==f'mineral-nutrition-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys8[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages8(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==imgs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in eighth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-314-329/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions'] if q['no']<=184} | held | held2 | held3 | held4 | held5 | held6 | held7 | held8)==list(range(1,185))
assert len([q for q in bank['questions'] if q['no']<=184])==150


ninth=json.loads((R/'review-data/biology-mineral-nutrition-dr-ali-v1-q185-202.json').read_text())
keys9={185:'d',186:'a',187:'c',188:'c',189:'d',190:'b',191:'b',192:'c',193:'a',194:'a',195:'a',196:'a',197:'d',198:'d',199:'d',200:'d',201:'c',202:'d'}
assert ninth['verified_printed_keys']=={str(n):keys9[n] for n in range(185,203)}
assert ninth['status']=='CHAPTER-NUMBERING REVIEW COMPLETE / PRODUCTION UNVERIFIED'
assert ninth['source_pdf']==source and ninth['source_sha256']==a['source_sha256']
assert ninth['source_render_manifest_git_blob_shas']==a['source_render_manifest_git_blob_shas']
assert ninth['chapter']==chapter and ninth['bank_file']==name
assert ninth['source_question_span']==[185,202] and ninth['source_pdf_pages']==[330,331]
assert ninth['source_page_render_sha256']=={'330':'1d892dd3d856bbb8191f55b408796fc831c77612c98686fb2660250add9331e3','331':'35689975213aafeefc6e852ad8334142349f28d8882e7f59d7ef717308c21201'}
assert ninth['printed_key_pdf_page']==332 and ninth['printed_key_render_sha256']==a['printed_key_render_sha256']
held9={188,189,193,195,197,198,201}
assert list(ninth['numbered_holds'])==[str(n) for n in sorted(held9)]
assert sha(canon(ninth['numbered_holds']))=='88eba684cc97cc636c46bd00cdefb8ec9a515e8425b712b797e3404ea7125b22'
def pages9(n):return [330] if n<=199 else [331]
for n in held9:
    h=ninth['numbered_holds'][str(n)]
    assert h['source_pdf_pages']==pages9(n) and h['printed_key']==keys9[n] and h['reason']
assert ninth['figures']=={}
cards9=[q for q in bank['questions'] if 185<=q['no']<=202]
assert len(cards9)==11 and [q['no'] for q in cards9]==[n for n in range(185,203) if n not in held9]
assert ninth['batch_questions_sha256']==sha(canon(cards9))=='5abdd9ef48463f0ff116f87c6df07bdaee46eb8435e958e02eff97c221bd7233'
assert [row['printed_question'] for row in ninth['published']]==[q['no'] for q in cards9]
for q,row in zip(cards9,ninth['published']):
    n=q['no'];pg=pages9(n)[0]
    assert q['id']==q['qKey']==row['id']==f'mineral-nutrition-dr-ali-v1-q{n:03}'
    assert q['a']==row['printed_key']==ord(keys9[n])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==row['pdf_page']==pg and q['sourcePages']==row['pdf_pages']==pages9(n)
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']==chapter and q['lockOrder'] is True
    assert q['img']==row['figure_refs']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in ninth['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-330-332/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
assert sorted({q['no'] for q in bank['questions']} | held | held2 | held3 | held4 | held5 | held6 | held7 | held8 | held9)==list(range(1,203))
assert len(bank['questions'])==161 and sum(map(len,(held,held2,held3,held4,held5,held6,held7,held8,held9)))==41
print('PASS Volume 1 Mineral Nutrition Q1–Q202: 161 scored, forty-one individually numbered holds; chapter complete, public production unverified')
