#!/usr/bin/env python3
"""Guard source/key reviewed XI Test III Q1–Q16; the figure hold is unscored."""
import hashlib
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
sha=lambda x:hashlib.sha256(x).hexdigest()
canon=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
name='biology-diversity-in-the-living-world-dr-ali-v1-full-test3-q1-16.json'
d=json.loads((R/'review-data/biology-full-test-3-dr-ali-v1-q1-16.json').read_text())
b=json.loads((R/'data'/name).read_text())
assert d['status']=='PARTIAL TEST-NUMBERING DISPOSITION / PRODUCTION UNVERIFIED'
assert d['source_pdf']==b['sourcePdf']=='DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
assert d['source_sha256']=='f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd'
assert d['source_render_manifest_git_blob']=='a04884a515c45868bb3e689b5cd4366e0bcebf76'
assert d['section']=='XI Full Syllabus Test III' and d['source_question_span']==[1,16]
assert d['source_pdf_pages']==[590,591] and d['source_page_render_sha256']=={
    '590':'28d2136c325c38d9afd141faf3fae4821e720385fcf68e03c6f1a511d02aa8b6',
    '591':'c7144e7d64dd805d74ff97a82bf1cf01b03cf078fe4dac4d7da8feb70ead0333'}
assert d['printed_key_pdf_page']==597 and d['printed_key_render_sha256']=='724a3ed36348d11afae7acf4daf4973d750f5a786a0832327141bf26a7f6ecd3'
keys='ccdcaadcccbbccba'
assert d['verified_printed_keys']=={str(n):keys[n-1] for n in range(1,17)}
assert set(d['numbered_holds'])=={'16'} and d['numbered_holds']['16']['printed_key']=='a'
assert sha(canon(d['numbered_holds']))=='c9e209589ebde0eda6ee68e3268bbc371ea664a165ce5396af1df2dc23e95905'
assert d['figures']=={} and d['numbered_holds']['16']['reason']
assert b['sourceId']=='dr-ali' and b['exercise']=='full-test-3' and b['subject']=='Biology'
assert b['chapter']=='Diversity in the Living World'
assert b['exerciseLabel']=='Volume 1 · XI Full Syllabus Test III · source-reviewed Q1–Q90; 15 holds excluded'
assert d['bank_files']=={name:sha(canon(b['questions']))}
assert [q['no'] for q in b['questions']]==list(range(1,16))
assert [r['printed_question'] for r in d['published']]==list(range(1,16))
for q,row in zip(b['questions'],d['published']):
    n=q['no']
    assert row['bank_file']==name and row['chapter']==q['c']==q['topic']==b['chapter']
    assert q['id']==q['qKey']==row['id']==f'v1-full-test3-q{n:03d}'
    assert q['a']==ord(row['printed_key'])-96==ord(keys[n-1])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['source']=='dr-ali' and q['section']=='full-test-3' and q['lockOrder'] is True
    assert q['sourcePage']==row['pdf_page']==590 and q['sourcePages']==row['pdf_pages']==[590]
    assert q['sourcePdf']==d['source_pdf'] and q['img']==row['figure_refs']==[]
    assert q['optionImages']==[[],[],[],[]] and len(q['o'])==4 and q['s']
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
for pg,digest in (*d['source_page_render_sha256'].items(),('597',d['printed_key_render_sha256'])):
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-587-597/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
idx=json.loads((R/'data/practice-bank-index.json').read_text())
assert idx['files'].count(name)==1 and idx['chapterCounts']['Biology|Diversity in the Living World']==6071
print('PASS Volume 1 XI Test III Q1–Q16: 15 routed scored, 1 figure hold; next ledger checked separately')

second=json.loads((R/'review-data/biology-full-test-3-dr-ali-v1-q17-26.json').read_text())
for field in ('status','source_pdf','source_sha256','source_render_manifest_git_blob','section',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert second[field]==d[field]
assert second['source_question_span']==[17,26] and second['source_pdf_pages']==[591]
assert second['source_page_render_sha256']=={'591':'c7144e7d64dd805d74ff97a82bf1cf01b03cf078fe4dac4d7da8feb70ead0333'}
second_keys='dbcccdbdad'
assert second['verified_printed_keys']=={str(n):second_keys[n-17] for n in range(17,27)}
assert set(second['numbered_holds'])=={'17','20'}
assert sha(canon(second['numbered_holds']))=='86c8848cf9869b419f7b1b13aff9c3f2c064d48540311ad779dadb9ced721e74'
assert second['figures']=={}
assert all(h['printed_key']==second_keys[int(n)-17] and h['reason'] and h['source_pdf_pages']==[591] for n,h in second['numbered_holds'].items())
assert [row['printed_question'] for row in second['published']]==[18,19,21,22,23,24,25,26]
second_cards={}
for fn,digest in second['bank_files'].items():
    bank=json.loads((R/'data'/fn).read_text())
    assert bank['sourceId']=='dr-ali' and bank['exercise']=='full-test-3' and bank['sourcePdf']==d['source_pdf']
    assert bank['subject']=='Biology' and bank['exerciseLabel']=='Volume 1 · XI Full Syllabus Test III · source-reviewed Q1–Q90; 15 holds excluded'
    assert sha(canon(bank['questions']))==digest and idx['files'].count(fn)==1
    for q in bank['questions']:
        assert q['no'] not in second_cards and q['c']==q['topic']==bank['chapter']
        second_cards[q['no']]=(fn,q)
assert sorted(second_cards)==[r['printed_question'] for r in second['published']]
for row in second['published']:
    n=row['printed_question'];fn,q=second_cards[n]
    assert row['bank_file']==fn and row['chapter']==q['c']
    assert q['id']==q['qKey']==row['id']==f'v1-full-test3-q{n:03d}'
    assert q['a']==ord(row['printed_key'])-96==ord(second_keys[n-17])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['source']=='dr-ali' and q['section']=='full-test-3' and q['lockOrder'] is True
    assert q['sourcePage']==row['pdf_page']==591 and q['sourcePages']==row['pdf_pages']==[591]
    assert q['sourcePdf']==d['source_pdf'] and q['img']==row['figure_refs']==[]
    assert q['optionImages']==[[],[],[],[]] and len(q['o'])==4 and q['s']
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
assert sorted([q['no'] for q in b['questions']]+list(second_cards)+[int(n) for batch in (d,second) for n in batch['numbered_holds']])==list(range(1,27))
assert idx['chapterCounts']['Biology|Morphology and Anatomy of Flowering Plants']==2189
assert idx['chapterCounts']['Biology|Structural Organisation in Animals']==1422
assert idx['chapterCounts']['Biology|Principles of Inheritance and Variation']==1808
print('PASS Volume 1 XI Test III Q1–Q26: 23 routed scored, 3 held; next ledgers checked separately')

reviewed=[d,second]
all_scored={q['no']:q for q in b['questions']}
all_scored.update((n,q) for n,(_,q) in second_cards.items())
for batch,span,keys,pages,expected_holds,hold_digest in (
    ('q27-40',[27,40],'cdcacbadcbdcbd',[591,592,593],{'27','32','40'},'245a454bbb249bc5c360afcca6902ebb4c3bc6b57f3d3af732ed84cb2223ade5'),
    ('q41-53',[41,53],'abadaadbdbbbc',[593],{'43','51'},'af181760f3dbb7aa28c4f4a368b42f7f52c19acf959669c12102108eb7db8359')):
    ledger=json.loads((R/f'review-data/biology-full-test-3-dr-ali-v1-{batch}.json').read_text())
    reviewed.append(ledger)
    for field in ('status','source_pdf','source_sha256','source_render_manifest_git_blob','section',
                  'printed_key_pdf_page','printed_key_render_sha256'):
        assert ledger[field]==d[field]
    assert ledger['source_question_span']==span and ledger['source_pdf_pages']==pages
    assert ledger['verified_printed_keys']=={str(n):keys[n-span[0]] for n in range(span[0],span[1]+1)}
    assert set(ledger['numbered_holds'])==expected_holds
    assert sha(canon(ledger['numbered_holds']))==hold_digest and ledger['figures']=={}
    for n,h in ledger['numbered_holds'].items():
        assert h['printed_key']==keys[int(n)-span[0]] and h['reason'] and set(h['source_pdf_pages'])<=set(pages)
    for pg,digest in ledger['source_page_render_sha256'].items():
        image=R/f'source-pdfs/dr-ali-review/volume-1-review-587-597/pdf-page-{int(pg):04}.jpg'
        if image.exists():assert sha(image.read_bytes())==digest
    batch_cards={}
    for filename,digest in ledger['bank_files'].items():
        bank=json.loads((R/'data'/filename).read_text())
        assert bank['sourceId']=='dr-ali' and bank['exercise']=='full-test-3' and bank['subject']=='Biology'
        assert bank['sourcePdf']==d['source_pdf'] and bank['exerciseLabel']=='Volume 1 · XI Full Syllabus Test III · source-reviewed Q1–Q90; 15 holds excluded'
        assert idx['files'].count(filename)==1
        subset=[q for q in bank['questions'] if span[0]<=q['no']<=span[1]]
        assert sha(canon(subset))==digest
        for q in subset:
            assert q['no'] not in all_scored and q['no'] not in batch_cards and q['c']==q['topic']==bank['chapter']
            batch_cards[q['no']]=(filename,q)
    assert sorted(batch_cards)==[r['printed_question'] for r in ledger['published']]
    for row in ledger['published']:
        n=row['printed_question'];filename,q=batch_cards[n]
        assert row['bank_file']==filename and row['chapter']==q['c']
        assert q['id']==q['qKey']==row['id']==f'v1-full-test3-q{n:03d}'
        assert q['a']==ord(row['printed_key'])-96==ord(keys[n-span[0]])-96 and q['acceptedCorrect']==[q['a']-1]
        assert q['source']=='dr-ali' and q['section']=='full-test-3' and q['lockOrder'] is True
        assert q['sourcePage']==row['pdf_page'] and q['sourcePages']==row['pdf_pages']
        assert set(q['sourcePages'])<=set(pages) and q['sourcePage'] in q['sourcePages']
        assert q['sourcePdf']==d['source_pdf'] and q['img']==row['figure_refs']==[]
        assert q['optionImages']==[[],[],[],[]] and len(q['o'])==4 and q['s']
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    all_scored.update((n,q) for n,(_,q) in batch_cards.items())
all_held={int(n) for ledger in reviewed for n in ledger['numbered_holds']}
assert len(all_scored)==45 and len(all_held)==8 and not (all_scored.keys() & all_held)
assert sorted(all_scored.keys() | all_held)==list(range(1,54))
assert idx['chapterCounts']['Biology|Structural Organisation in Animals']==1422
assert idx['chapterCounts']['Biology|Biomolecules']==1386
assert idx['chapterCounts']['Biology|Cell Cycle and Cell Division']==1236
assert idx['chapterCounts']['Biology|Cell: The Unit of Life']==1530
assert idx['chapterCounts']['Biology|Transport in Plants']==219
assert idx['chapterCounts']['Biology|Mineral Nutrition']==167
assert idx['chapterCounts']['Biology|Photosynthesis in Plants']==1389
print('PASS Volume 1 XI Test III Q1–Q53: 45 routed scored, 8 explicitly held; last ledger checked separately')

last=json.loads((R/'review-data/biology-full-test-3-dr-ali-v1-q54-90.json').read_text())
reviewed.append(last)
assert last['status']=='COMPLETE TEST-NUMBERING DISPOSITION / PRODUCTION UNVERIFIED'
for field in ('source_pdf','source_sha256','source_render_manifest_git_blob','section',
              'printed_key_pdf_page','printed_key_render_sha256'):
    assert last[field]==d[field]
assert last['source_question_span']==[54,90] and last['source_pdf_pages']==[593,594,595,596]
assert last['source_page_render_sha256']=={
    '593':'27f7e0ec23fa2efa8259da8f83e1754c9d2e2777f4ba7695cb62233683e55c12',
    '594':'81cdedb0636e1ac3475ae908ad32bc972ccbc6761dc4e8626670ea8d3afd1cdc',
    '595':'8893c6c3bcfe0c9bbdaeca74f3a2c84aa636bd12c2685ef1f93b176959b1d02d',
    '596':'e395046f11b2c21b9e882c328de56a5e218b0ff5915e4557610292ab11fbace5'}
last_keys='acacdaccaccddcaaccaadaccbaabbcadbdbda'
assert last['verified_printed_keys']=={str(n):last_keys[n-54] for n in range(54,91)}
assert set(last['numbered_holds'])=={'54','69','71','76','84','85','86'}
assert sha(canon(last['numbered_holds']))=='b474e9a46262f1c4519a6c9be4bb14a92e4e92194d03075af2eb7d6b1e7e7446'
assert last['figures']=={}
for n,h in last['numbered_holds'].items():
    assert h['printed_key']==last_keys[int(n)-54] and h['reason'] and set(h['source_pdf_pages'])<=set(last['source_pdf_pages'])
for pg,digest in last['source_page_render_sha256'].items():
    image=R/f'source-pdfs/dr-ali-review/volume-1-review-587-597/pdf-page-{int(pg):04}.jpg'
    if image.exists():assert sha(image.read_bytes())==digest
last_cards={}
for filename,digest in last['bank_files'].items():
    bank=json.loads((R/'data'/filename).read_text())
    assert bank['sourceId']=='dr-ali' and bank['exercise']=='full-test-3' and bank['subject']=='Biology'
    assert bank['sourcePdf']==d['source_pdf'] and bank['exerciseLabel']=='Volume 1 · XI Full Syllabus Test III · source-reviewed Q1–Q90; 15 holds excluded'
    assert idx['files'].count(filename)==1
    subset=[q for q in bank['questions'] if 54<=q['no']<=90]
    assert sha(canon(subset))==digest
    for q in subset:
        assert q['no'] not in all_scored and q['no'] not in last_cards and q['c']==q['topic']==bank['chapter']
        last_cards[q['no']]=(filename,q)
assert sorted(last_cards)==[r['printed_question'] for r in last['published']]
for row in last['published']:
    n=row['printed_question'];filename,q=last_cards[n]
    assert row['bank_file']==filename and row['chapter']==q['c']
    assert q['id']==q['qKey']==row['id']==f'v1-full-test3-q{n:03d}'
    assert q['a']==ord(row['printed_key'])-96==ord(last_keys[n-54])-96 and q['acceptedCorrect']==[q['a']-1]
    assert q['source']=='dr-ali' and q['section']=='full-test-3' and q['lockOrder'] is True
    assert q['sourcePage']==row['pdf_page'] and q['sourcePages']==row['pdf_pages']
    assert set(q['sourcePages'])<=set(last['source_pdf_pages']) and q['sourcePage'] in q['sourcePages']
    assert q['sourcePdf']==d['source_pdf'] and q['img']==row['figure_refs']==[]
    assert q['optionImages']==[[],[],[],[]] and len(q['o'])==4 and q['s']
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
all_scored.update((n,q) for n,(_,q) in last_cards.items())
all_held={int(n) for ledger in reviewed for n in ledger['numbered_holds']}
assert len(all_scored)==75 and len(all_held)==15 and not (all_scored.keys() & all_held)
assert sorted(all_scored.keys() | all_held)==list(range(1,91))
assert idx['chapterCounts']['Biology|Respiration in Plants']==999
assert idx['chapterCounts']['Biology|Plant Growth and Development']==989
assert idx['chapterCounts']['Biology|Digestion and Absorption']==242
assert idx['chapterCounts']['Biology|Excretory Products and their Elimination']==1261
assert idx['chapterCounts']['Biology|Neural Control and Coordination']==989
print('PASS Volume 1 XI Test III Q1–Q90: 75 routed scored, 15 held; whole-PDF production still unverified')

# Final-page source/key recheck, including Q80's page-turn options.
assert last['final_page_recheck']['printed_key_pdf_page']==597
assert last['final_page_recheck']['source_pdf_pages']==[595,596]
assert last['final_page_recheck']['questions_checked']==list(range(80,91))
assert last['final_page_recheck']['cross_page_question']==80
assert last['final_page_recheck']['scored']==[80,81,82,83,87,88,89,90]
assert last['final_page_recheck']['numbered_holds']==[84,85,86]
assert ''.join(last['verified_printed_keys'][str(n)] for n in range(80,91))=='abbcadbdbda'
rows={r['printed_question']:r for r in last['published'] if r['printed_question']>=80}
assert rows[80]['pdf_page']==595 and rows[80]['pdf_pages']==[595,596]
assert all(rows[n]['pdf_page']==596 and rows[n]['pdf_pages']==[596] for n in (81,82,83,87,88,89,90))
assert all(last['numbered_holds'][str(n)]['source_pdf_pages']==[596] for n in (84,85,86))
assert 'incomplete stem' in last['numbered_holds']['84']['reason']
assert 'reverses II/III' in last['numbered_holds']['86']['reason']
print('PASS Test III final-page reread Q80–Q90: 8 scored, 3 held, cross-page Q80 pinned')
