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
assert bank['exerciseLabel']=='Volume 1 · Chapter 9 · source-reviewed (Q1–Q37; 3 holds excluded)'
assert len(bank['questions'])==34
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
assert {q['no'] for q in bank['questions']} | {1,11,33}==set(range(1,38))
idx=json.loads((R/'data/practice-bank-index.json').read_text())
assert idx['files'].count(name)==1 and idx['chapterCounts']['Biology|Biomolecules']==213
print('PASS Volume 1 Biomolecules Q1–Q37: 34 cards, three holds; chapter and PDF incomplete')
