#!/usr/bin/env python3
"""Prevent promotion from copied Volume 2 Chapter 10 answer grid."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sha=lambda raw:hashlib.sha256(raw).hexdigest()
canon=lambda y:json.dumps(y,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
audit=json.loads((R/'review-data/biology-microbes-dr-ali-v2-q1-109-untrusted-copied-key.json').read_text())
source='DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
source_hash='2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
blobs={'216-218':'366035df54597eb6205e62533c09a91125a60266','219-230':'a8e1a57b64b6337c35438eeea829d151e3709955'}
pagehash={218:'30a70f3cb98c803f7936257db83514976d99241d5e274466766e2ae0cf49b0b3',219:'e82055c4a612d3de4d0657c0d686b36d33c22d825e20c52861f53c265d7953fe',220:'fcaf23cd24fd377757be0cda4d8527da21eb468dc53858c908cc37822fcf8938',221:'8729d0fe2c5fee5f6bf03042c48a4a1da2985f29bf071aa8d1ff42023d5abba7',222:'f66b7d39dee2e2312b8ce7dfed109e8450876be4a5056bc51f5aafe14cbdfd5b',223:'6cbe1cc70943ca41b2fa82d408ebbc7ec8031f4545e0f69802aaa6acb09fb4ae',224:'821b62f6a389926fa82e28ad89e98517746ba53c8a69d3a9c13ab8a87d2c2aaa',225:'1ef0d69278560cfd2992f976a80154515ab8ee8286e8134d2af1d4494e940508',226:'97f6a2387fe49060ab052326eef3ec41ce2d08b2ae83f5e7e843b0361e5dd182',227:'299a2caefae05d70b89fd32177000d249f82cbeb36280b597168aedf404f7cdf',228:'2046af2b7cafe05dc413f1bdda16aaa964f1273ecad2639a14f2aa119401ede2',229:'6fc0c4b9681f1b6508ec7f7da54639d51a4d51c33bdc0381fc46e76a311db47d'}
assert audit['status']=='COMPLETE NUMBERED SOURCE REVIEW / COPIED KEY UNTRUSTWORTHY / ZERO DR. ALI CARDS PUBLISHED / PRODUCTION UNVERIFIED'
assert audit['source_pdf']==source and audit['source_sha256']==source_hash
assert audit['chapter']=='Microbes in Human Welfare' and audit['source_question_span']==[1,109]
assert audit['source_pdf_pages']==list(range(218,230))
assert audit['source_render_manifest_git_blob_shas']==blobs
assert audit['source_page_render_sha256']=={str(n):digest for n,digest in pagehash.items()}
assert audit['printed_grid_pdf_page']==229 and audit['printed_grid_page_sha256']==pagehash[229]
assert audit['duplicate_grid_other_chapter']=='Strategies for Enhancement in Food Production'
assert audit['duplicate_grid_other_pdf_page']==217 and audit['duplicate_grid_other_page_sha256']=='94157d1885ddb4a9f52a3ef01b4dd014bc24cb5d0f2041ea79426baf3d098dd5'
food_audits=[json.loads((R/f'review-data/biology-strategies-for-food-production-dr-ali-v2-q{span}.json').read_text()) for span in ['1-40','41-83','84-109']]
food_grid=''.join(''.join(a['verified_printed_keys'].values()) for a in food_audits)
assert len(food_grid)==109 and sha(food_grid.encode())=='83c763c5ee788bd85e469333dc953c82c02c21fa78f39bcbda259f6c7b3c34a4'
assert audit['duplicate_grid_q1_to_q109_sha256']==sha(food_grid.encode())
assert audit['printed_grid_independently_read']=={str(n):food_grid[n-1] for n in range(1,110)}
page_map={218:list(range(1,11)),219:list(range(11,20)),220:list(range(20,36)),221:list(range(36,41)),222:list(range(41,47)),223:list(range(47,54)),224:list(range(54,58)),225:list(range(58,71)),226:[71,73,74,75],227:list(range(76,86)),228:list(range(86,103)),229:list(range(103,110))}
assert audit['source_page_question_numbers']=={str(n):nums for n,nums in page_map.items()}
assert sorted(n for nums in page_map.values() for n in nums)==[n for n in range(1,110) if n!=72]
assert audit['published']==[] and audit['bank_file'] is None
assert list(audit['numbered_holds'])==list(map(str,range(1,110)))
assert sha(canon(audit['numbered_holds']))=='0baca928c8b408c8e07a2b65be890d59cfde91b7fb423c06f0bd173378700d8c'
for page,nums in page_map.items():
    for n in nums:
        row=audit['numbered_holds'][str(n)]
        assert row['source_page']==page and row['source_status']=='present' and f'Q{n}' in row['reason'] and 'duplicates' in row['reason']
    folder='volume-2-review-216-218' if page==218 else 'volume-2-review-219-230'
    render=R/f'source-pdfs/dr-ali-review/{folder}/pdf-page-{page:04}.jpg'
    if render.exists():assert sha(render.read_bytes())==pagehash[page]
assert audit['numbered_holds']['72']['source_status']=='missing' and audit['numbered_holds']['72']['source_page']==226
# Keep the historical copied-grid audit immutable. New answers must be derived
# independently from the actual stems/ordered choices, never the p.229 grid.
new=json.loads((R/'review-data/biology-microbes-dr-ali-v2-independent-key-q1-35.json').read_text())
name='biology-microbes-in-human-welfare-dr-ali-ex1.json'
bank=json.loads((R/'data'/name).read_text())
assert new['status']=='PARTIAL INDEPENDENT SCIENTIFIC ANSWER KEY / COPIED PRINTED GRID IGNORED / PRODUCTION UNVERIFIED'
assert new['source_pdf']==source and new['source_sha256']==source_hash and new['chapter']=='Microbes in Human Welfare'
assert new['source_question_span']==[1,35] and new['source_pdf_pages']==[218,219,220]
assert new['source_page_render_sha256']=={str(p):pagehash[p] for p in (218,219,220)}
assert new['copied_grid_audit']=='biology-microbes-dr-ali-v2-q1-109-untrusted-copied-key.json'
assert new['copied_grid_used_for_scoring'] is False and new['bank_file']==name
assert (bank['sourceId'],bank['sourcePdf'],bank['chapter'],bank['subject'])==('dr-ali',source,'Microbes in Human Welfare','Biology')
assert bank['exercise']=='ex1' and bank['exerciseLabel']=='Volume 2 · Chapter 10 · independently keyed source-reviewed Q1–Q35 (nine holds excluded; copied printed grid ignored)'
assert len(bank['questions'])==26
independent={4:4,5:3,6:1,8:1,9:2,10:3,11:1,12:2,13:2,14:3,15:1,16:1,18:4,
             20:1,21:2,23:4,24:1,25:1,26:3,27:2,28:2,30:4,31:2,32:3,33:3,35:3}
held={1,2,3,7,17,19,22,29,34}
assert set(independent)|held==set(range(1,36)) and not set(independent)&held
assert [q['no'] for q in bank['questions']]==sorted(independent)
assert list(map(int,new['independently_keyed']))==sorted(independent)
assert set(map(int,new['numbered_holds']))==held
assert sha(canon(new['numbered_holds']))=='da0bac584d3e8ead8ca09e94583cf989753d26c455054dbf40f98796ddb04989'
assert new['batch_questions_sha256']==sha(canon(bank['questions']))=='893df46f056659441f75054d30922d2420acd572353a07269ebf848b4ef6f0c8'
for q in bank['questions']:
    n=q['no'];row=new['independently_keyed'][str(n)]
    pg=audit['numbered_holds'][str(n)]['source_page']
    pages=[218,219] if n==10 else [pg]
    refs=[f'pdf-figures/biology-microbes-dr-ali-v2-q{n:03}-table.png'] if n in (11,15) else []
    assert q['id']==q['qKey']==f'microbes-dr-ali-v2-q{n:03}'
    assert q['a']==row['answer']==independent[n] and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==pg and q['sourcePages']==row['source_pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1' and q['sourcePdf']==source
    assert q['c']==q['topic']=='Microbes in Human Welfare' and q['lockOrder'] is True
    assert q['img']==refs and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s']==row['reason'] and len(q['o'])==4 and all(q['o'])
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    assert sha(canon(q))==row['question_sha256']
    assert 'copied p.229 printed grid NOT used' in q['note']
for n in held:
    h=new['numbered_holds'][str(n)]
    assert h['answer'] is None and h['reason'] and h['source_pdf_pages']==[audit['numbered_holds'][str(n)]['source_page']]
assert set(new['figures'])=={'11','15'}
import shutil,subprocess
for n,xyxy,digest in [(11,[300,275,2250,1085],'d3828ee2196736d7cd53142140d0cadf759f8b051f990986c8c0fd9a70d8c691'),
                     (15,[300,1780,2250,2580],'09181eddedff44322a739c481f337bb314f42ff52f81f183f0a0ac6a76146fbc')]:
    f=new['figures'][str(n)];ref=f'pdf-figures/biology-microbes-dr-ali-v2-q{n:03}-table.png'
    raw=(R/'images'/ref).read_bytes()
    assert f['ref']==ref and f['source_pdf_page']==219 and f['crop_xyxy']==xyxy
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==f['sha256']==digest
    render=R/'source-pdfs/dr-ali-review/volume-2-review-219-230/pdf-page-0219.jpg'
    if shutil.which('convert') and render.exists():
        x0,y0,x1,y1=xyxy
        a=subprocess.check_output(['convert',str(render),'-crop',f'{x1-x0}x{y1-y0}+{x0}+{y0}','+repage','-resize','50%','-depth','8','gray:-'])
        b=subprocess.check_output(['convert',str(R/'images'/ref),'-depth','8','gray:-'])
        assert a==b
index=json.loads((R/'data/practice-bank-index.json').read_text())
# Continuation independently disposes every number Q36–Q109, while the
# Q1–Q35 batch above remains bit-for-bit pinned and the copied grid stays held.
rest=json.loads((R/'review-data/biology-microbes-dr-ali-v2-independent-key-q36-109.json').read_text())
rest_name='biology-microbes-in-human-welfare-dr-ali-ex1b.json'
more=json.loads((R/'data'/rest_name).read_text())
assert rest['source_pdf']==source and rest['source_sha256']==source_hash
assert rest['source_question_span']==[36,109] and rest['source_pdf_pages']==list(range(221,230))
assert rest['source_page_render_sha256']=={str(p):pagehash[p] for p in range(221,230)}
assert rest['copied_grid_audit']==new['copied_grid_audit'] and rest['copied_grid_used_for_scoring'] is False
assert rest['bank_file']==rest_name and rest['status']=='COMPLETE NUMBERING / PARTIAL INDEPENDENT SCIENTIFIC ANSWER KEY / COPIED GRID IGNORED / PRODUCTION UNVERIFIED'
assert (more['sourceId'],more['sourcePdf'],more['chapter'],more['subject'],more['exercise'])==('dr-ali',source,'Microbes in Human Welfare','Biology','ex1b')
assert more['exerciseLabel']=='Volume 2 · Chapter 10 · independently keyed Q36–Q109 (scientific holds excluded; copied printed grid ignored)'
rest_keys={37:4,40:1,41:1,43:4,44:4,48:2,49:4,52:4,53:4,55:3,57:4,58:2,59:4,60:3,61:4,62:2,63:3,64:2,66:2,67:3,68:2,70:3,71:2,75:1,76:2,78:4,79:1,80:4,81:1,82:3,83:2,84:1,85:4,86:2,87:2,88:3,89:4,90:3,91:2,92:2,93:3,95:2,97:3,103:3,104:3,105:1,107:4,109:4}
rest_holds={36,38,39,42,45,46,47,50,51,54,56,65,69,72,73,74,77,94,96,98,99,100,101,102,106,108}
assert set(rest_keys)|rest_holds==set(range(36,110)) and not set(rest_keys)&rest_holds
assert len(more['questions'])==48 and [q['no'] for q in more['questions']]==sorted(rest_keys)
assert set(map(int,rest['independently_keyed']))==set(rest_keys)
assert set(map(int,rest['numbered_holds']))==rest_holds
assert sha(canon(rest['numbered_holds']))=='af5da34bcd17224cbf0c8559fcea066b98a6542de8a5fa7d462820770e923040'
assert rest['batch_questions_sha256']==sha(canon(more['questions']))=='3ed29606be6a1b1d83bcfa6ceb69e0f38d939b68b24993458c353871671fd867'
for q in more['questions']:
    n=q['no'];row=rest['independently_keyed'][str(n)]
    pg=audit['numbered_holds'][str(n)]['source_page']
    pages={40:[221,222],57:[224,225],102:[228,229]}.get(n,[pg])
    assert q['id']==q['qKey']==f'microbes-dr-ali-v2-q{n:03}'
    assert q['a']==row['answer']==rest_keys[n] and q['acceptedCorrect']==[q['a']-1]
    assert q['sourcePage']==pg and q['sourcePages']==row['source_pdf_pages']==pages
    assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
    assert q['c']==q['topic']=='Microbes in Human Welfare' and q['lockOrder'] is True
    assert q['img']==[] and q['optionImages']==[[],[],[],[]]
    assert q['q'] and q['s']==row['reason'] and len(q['o'])==4 and len(set(q['o']))==4
    assert sha(q['q'].encode())==row['stem_sha256']
    assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    assert sha(canon(q))==row['question_sha256'] and 'copied p.229 grid NOT used' in q['note']
for n in rest_holds:
    h=rest['numbered_holds'][str(n)]
    assert h['answer'] is None and h['reason'] and h['source_pdf_pages']==[audit['numbered_holds'][str(n)]['source_page']]
assert len({q['id'] for q in bank['questions']+more['questions']})==74
assert set(range(1,110))=={q['no'] for q in bank['questions']+more['questions']}|held|rest_holds
assert index['chapterCounts']['Biology|Microbes in Human Welfare']==176
assert index['files'].count(name)==index['files'].count(rest_name)==1
assert len(set(range(1,110))-(set(independent)|set(rest_keys)))==35
assert 72 not in independent and audit['numbered_holds']['72']['source_status']=='missing'
print('PASS Dr. Ali Microbes Q1–Q109: 74 independently scientifically keyed cards, 35 explicit holds including absent Q72; copied p.229 grid never used for scoring')
