#!/usr/bin/env python3
"""Guard source-checked Dr. Ali Breathing Q1–Q195 with numbered unscored holds."""
import hashlib
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
sha=lambda v:hashlib.sha256(v).hexdigest()
canon=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
name='biology-breathing-and-exchange-of-gases-dr-ali-ex1b.json'
chapter='Breathing and Exchange of Gases'
source='DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
bank=json.loads((R/'data'/name).read_text())
assert (bank['sourceId'],bank['sourcePdf'],bank['chapter'],bank['subject'])==('dr-ali',source,chapter,'Biology')
assert bank['exerciseLabel']=='Volume 1 · Chapter 17 · source-reviewed Q1–Q195; 35 holds excluded'
refs={'426-441':'38800d6cc2c4d059b483c3cb298ec08989d58311','442-446':'856cedff5977561cea0d3bda54e4eff31c442c83'}
batches=[
 ('q1-31',1,31,{1:'d',2:'a',3:'c',4:'a',5:'a',6:'a',7:'b',8:'c',9:'b',10:'d',11:'a',12:'c',13:'c',14:'b',15:'a',16:'b',17:'b',18:'c',19:'c',20:'a',21:'a',22:'c',23:'a',24:'c',25:'b',26:'c',27:'b',28:'c',29:'b',30:'b',31:'a'},
  {8,22,26},'fbb500609a82ee4a96dc0bd2f25a4593956c4b875d362351341e5cd8f5b5302c','8ed9aae076f6c139edb960cd7c8e61df5dd09584da83816edc6f2c59792d62c0',
  {426:'126a671aa8d60c67bee0b2a02242f27bd13738a26a03cb022ad12a23439b465e',427:'85126e9d2b6febb271a6fa2f3b8dbfcf4339e2b6474aaac662a331c6b1612aba',428:'7ba470b03db124671cb1715a966f6837f4fa4a47da7b70b73c1d7e50cf24aada'},{}),
 ('q32-49',32,49,{32:'b',33:'d',34:'d',35:'c',36:'b',37:'a',38:'c',39:'a',40:'a',41:'d',42:'a',43:'c',44:'c',45:'b',46:'a',47:'d',48:'b',49:'a'},
  {36,38,42,44},'4c380105f1b348dd55168ebc851314339c5b767e9efaf036bc187b56da43d83c','fe04e6fa50c8367ad690fb873bf494d75a52d8b2e623f6854fe60d6ff76a8bc4',
  {428:'7ba470b03db124671cb1715a966f6837f4fa4a47da7b70b73c1d7e50cf24aada',429:'3740659cbf80724d68c93db4afb525b041dd0277b299ed0b9da1b92f57f1c2f6',430:'612581aa30a5cd332e9db25083e6951fedbf31f5da217160640af77f58fc91d1'},{'pdf-figures/biology-breathing-dr-ali-v1-q40-circulation.png': '1b1591a4d408a5846fc9e05b37e451fc784ed229ae69eb3167ef239135826802'}),
 ('q50-64',50,64,{50:'b',51:'c',52:'d',53:'a',54:'d',55:'b',56:'d',57:'b',58:'b',59:'c',60:'d',61:'c',62:'c',63:'a',64:'b'},
  set(),'fa6b13cff078a8ec4a777844f7a0c89bbcbbdc6b2297103c514f2c8c1dcc9ceb','44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a',
  {431:'6b12dddfdbf9a7bb2cbf38b4ce6b0c55d5bf1e174b581bb90ae7bd89abe7c723',432:'274fbfb63b8e8588e259aa592c232f087311708b8d9f2c992954ea1832c64f7a'},{}),
 ('q65-84',65,84,{65:'b',66:'b',67:'b',68:'a',69:'c',70:'d',71:'c',72:'c',73:'b',74:'b',75:'c',76:'b',77:'c',78:'d',79:'a',80:'a',81:'d',82:'a',83:'c',84:'c'},
  {66,70,72,84},'de06add283b06c979c5538f643bcb81b4a12809df68432af64af8d03d7bed94a','9c8a14517b099a3980650c6709707a74b50e989234d09cbb161ff4606854ba8c',
  {432:'274fbfb63b8e8588e259aa592c232f087311708b8d9f2c992954ea1832c64f7a',433:'2d3834ff7b9648d7d4ebe8ec9db9359ff9c6a06743aa3a7b7a6bd85ab994bf28'},{}),
 ('q85-104',85,104,{85:'a',86:'d',87:'a',88:'d',89:'d',90:'c',91:'b',92:'b',93:'c',94:'c',95:'a',96:'b',97:'b',98:'d',99:'d',100:'a',101:'d',102:'b',103:'a',104:'c'},
  {85,88,94},'f1545b9b002e3120b893f1672a0dad4f1d1997692984f6b83a237d08067758a6','c1567ed8da8e0941cdc5a494b403ee9fa4a05bd71ad8b50cef3194cdef1388d8',
  {434:'fdb720e74f8c5564c3b56a286aac736f61efb624f44f2318c805624b19328bb2',435:'8659046a85e533ffe8efe33366606c7f5e2bb25fc37a8be0a3e9d5eee3da852c'},{'pdf-figures/biology-breathing-dr-ali-v1-q104-lung-volume.png': '7babb2cd41fdd0390496c17df5fec8a3658ad36b8da6487cab21b82ebc9160b0'}),
 ('q105-124',105,124,{105:'d',106:'b',107:'d',108:'d',109:'b',110:'b',111:'b',112:'d',113:'b',114:'b',115:'d',116:'a',117:'c',118:'a',119:'a',120:'a',121:'b',122:'d',123:'b',124:'d'},
  {105,112,117,121,122,124},'2d96e456c2d587c91bf1e471f0dbb1db50ba58d34d82480d0a7dc74c81639a5f','bb5f55d82072a2ba179c53bbd539e3a5a0e7f4e632b3885093f8efe6c1e0bda2',
  {435:'8659046a85e533ffe8efe33366606c7f5e2bb25fc37a8be0a3e9d5eee3da852c',436:'f8a4cca287a09e87bbbb690cc0baa509efc12160b49f78f047fb39d0984ccc7f',437:'054fcfb2d04ca14644258d7fe65709e97b2ece592d83140b232a2ab9c0d025df',438:'87102cb2eb4fd005db03623cc4fd4d5762615954fb85091fe4e58f0d060179a9'},{'pdf-figures/biology-breathing-dr-ali-v1-q107-source.png': 'dbc8db28224803aafc5eb0c0a670c049f5a99e06db7c306833e19f47eca281ff', 'pdf-figures/biology-breathing-dr-ali-v1-q116-source.png': '50c16bd32cb93c1b351cf35b3b36461e7cf89cf02e75aa49b747b6713d210fdf'}),
 ('q125-145',125,145,{125:'b',126:'a',127:'d',128:'a',129:'b',130:'d',131:'b',132:'c',133:'b',134:'d',135:'b',136:'b',137:'a',138:'b',139:'d',140:'a',141:'c',142:'b',143:'b',144:'d',145:'d'},
  {126,138,139,140},'a474e32e1c0d81eaeb82dd31da788829ecc15fce8d18aea00f66b431a565852a','a65990e035197aa4acfc9610e29b38539f6899229d4348f6ad5149977b313ad8',
  {438:'87102cb2eb4fd005db03623cc4fd4d5762615954fb85091fe4e58f0d060179a9',439:'4ef1b25ddc3ce805a41af9a9d68edde67e929643384639e417ff6be60b63e6ec',440:'5e056394a1ca3c4c1855433f0df4c3fbb0c0ca9453c8a76dfe68170ed0258443'},{'pdf-figures/biology-breathing-dr-ali-v1-q142-source.png': '315b7853e7961829b789ab24180b82ae5143ec58f4b8676e3a7bc7514fbfe87b', 'pdf-figures/biology-breathing-dr-ali-v1-q143-source.png': '8ea5f7486a2c65effcd4e22392bbbc062dbc2286c49e2a316fc38c41e47fea0b'}),
 ('q146-165',146,165,{146:'d',147:'a',148:'b',149:'d',150:'d',151:'c',152:'c',153:'d',154:'c',155:'c',156:'c',157:'b',158:'a',159:'b',160:'c',161:'d',162:'d',163:'d',164:'c',165:'c'},
  {146,152,153,154,155,162,163},'1f0ff29ef0a10389d1ae1beeb38365b9d1e581df0faa421c7c53e54ed40ec1a0','36184ac8ebb58e3fc9a9b450fe491ad2e286d305121be9f7e7a2ca3c902c95b6',
  {440:'5e056394a1ca3c4c1855433f0df4c3fbb0c0ca9453c8a76dfe68170ed0258443',441:'749e2a4d81a3946e34de846e7ff81d5fe51de5bd88e8f94d43c8f16235e4e230',442:'28d97ebc5f968adefa15fe404ca09428978c10dad3091c60d3feac0f94150a18'},{'pdf-figures/biology-breathing-dr-ali-v1-q165-source.png': '1d5f5b9fbd5937154882d4e1735e56fdebb24918697eb1dae83beca8666fdb17'}),
 ('q166-195',166,195,{166:'a',167:'c',168:'d',169:'b',170:'b',171:'c',172:'b',173:'b',174:'a',175:'c',176:'d',177:'c',178:'a',179:'a',180:'c',181:'d',182:'b',183:'b',184:'b',185:'a',186:'a',187:'c',188:'b',189:'c',190:'a',191:'a',192:'d',193:'a',194:'c',195:'c'},
  {167,170,188,189},'21c66ce94f94f68bc0396cb49735b030bae64b1d2ce7a797086716e07d2c9dbc','3174353eb8715b4cb55767f3ca21fe1bc2301bb9ed333f3bae279ab2eeb5f3cf',
  {443:'8ae03c8cf02078e4461050a907a981b141e03cd24bd40ef8ea7b442797f88a49',444:'5c1abeed75877456f2d5e8b8f8fdf19cb92c319e35cee39d598c2b3a6af5e18e',445:'a0c49b80a3486022d69892ec22d2e968c149ac70fb563e0e6c6e0189c3463c4a'},{}),
]
# Q29's original ledger is immutable. A supplemental source recheck corrects only
# its explanation, with both the original and corrected batch hashes pinned.
recheck=json.loads((R/'review-data/biology-breathing-dr-ali-v1-q29-45-48-recheck.json').read_text())
assert recheck['status']=='SUPPLEMENTAL SEMANTIC RECHECK / PRODUCTION UNVERIFIED'
assert recheck['source_pdf']==source and recheck['source_sha256']=='f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert recheck['source_pages_sha256']=={
    '428':'7ba470b03db124671cb1715a966f6837f4fa4a47da7b70b73c1d7e50cf24aada',
    '430':'612581aa30a5cd332e9db25083e6951fedbf31f5da217160640af77f58fc91d1',
    '446':'6134e5fc1e9c0e1ed483500724436141806d8dd20ce50239a3cc7f8dfa264ed3'}
assert recheck['original_ledger_files']==['biology-breathing-dr-ali-v1-q1-31.json','biology-breathing-dr-ali-v1-q32-49.json']
assert recheck['original_q1_31_batch_sha256']=='fbb500609a82ee4a96dc0bd2f25a4593956c4b875d362351341e5cd8f5b5302c'
assert recheck['corrected_q1_31_batch_sha256']=='053231672768691694d964f705317a91c1f53cc1a3b5e892ef07a30f3987489a'
assert set(map(int,recheck['decisions']))=={29,45,46,47,48} and all(recheck['decisions'].values())
assert recheck['q29_original_explanation']=='Conducting passages filter and warm inspired air; systemic exchange of O₂ and CO₂ occurs across alveoli.'
assert recheck['q29_corrected_explanation']=='Inspired air is warmed and filtered in the conducting passages. O₂ and CO₂ exchange with blood across the alveolar membrane after air reaches the alveoli.'
held_all=set()
for label,first,last,keys,held,batch_digest,hold_digest,pages,figures in batches:
    l=json.loads((R/f'review-data/biology-breathing-dr-ali-v1-{label}.json').read_text())
    assert l['status']=='PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
    assert (l['source_pdf'],l['source_sha256'],l['source_render_manifest_git_blob_shas'])==(source,'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd',refs)
    assert l['chapter']==chapter and l['bank_file']==name
    assert l['source_question_span']==[first,last] and l['source_pdf_pages']==list(pages)
    assert l['source_page_render_sha256']=={str(n):v for n,v in pages.items()}
    assert l['printed_key_pdf_page']==446 and l['printed_key_render_sha256']=='6134e5fc1e9c0e1ed483500724436141806d8dd20ce50239a3cc7f8dfa264ed3'
    assert l['verified_printed_keys']=={str(n):keys[n] for n in range(first,last+1)}
    assert set(map(int,l['numbered_holds']))==held and sha(canon(l['numbered_holds']))==hold_digest
    for n,h in l['numbered_holds'].items():
        assert h['printed_key']==keys[int(n)] and h['reason'] and set(h['source_pdf_pages']).issubset(pages)
    assert l['figures']==figures
    for ref,digest in figures.items():
        raw=(R/'images'/ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
    cards=[q for q in bank['questions'] if first<=q['no']<=last]
    assert [q['no'] for q in cards]==[n for n in range(first,last+1) if n not in held]
    if label=='q1-31':
        assert l['batch_questions_sha256']==batch_digest==recheck['original_q1_31_batch_sha256']
        assert sha(canon(cards))==recheck['corrected_q1_31_batch_sha256']
        original=[{**q,'s':recheck['q29_original_explanation']} if q['no']==29 else q for q in cards]
        assert sha(canon(original))==batch_digest
        assert next(q for q in cards if q['no']==29)['s']==recheck['q29_corrected_explanation']
    else:
        assert sha(canon(cards))==l['batch_questions_sha256']==batch_digest
    assert [r['printed_question'] for r in l['published']]==[q['no'] for q in cards]
    for q,row in zip(cards,l['published']):
        n=q['no'];pp=q['sourcePages']
        assert q['id']==q['qKey']==row['id']==f'breathing-dr-ali-v1-q{n:03}'
        assert q['a']==row['printed_key']==ord(keys[n])-96 and q['acceptedCorrect']==[q['a']-1]
        assert q['sourcePage']==row['pdf_page']==pp[0] and pp==row['pdf_pages'] and set(pp).issubset(pages)
        assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
        assert q['c']==q['topic']==chapter and q['lockOrder'] is True
        assert q['img']==row['figure_refs'] and set(q['img']).issubset(figures)
        assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    for pg,digest in pages.items():
        folder='426-441' if pg<=441 else '442-446'
        image=R/f'source-pdfs/dr-ali-review/volume-1-review-{folder}/pdf-page-{pg:04}.jpg'
        if image.exists():assert sha(image.read_bytes())==digest
    held_all|=held
image=R/'source-pdfs/dr-ali-review/volume-1-review-442-446/pdf-page-0446.jpg'
if image.exists():assert sha(image.read_bytes())=='6134e5fc1e9c0e1ed483500724436141806d8dd20ce50239a3cc7f8dfa264ed3'
# Separately checked against the visible p.430 choices and printed key p.446.
for n,choices,key in (
    (45,['3%','97%','49%','100%'],2),
    (46,['3%','97%','49%','25%'],1),
    (47,['Associated with red cells','As bicarbonate','Dissolved in plasma','All three routes'],4),
    (48,['Carbonate ions','Bicarbonate ions','Carbaminohaemoglobin','Dissolved CO₂'],2),
):
    card=next(q for q in bank['questions'] if q['no']==n)
    assert card['o']==choices and card['a']==key and card['sourcePages']==[430]
assert len(bank['questions'])==160 and len(held_all)==35
assert sorted({q['no'] for q in bank['questions']}|held_all)==list(range(1,196))
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert name in index['files'] and index['chapterCounts']['Biology|Breathing and Exchange of Gases']==1134
for app in ('index.html','Js/core.js'):
    assert "'Digestion and Absorption','Breathing and Exchange of Gases','Body Fluids and Circulation'" in (R/app).read_text()
print('PASS Volume 1 Breathing Q1–Q195: 160 scored, 35 numbered holds; chapter numbering complete')
