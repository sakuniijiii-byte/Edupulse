#!/usr/bin/env python3
"""Guard reviewed Dr. Ali Plant Growth Q1–Q168 with individual holds."""
import hashlib
import json
from pathlib import Path

R=Path(__file__).resolve().parents[1]
sha=lambda x:hashlib.sha256(x).hexdigest()
canon=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
name='biology-plant-growth-and-development-dr-ali-ex1b.json'
source='DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
chapter='Plant Growth and Development'
bank=json.loads((R/'data'/name).read_text())
assert (bank['sourceId'],bank['sourcePdf'],bank['chapter'],bank['subject'])==('dr-ali',source,chapter,'Biology')
assert bank['exerciseLabel']=='Volume 1 · Chapter 15 · source-reviewed (Q1–Q168; eleven holds excluded)'
refs={'386-401':'e802c1eda30030369d2b78710befb40404d5507a','402-417':'0b66acd93ba42c371b2af69fcca1f7a3838486e5'}
batches=[
 ('q1-23',1,23,{1:'d',2:'b',3:'a',4:'a',5:'a',6:'d',7:'d',8:'a',9:'a',10:'d',11:'b',12:'b',13:'d',14:'c',15:'d',16:'d',17:'a',18:'b',19:'b',20:'d',21:'b',22:'c',23:'d'},
  {15,19,23},'1e4d3192d79944e21843508e5997280499af47105a1e16d7d44da1bb45c57b0e','8aa578c1920c959091ab540b117f6c3b15cec6bc8747ed7bc7b9323285e5e8f0',
  {386:'d1c770d1f2b4ba2de9de5c33209084ba59d536f539e9dcfcac9ad37b46a72730',387:'7292d510406f1b449abe92dafb9de9822290825532dcd2070d6b32b79654dd28'},
  {'pdf-figures/biology-plant-growth-dr-ali-v1-q17-arithmetic-graphs.png':'17a278b1e74d57854517f629f9833e24d458c134fbb1bf4a7db68d8c52ebe49b'}),
 ('q24-54',24,54,{24:'c',25:'d',26:'c',27:'d',28:'c',29:'a',30:'d',31:'a',32:'d',33:'c',34:'d',35:'b',36:'d',37:'c',38:'d',39:'a',40:'c',41:'d',42:'d',43:'a',44:'d',45:'c',46:'c',47:'a',48:'c',49:'a',50:'d',51:'a',52:'a',53:'d',54:'b'},
  {27,29,45,48},'81ca32d92fba82f45d31d444895c6488e2bfac099eea49d8afba3d7d8ca34bb1','503334e38c6a0a1ce201596bff884bd49f5707afb36ff2a44d0b4bc0dc67f99d',
  {387:'7292d510406f1b449abe92dafb9de9822290825532dcd2070d6b32b79654dd28',388:'4219fa11fb824484d9fed1760cbed85256c8d6341f778491fb916c60f59798cf',389:'0d25e8fa375c0290e3e87b230aa35818bee13130795143a4195ffc5bd43783bf',390:'3db37eebed5edd5117e2cf9fbd2d221b13bbe231b28b7039b2907a6e1ef69113'},
  {'pdf-figures/biology-plant-growth-dr-ali-v1-q26-leaf-rates.png':'f63abd93ed1d79fe0430255b5a429b7eadc089aa14fefb42b159a734cc5a3c9c'}),
 ('q55-84',55,84,{55:'b',56:'d',57:'a',58:'c',59:'a',60:'c',61:'a',62:'c',63:'d',64:'c',65:'b',66:'a',67:'c',68:'d',69:'c',70:'c',71:'d',72:'d',73:'c',74:'d',75:'b',76:'a',77:'c',78:'a',79:'d',80:'a',81:'d',82:'b',83:'c',84:'d'},
  {55},'2cdc26962faeef6e0555352fbdd18f372080f4668b2bdba73c4db53adf63947e','1a776b1f2c4376796ce2ada1636f44fa00acaa1ad146bd58cb0f1bbad0c33380',
  {391:'a72d89f97c6e4ac21ed2d3aa4fa6f2f48aa8f5787330d8b1bfc4cf8c53473e52',392:'e2aabf48908942f513eda6e971ac04d2764eac87e70958bf8476e15394ad614c'},{}),
 ('q85-102',85,102,{85:'a',86:'c',87:'a',88:'d',89:'c',90:'d',91:'d',92:'c',93:'b',94:'b',95:'b',96:'a',97:'d',98:'d',99:'b',100:'b',101:'d',102:'b'},
  {102},'02fbcd560fd38a427fa4d25080bc07720cf79392637e69512a623ccf2f374663','a68a3d801d6b060a9fb6473a925ee4b5458c4c37cb08a2d481ba73eba3327953',
  {393:'806663c097eac74b52fcf1e82ac1190f6ea04e962dc4178a67fc06a5a19d7f68',394:'3783fc1498d609e9f9249b2ec202b530b430f7bb2b6ccaf698fc161f6bf032e3'},{}),
 ('q103-110',103,110,{103:'a',104:'d',105:'a',106:'a',107:'b',108:'b',109:'a',110:'a'},
  {105},'f03112cbeaca57af1c7841807d8ff6c215c997be1d8418c2a17d23ba385e93e0','d2d89babd2b64d6a5fa33edaf6424149386d25790bb5dfaa9dd3f34e7fac3d92',
  {394:'3783fc1498d609e9f9249b2ec202b530b430f7bb2b6ccaf698fc161f6bf032e3',395:'1a22778ef5465f471fe4c284d70fc1b2b5fe1eeb2045666546b318bda30db9d1',396:'4157e4254edb766715b2b32afe6f4cd2a1deafa877918a2673128d1fb2c44808'},
  {'pdf-figures/biology-plant-growth-dr-ali-v1-q103-photoperiod.png':'71533d12f0dad3701fc56c9e0e2215b7e56c4f8c088814a3d1f703a429bfbc36',
   'pdf-figures/biology-plant-growth-dr-ali-v1-q104-coleoptiles.png':'3bf2551aeadf639726999a3e0573e235ab0ac76271be5d9b622ddd12f19901fe',
   'pdf-figures/biology-plant-growth-dr-ali-v1-q106-apical.png':'e7187444642d5ed0d0a8466e0779f3ea68d894d01495dbd0890c14b05295058f',
   'pdf-figures/biology-plant-growth-dr-ali-v1-q107-sigmoid.png':'d6cee4ed3f050ec76d1493b2a19a67a209ca9cb47d9b8fa4624bedda14890378',
   'pdf-figures/biology-plant-growth-dr-ali-v1-q108-germination.png':'3c25bde255474e5715ab32a5eb1bd4972d59169b78c8aa41b22147acbd049d07',
   'pdf-figures/biology-plant-growth-dr-ali-v1-q109-growth-types.png':'0c64e86299d7f224be469b8a0656be62ed79ba236e120725018b88a3d0a0458a',
   'pdf-figures/biology-plant-growth-dr-ali-v1-q110-linear.png':'05e8a5307f112e33476b9d7124a374d7eb93ce95fc77d3be85e666707a0500ee'}),
 ('q111-130',111,130,{111: 'b', 112: 'c', 113: 'a', 114: 'c', 115: 'd', 116: 'a', 117: 'd', 118: 'a', 119: 'c', 120: 'a', 121: 'a', 122: 'a', 123: 'b', 124: 'c', 125: 'c', 126: 'b', 127: 'd', 128: 'd', 129: 'a', 130: 'c'},set(),'6f11adb8de4ac588c2382039a3907196aab8ca158a0bfa8761e27fa1a98db2d0','44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a',{397: 'ca9800b0abadcefa5d8656726e0c2ea34f09f21afd61e1a52076d3f3daf3513a', 398: '602582dac754130e3ca2f5ed9608629d9e7f36b8bb6fb1c2b57617fe7f499f6f', 399: 'b04cba37cf773fc5608a7b312bf1298bc00c8a5720a553c65de0a74a44614a67'},{'pdf-figures/biology-plant-growth-dr-ali-v1-q112-light-bars.png': '044abe43755932b0eb34115a63d475787ee3eab0a46a8763e4cae5b7e138d663', 'pdf-figures/biology-plant-growth-dr-ali-v1-q113-night-clocks.png': '312a3ea658f4066c41eb5f1b7ba22dc1fb747951889712bd7863a890992b2d89', 'pdf-figures/biology-plant-growth-dr-ali-v1-q121-phototropism.png': '4ca0d9d7632af8b420c36d63df736ac6cc3b804c39b1f646616866193c15e55e'}),
 ('q131-149',131,149,{131: 'b', 132: 'a', 133: 'd', 134: 'b', 135: 'b', 136: 'b', 137: 'd', 138: 'b', 139: 'd', 140: 'd', 141: 'c', 142: 'b', 143: 'a', 144: 'c', 145: 'b', 146: 'c', 147: 'd', 148: 'c', 149: 'd'},set(),'39fa459c17c650e53254967832a57575e89d3509db37e53c5b738477c4006413','44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a',{399: 'b04cba37cf773fc5608a7b312bf1298bc00c8a5720a553c65de0a74a44614a67', 400: '20c697558b05e79cb875f32c91d83f37816e5d73a2611a2e81bbf7004b757fe5'},{}),
 ('q150-168',150,168,{150: 'b', 151: 'c', 152: 'd', 153: 'd', 154: 'b', 155: 'c', 156: 'b', 157: 'a', 158: 'b', 159: 'd', 160: 'd', 161: 'a', 162: 'a', 163: 'a', 164: 'a', 165: 'b', 166: 'd', 167: 'd', 168: 'a'},{161},'82d11c41ca418829d3938a371827978c734ea921ca3f02f04fac80096d5e7841','4a667d28eee9e17192f4cae54acc20c1f5141ad7bddd457796ceed400b1562ea',{400: '20c697558b05e79cb875f32c91d83f37816e5d73a2611a2e81bbf7004b757fe5', 401: '8097089017bee05de5dfdc1f8d3f9c7d50c588dac23482f23cf2266a0c382a91'},{}),
]
all_held=set()
for label,first,last,keymap,held,card_digest,hold_digest,pages,figures in batches:
    a=json.loads((R/f'review-data/biology-plant-growth-dr-ali-v1-{label}.json').read_text())
    assert a['status']=='PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
    assert a['source_pdf']==source and a['source_sha256']=='f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
    assert a['source_render_manifest_git_blob_shas']==refs and a['chapter']==chapter and a['bank_file']==name
    assert a['source_question_span']==[first,last] and a['source_pdf_pages']==list(pages)
    assert a['source_page_render_sha256']=={str(n):digest for n,digest in pages.items()}
    assert a['printed_key_pdf_page']==403 and a['printed_key_render_sha256']=='dea83d80d79afd74944bda1dc33a89923556d248f46a1442a2b0891d400f4737'
    assert a['verified_printed_keys']=={str(n):keymap[n] for n in range(first,last+1)}
    assert set(map(int,a['numbered_holds']))==held and sha(canon(a['numbered_holds']))==hold_digest
    for n,h in a['numbered_holds'].items():
        assert h['printed_key']==keymap[int(n)] and h['reason'] and set(h['source_pdf_pages']).issubset(pages)
    assert a['figures']==figures
    for ref,digest in figures.items():
        raw=(R/'images'/ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
    cards=[q for q in bank['questions'] if first<=q['no']<=last]
    assert [q['no'] for q in cards]==[n for n in range(first,last+1) if n not in held]
    assert a['batch_questions_sha256']==sha(canon(cards))==card_digest
    assert [row['printed_question'] for row in a['published']]==[q['no'] for q in cards]
    for q,row in zip(cards,a['published']):
        n=q['no'];pp=q['sourcePages']
        assert q['id']==q['qKey']==row['id']==f'plant-growth-dr-ali-v1-q{n:03}'
        assert q['a']==row['printed_key']==ord(keymap[n])-96 and q['acceptedCorrect']==[q['a']-1]
        assert q['sourcePage']==row['pdf_page']==pp[0] and pp==row['pdf_pages'] and set(pp).issubset(pages)
        assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
        assert q['c']==q['topic']==chapter and q['lockOrder'] is True
        assert q['img']==row['figure_refs'] and set(q['img']).issubset(figures)
        assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    for pg,digest in pages.items():
        image=R/f'source-pdfs/dr-ali-review/volume-1-review-386-401/pdf-page-{pg:04}.jpg'
        if image.exists():assert sha(image.read_bytes())==digest
    all_held|=held
image=R/'source-pdfs/dr-ali-review/volume-1-review-402-417/pdf-page-0403.jpg'
if image.exists():assert sha(image.read_bytes())=='dea83d80d79afd74944bda1dc33a89923556d248f46a1442a2b0891d400f4737'
assert len(bank['questions'])==157 and len(all_held)==11
assert sorted({q['no'] for q in bank['questions']}|all_held)==list(range(1,169))
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert name in index['files'] and index['chapterCounts']['Biology|Plant Growth and Development']==285
print('PASS Volume 1 Plant Growth Q1–Q168: 157 scored, eleven numbered holds; complete chapter numbering, production unverified')
