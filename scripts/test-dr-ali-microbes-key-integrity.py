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
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert index['chapterCounts']['Biology|Microbes in Human Welfare']==102
assert not any('microbes' in f and 'dr-ali' in f for f in index['files'])
print('PASS Dr. Ali Microbes Q1–Q109: copied unrelated key and missing Q72; zero Dr. Ali cards scored; 109 individually numbered holds')
