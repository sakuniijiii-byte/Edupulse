#!/usr/bin/env python3
"""Guard Dr. Ali Volume 2 applications source, conflicting heading, key, cards and holds."""
import hashlib
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
canon=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
name='biology-biotechnology-and-its-applications-dr-ali-ex1.json'
bank=json.loads((R/'data'/name).read_text())
a=json.loads((R/'review-data/biology-biotechnology-applications-dr-ali-v2-q1-12.json').read_text())
source='DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
assert bank['chapter']==a['chapter']=='Biotechnology and its Applications' and bank['subject']=='Biology'
assert bank['sourceId']=='dr-ali' and bank['sourcePdf']==a['source_pdf']==source
assert bank['exerciseLabel']=='Volume 2 · next biotechnology chapter · source-reviewed (Q1–Q194; 61 holds excluded)'
assert a['status']=='PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
assert a['source_sha256']=='2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
assert a['source_render_manifest_git_blob_shas']=={'247-253':'6e816eadeb0e5e36045ef7c9860c98e46b3266ea'}
assert a['key_render_manifest_git_blob_sha']=='49b98ba8879ccf7a79dd4bfa1cbfccf17f090d4a'
assert a['source_question_span']==[1,12] and a['source_pdf_pages']==[253]
assert a['source_page_render_sha256']=={'253':'e2a27c7b87062e30dc622d6ec55beb6650268086f329f3f2c46d08a117c96219'}
assert a['printed_key_pdf_page']==271 and a['printed_key_render_sha256']=='9847807b6ab8fdec20ee86924a686731e90cb7d762e2253da53d6c7dbf40bd67'
keys='bdddcbdadcda';assert a['verified_printed_keys']==dict(zip(map(str,range(1,13)),keys))
assert a['bank_file']==name and a['figures']=={}
assert list(a['numbered_holds'])==['5','8','11'] and all(a['numbered_holds'].values())
assert 'heading' in a['note'] and 'Chapter 13' in a['note']
qs=[q for q in bank['questions'] if q['no']<=12];assert [q['no'] for q in qs]==[1,2,3,4,6,7,9,10,12]
assert a['batch_questions_sha256']=='fbbdf3b2a63cdb534b2263c2e8d2db249c66ed4b10c09a81d4251d775b105a52'==sha(canon(qs))
assert [r['printed_question'] for r in a['published']]==[q['no'] for q in qs]
for q,row in zip(qs,a['published']):
 n=q['no'];assert q['id']==q['qKey']==row['id']==f'biotech-app-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys[n-1])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==253 and q['sourcePages']==row['pdf_pages']==[253]
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for path,digest in [(R/'source-pdfs/dr-ali-review/volume-2-review-247-253/pdf-page-0253.jpg',a['source_page_render_sha256']['253']),(R/'source-pdfs/dr-ali-review/volume-2-review-270-272/pdf-page-0271.jpg',a['printed_key_render_sha256'])]:
 if path.exists():assert sha(path.read_bytes())==digest
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert index['files'].count(name)==1 and index['chapterCounts']['Biology|Biotechnology and its Applications']==1057
a2=json.loads((R/'review-data/biology-biotechnology-applications-dr-ali-v2-q13-33.json').read_text())
assert a2['status']==a['status'] and a2['source_pdf']==source and a2['source_sha256']==a['source_sha256']
assert a2['chapter']==bank['chapter'] and a2['bank_file']==name
assert a2['source_render_manifest_git_blob_shas']=={'254-269':'84296545bfbd22feb409e7afe042f9a3d45305d2'}
assert a2['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a2['source_question_span']==[13,33] and a2['source_pdf_pages']==[254,255]
assert a2['source_page_render_sha256']=={'254':'eceb42bc670cb63e2ed4d7b9b7598518913d02673e3ed3cc5bd6d708944a9e4f','255':'1f050998b22f8403aca494caaae9b9d6d363efb3ec4a71efa15ec2a324969c07'}
assert a2['printed_key_pdf_page']==271 and a2['printed_key_render_sha256']==a['printed_key_render_sha256']
keys2='ccccacadc dcddabdcbcad'.replace(' ','')
assert len(keys2)==21 and a2['verified_printed_keys']==dict(zip(map(str,range(13,34)),keys2))
assert list(a2['numbered_holds'])==list(map(str,[14,17,20,24,26,27,28,31,32])) and all(a2['numbered_holds'].values())
qs2=[q for q in bank['questions'] if 13<=q['no']<=33]
assert [q['no'] for q in qs2]==[n for n in range(13,34) if str(n) not in a2['numbered_holds']]
assert a2['batch_questions_sha256']=='f5554a32b0d226d90d55d6f427aa71ba8b3f1a0626fdd606cf04e7f6138a17ce'==sha(canon(qs2))
assert a2['figures']=={} and [r['printed_question'] for r in a2['published']]==[q['no'] for q in qs2]
for q,row in zip(qs2,a2['published']):
 n=q['no'];page=254 if n<=21 else 255
 assert q['id']==q['qKey']==row['id']==f'biotech-app-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys2[n-13])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a2['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-254-269/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
a3=json.loads((R/'review-data/biology-biotechnology-applications-dr-ali-v2-q34-62.json').read_text())
assert a3['status']==a['status'] and a3['source_pdf']==source and a3['source_sha256']==a['source_sha256']
assert a3['chapter']==bank['chapter'] and a3['bank_file']==name
assert a3['source_render_manifest_git_blob_shas']==a2['source_render_manifest_git_blob_shas']
assert a3['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a3['source_question_span']==[34,62] and a3['source_pdf_pages']==[256,257,258]
assert a3['source_page_render_sha256']=={'256':'4493418e1e266ed5380c5bcd30c0ad75e14a42937bc8c8162495bf8728a1f5b1','257':'03de1a442c93a74556a9089e9e4d0e426803c0e3fa94891c93407390e6650399','258':'396b04dca975dce42ab2f2e7a0c2f93c62ef26a5a48781d13794e2648cf2709e'}
assert a3['printed_key_pdf_page']==271 and a3['printed_key_render_sha256']==a['printed_key_render_sha256']
keys3='acaaadabcaabccbdbddbddcbcbdcc'
assert len(keys3)==29 and a3['verified_printed_keys']==dict(zip(map(str,range(34,63)),keys3))
assert list(a3['numbered_holds'])==list(map(str,[36,38,41,48,49,51,53,54,57,61])) and all(a3['numbered_holds'].values())
qs3=[q for q in bank['questions'] if 34<=q['no']<=62]
assert [q['no'] for q in qs3]==[n for n in range(34,63) if str(n) not in a3['numbered_holds']]
assert a3['batch_questions_sha256']=='16a04cf1e8d8454e10b982d4a94b52c94bc1c8abb324e0be9b44de5fd44b89db'==sha(canon(qs3))
assert a3['figures']=={} and [r['printed_question'] for r in a3['published']]==[q['no'] for q in qs3]
for q,row in zip(qs3,a3['published']):
 n=q['no'];page=256 if n<=42 else 257 if n<=53 else 258
 pages=[256,257] if n==42 else [page]
 assert q['id']==q['qKey']==row['id']==f'biotech-app-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys3[n-34])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a3['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-254-269/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
a4=json.loads((R/'review-data/biology-biotechnology-applications-dr-ali-v2-q63-82.json').read_text())
assert a4['status']==a['status'] and a4['source_pdf']==source and a4['source_sha256']==a['source_sha256']
assert a4['chapter']==bank['chapter'] and a4['bank_file']==name
assert a4['source_render_manifest_git_blob_shas']==a2['source_render_manifest_git_blob_shas']
assert a4['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a4['source_question_span']==[63,82] and a4['source_pdf_pages']==[258,259,260]
assert a4['source_page_render_sha256']=={'258':'396b04dca975dce42ab2f2e7a0c2f93c62ef26a5a48781d13794e2648cf2709e','259':'7ce67038d00a45a93b32983d57a0a6a0111b9252748c6ad5317d38290e3de234','260':'4be83baede0345d0d527b157ef1a3da18948f72b34fc439a79098dad72d91e26'}
assert a4['printed_key_pdf_page']==271 and a4['printed_key_render_sha256']==a['printed_key_render_sha256']
keys4='dbbabcbdc b cddd d a d c d d'.replace(' ','')
assert len(keys4)==20 and a4['verified_printed_keys']==dict(zip(map(str,range(63,83)),keys4))
assert list(a4['numbered_holds'])==list(map(str,[64,66,69,74,75,77,82])) and all(a4['numbered_holds'].values())
qs4=[q for q in bank['questions'] if 63<=q['no']<=82]
assert [q['no'] for q in qs4]==[n for n in range(63,83) if str(n) not in a4['numbered_holds']]
assert a4['batch_questions_sha256']=='ad0e82786540b293df3011495042e23e670a31cb3d665f7ef1cfca2f88450e47'==sha(canon(qs4))
assert a4['figures']=={} and [r['printed_question'] for r in a4['published']]==[q['no'] for q in qs4]
for q,row in zip(qs4,a4['published']):
 n=q['no'];page=258 if n==63 else 259 if n<=71 else 260
 pages=[258,259] if n==63 else [259,260] if n==71 else [page]
 assert q['id']==q['qKey']==row['id']==f'biotech-app-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys4[n-63])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a4['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-254-269/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
a5=json.loads((R/'review-data/biology-biotechnology-applications-dr-ali-v2-q83-100.json').read_text())
assert a5['status']==a['status'] and a5['source_pdf']==source and a5['source_sha256']==a['source_sha256']
assert a5['chapter']==bank['chapter'] and a5['bank_file']==name
assert a5['source_render_manifest_git_blob_shas']==a2['source_render_manifest_git_blob_shas']
assert a5['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a5['source_question_span']==[83,100] and a5['source_pdf_pages']==[260,261,262]
assert a5['source_page_render_sha256']=={'260':'4be83baede0345d0d527b157ef1a3da18948f72b34fc439a79098dad72d91e26','261':'b7aaa480d594405bd7eb3bb3d372eb845cda5203e7de595125f042546773739d','262':'19ea041bd776f851ac034eff50ab1a4195586691a08f0a304f2585cf5a09b7a0'}
assert a5['printed_key_pdf_page']==271 and a5['printed_key_render_sha256']==a['printed_key_render_sha256']
keys5='aaacccdcdadadbaaca'
assert len(keys5)==18 and a5['verified_printed_keys']==dict(zip(map(str,range(83,101)),keys5))
assert list(a5['numbered_holds'])==list(map(str,[83,89,90,93,94,95])) and all(a5['numbered_holds'].values())
qs5=[q for q in bank['questions'] if 83<=q['no']<=100]
assert [q['no'] for q in qs5]==[n for n in range(83,101) if str(n) not in a5['numbered_holds']]
assert a5['batch_questions_sha256']=='3ad0fc2c3f47fca6a05a3d000f49b6411dce087606b89296da4ff9f5dbfcd84c'==sha(canon(qs5))
assert a5['figures']=={} and [r['printed_question'] for r in a5['published']]==[q['no'] for q in qs5]
for q,row in zip(qs5,a5['published']):
 n=q['no'];page=261 if n<=97 else 262;pages=[261,262] if n==97 else [page]
 assert q['id']==q['qKey']==row['id']==f'biotech-app-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys5[n-83])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a5['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-254-269/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
a6=json.loads((R/'review-data/biology-biotechnology-applications-dr-ali-v2-q101-115.json').read_text())
assert a6['status']==a['status'] and a6['source_pdf']==source and a6['source_sha256']==a['source_sha256']
assert a6['chapter']==bank['chapter'] and a6['bank_file']==name
assert a6['source_render_manifest_git_blob_shas']==a2['source_render_manifest_git_blob_shas']
assert a6['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a6['source_question_span']==[101,115] and a6['source_pdf_pages']==[262,263]
assert a6['source_page_render_sha256']=={'262':'19ea041bd776f851ac034eff50ab1a4195586691a08f0a304f2585cf5a09b7a0','263':'e241cc500c3ef36e681010dcce58fd0457b0b5c546bf4fcb5c657171e839b90b'}
assert a6['printed_key_pdf_page']==271 and a6['printed_key_render_sha256']==a['printed_key_render_sha256']
keys6='ddabcdccdaccbad'
assert len(keys6)==15 and a6['verified_printed_keys']==dict(zip(map(str,range(101,116)),keys6))
assert list(a6['numbered_holds'])==list(map(str,[103,104,105,111])) and all(a6['numbered_holds'].values())
qs6=[q for q in bank['questions'] if 101<=q['no']<=115]
assert [q['no'] for q in qs6]==[n for n in range(101,116) if str(n) not in a6['numbered_holds']]
assert a6['batch_questions_sha256']=='df91a9b17ead45d06ca99bd873802b8a640b5ccdb041fe59f3c9f27663a560db'==sha(canon(qs6))
assert a6['figures']=={} and [r['printed_question'] for r in a6['published']]==[q['no'] for q in qs6]
for q,row in zip(qs6,a6['published']):
 n=q['no'];page=262 if n<=107 else 263
 assert q['id']==q['qKey']==row['id']==f'biotech-app-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys6[n-101])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==[page]
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a6['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-254-269/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
a7=json.loads((R/'review-data/biology-biotechnology-applications-dr-ali-v2-q116-142.json').read_text())
assert a7['status']==a['status'] and a7['source_pdf']==source and a7['source_sha256']==a['source_sha256']
assert a7['chapter']==bank['chapter'] and a7['bank_file']==name
assert a7['source_render_manifest_git_blob_shas']==a2['source_render_manifest_git_blob_shas']
assert a7['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a7['source_question_span']==[116,142] and a7['source_pdf_pages']==[263,264,265]
assert a7['source_page_render_sha256']=={'263':'e241cc500c3ef36e681010dcce58fd0457b0b5c546bf4fcb5c657171e839b90b','264':'876bf82612036570194c6bc939519c1be5f26d1cd2e50436026762fc198ab35d','265':'abd702e6b1306b9b0899a45e9a5519c02ed5e39288d84465760f63abe6ef8b40'}
assert a7['printed_key_pdf_page']==271 and a7['printed_key_render_sha256']==a['printed_key_render_sha256']
keys7='dddbdaaaddbbdadccbdcdbdbaca'
assert len(keys7)==27 and a7['verified_printed_keys']==dict(zip(map(str,range(116,143)),keys7))
assert list(a7['numbered_holds'])==list(map(str,[116,117,119,120,122,123,130,133,134,135,137,142])) and all(a7['numbered_holds'].values())
qs7=[q for q in bank['questions'] if 116<=q['no']<=142]
assert [q['no'] for q in qs7]==[n for n in range(116,143) if str(n) not in a7['numbered_holds']]
assert a7['batch_questions_sha256']=='aa2a2ecf0bbd4bc99fd345f34b1afb4fde011057563625ac8fef85548168cf27'==sha(canon(qs7))
assert a7['figures']=={} and [r['printed_question'] for r in a7['published']]==[q['no'] for q in qs7]
for q,row in zip(qs7,a7['published']):
 n=q['no'];page=263 if n==116 else 264 if n<=127 else 265
 pages=[263,264] if n==116 else [264,265] if n==127 else [page]
 assert q['id']==q['qKey']==row['id']==f'biotech-app-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys7[n-116])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a7['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-254-269/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
a8=json.loads((R/'review-data/biology-biotechnology-applications-dr-ali-v2-q143-166.json').read_text())
assert a8['status']==a['status'] and a8['source_pdf']==source and a8['source_sha256']==a['source_sha256']
assert a8['chapter']==bank['chapter'] and a8['bank_file']==name
assert a8['source_render_manifest_git_blob_shas']==a2['source_render_manifest_git_blob_shas']
assert a8['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a8['source_question_span']==[143,166] and a8['source_pdf_pages']==[266,267,268]
assert a8['source_page_render_sha256']=={'266':'7edd4991bfc94604d017847069795844ccf711b9acb50a50a6f2db1606a65389','267':'4008bc7b3ee5a8773cdab2fd507739afe954162243d35813afca3974de9913e2','268':'9565c5bf8a37121070b84b6d41dbe53b21281adcb267152a57807bdc3bb58fef'}
assert a8['printed_key_pdf_page']==271 and a8['printed_key_render_sha256']==a['printed_key_render_sha256']
keys8='cdaccdbcddacbcddcbdcabbc'
assert len(keys8)==24 and a8['verified_printed_keys']==dict(zip(map(str,range(143,167)),keys8))
assert list(a8['numbered_holds'])==['159','163'] and all(a8['numbered_holds'].values())
qs8=[q for q in bank['questions'] if 143<=q['no']<=166]
assert [q['no'] for q in qs8]==[n for n in range(143,167) if str(n) not in a8['numbered_holds']]
assert a8['batch_questions_sha256']=='65a59f8a53345012ed98fa1da0bf7396b43738f34f54b40bbbc2a6b6fec5ff21'==sha(canon(qs8))
assert a8['figures']=={} and [r['printed_question'] for r in a8['published']]==[q['no'] for q in qs8]
for q,row in zip(qs8,a8['published']):
 n=q['no'];page=266 if n<=157 else 267 if n<=164 else 268
 pages=[266,267] if n==157 else [page]
 assert q['id']==q['qKey']==row['id']==f'biotech-app-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys8[n-143])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a8['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-254-269/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
a9=json.loads((R/'review-data/biology-biotechnology-applications-dr-ali-v2-q167-194.json').read_text())
assert a9['status']==a['status'] and a9['source_pdf']==source and a9['source_sha256']==a['source_sha256']
assert a9['chapter']==bank['chapter'] and a9['bank_file']==name
assert a9['source_render_manifest_git_blob_shas']=={'254-269':'84296545bfbd22feb409e7afe042f9a3d45305d2','270-272':'49b98ba8879ccf7a79dd4bfa1cbfccf17f090d4a'}
assert a9['key_render_manifest_git_blob_sha']==a['key_render_manifest_git_blob_sha']
assert a9['source_question_span']==[167,194] and a9['source_pdf_pages']==[268,269,270]
assert a9['source_page_render_sha256']=={'268':'9565c5bf8a37121070b84b6d41dbe53b21281adcb267152a57807bdc3bb58fef','269':'9201935961ef09973603d0643d7a8eadb9f4a489c57afaaf0c51594d9ffda1d9','270':'8bdc94053585975e0d9fa27992e50d6ad0179c71f80a3910fd46a75b49eb2389'}
assert a9['printed_key_pdf_page']==271 and a9['printed_key_render_sha256']==a['printed_key_render_sha256']
keys9='aaacdbbbcaabdacacabcdccaacaa'
assert len(keys9)==28 and a9['verified_printed_keys']==dict(zip(map(str,range(167,195)),keys9))
assert list(a9['numbered_holds'])==list(map(str,[167,169,173,177,182,187,192,194])) and all(a9['numbered_holds'].values())
qs9=[q for q in bank['questions'] if 167<=q['no']<=194]
assert [q['no'] for q in qs9]==[n for n in range(167,195) if str(n) not in a9['numbered_holds']]
assert a9['batch_questions_sha256']=='d07202e745b7380d513e56a2297bf8733f9e48a570adb22ff874740dbc468c0e'==sha(canon(qs9))
assert a9['figures']=={} and [r['printed_question'] for r in a9['published']]==[q['no'] for q in qs9]
for q,row in zip(qs9,a9['published']):
 n=q['no'];page=268 if n<=172 else 269 if n<=182 else 270
 pages=[268,269] if n==172 else [269,270] if n==183 else [page]
 assert q['id']==q['qKey']==row['id']==f'biotech-app-dr-ali-v2-q{n:03}'
 assert q['a']==row['printed_key']==ord(keys9[n-167])-96 and q['acceptedCorrect']==[q['a']-1]
 assert q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages
 assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source and q['c']==bank['chapter']
 assert q['lockOrder'] is True and q['img']==[] and q['optionImages']==[[],[],[],[]]
 assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
 assert sha(q['q'].encode())==row['stem_sha256'] and [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for page,digest in a9['source_page_render_sha256'].items():
 render=R/f'source-pdfs/dr-ali-review/volume-2-review-{"254-269" if int(page)<270 else "270-272"}/pdf-page-{int(page):04}.jpg'
 if render.exists():assert sha(render.read_bytes())==digest
assert len(bank['questions'])==133 and {q['no'] for q in bank['questions']}|{*map(int,a['numbered_holds']),*map(int,a2['numbered_holds']),*map(int,a3['numbered_holds']),*map(int,a4['numbered_holds']),*map(int,a5['numbered_holds']),*map(int,a6['numbered_holds']),*map(int,a7['numbered_holds']),*map(int,a8['numbered_holds']),*map(int,a9['numbered_holds'])}==set(range(1,195))
print('PASS Dr. Ali Biotechnology Applications Q1–Q194: 133 source/key-reviewed cards, 61 numbered holds; duplicated chapter heading recorded')
