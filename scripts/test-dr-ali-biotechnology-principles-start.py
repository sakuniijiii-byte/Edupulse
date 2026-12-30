#!/usr/bin/env python3
"""Guard source/key-reviewed Dr. Ali Chapter 11 cards and numbered holds."""
import hashlib
import json
from pathlib import Path

R=Path(__file__).resolve().parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
canon=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
name='biology-biotechnology-principles-and-processes-dr-ali-ex1.json'
bank=json.loads((R/'data'/name).read_text())
source='DR.-ALI-OBJECTIVE-BIOLOGY-VOL-2.NOVA.pdf'
source_hash='2b7af47956eab2b2719a510da9605ed55d221684a284ad8d8ca110dec1479d3a'
blobs={'219-230':'a8e1a57b64b6337c35438eeea829d151e3709955','231-246':'e9c2fb050f38f830c1f7a47da6c2c40f7acfd99d'}
key_blob='6e816eadeb0e5e36045ef7c9860c98e46b3266ea'
key_hash='db3cd709b7d67195b74eb5eab050a3ff19194f496a28e070feac8bdc00bb3671'
pagehash={230:'8adc884c2437e0b3bec1ffa2980ff43909515ed64548967ab09d3a5b6ac6cc52',231:'b3b0107d4dfa737de6bfa31dc453d9dc7511dc205d90ca1abc2bc07cd401950f',232:'2aafadc751970f4693632f7da5c98baacb553b36bcf8bd3aa63a2134b8de55de',233:'3d6f1f45d8f5d7a9fbc22a3cb72db6369f9e79e0bb07372ee364079969a35883',234:'e3b3e9324b2654c5748f582bc244134ea1283841fc2c4595633adc6b7c31c0a1',235:'19f316ea1306c5e1ebd10d8e514e110ed520cdb22c33691bd1a1dfb2deb58e88',236:'f9122a896c9143e3b8268b9a342b23cbaec5c3b6e7c9481aea3906a5dc07a3cd',237:'29c4a224ef2f9bd14888d4594e26d35abc89161a29064f093b354ae31492fa78',238:'30c1a6d6b7e753cbb8ac7a7583c64ceedd9e9b4c8f9d35ffecd4f9869881b660',239:'2265558122243f0e2762c27853ac5dbf94bd164bc576355527d1ba445d58d5c5',240:'937f6a1a199daa8b0e8ee456c9d07e0667eae2396ccf0ab8d7453336b32c4235',241:'6f321109d766c0358d4145103a79c62f4089cd275505085c7e818d1d8b4b8565',242:'2fde1bb2ce6ffefba1f6639360f9a695615cc25c8a58bf4414ae1db27b601334',243:'7565b219dda1c2e4f20576205e2dc5a1da27bdf2299f6eede2e248121e619899',244:'169bec527c60c9d238f7c99766c01ac3864cc0c49b9353f65ad3aa3c78deeff8',245:'0c611a0db09c97a59e25f17b931d4dc8ba2ae6e6818677998dc49f2b01db1098',246:'a66cc88026f7853e582d60d6dcb2f6831a5d0cc613e7845e46d167ae4278d6b3',247:'9a46030d94c39f8e0d510ef230553a2bcc8ca18cab43329cb7149cd8b471f5b7',248:'221bd46fc7f07ae44490bc788dd3924970ace90e0516e08f960a2ae890cfdcc1',249:'6fa40a3c6ffeb046c1ad60acc1806995c87b3a7086b3fb4e576ad9f0a2417632',250:'e5c94087c127c481694393cc106e4f0f9df8942cde67ac8eee7fced4235ecd8a',251:'1561ab137870dde2e5c8404b3042eb5426bbc3ccb1604f48912056989f4731ee',252:'db3cd709b7d67195b74eb5eab050a3ff19194f496a28e070feac8bdc00bb3671'}
spans=[(1,20,[230,231],'badadbcccbacacaabacb',(6,7,9,16,17,19,20),'45722a0eeb737e91cc710fcbca35249c93df163348f6f20f642a0878128235ac'),(21,40,[231,232,233],'adddbbaccaccbacaddcd',(21,26,34),'4b428f08caaa8a58543af1475e64483ce5655742c1a482a174a0c51f0bf33ed5'),(41,65,[233,234,235,236],'bbaadbabccdcdbdbaadddbaad',(49,57,59,61,62,64),'7471e73e4a3d5799b5155feeb7ee3f23b51b89e69a2e94b74544e017ed8bd38d'),(66,90,[236,237,238],'abccaacbcdccbddbbcbbaddca',(72,81,87),'131bfb044baaccef45eda7622ea615c42e2c7b9ac556bb5a4b953e53f7b0fc58'),(91,125,[238,239,240,241],'ccabadbacbbadddaadaabdbabdbacdccdcc',(94,98,100,102,110,113,114,119,120,121,123),'44b5adfec93560bec329a084130827d62bdc628b14550e74eec4d3fdf7d4abe6'),(126,149,[242,243,244,245,246],'caadacdcdababddabbaaddcd',(128,129,131,132,133,135,137,140,144,145,146,149),'9f8c00feae795f3f88a98aa42ce4f49da9b6a457e030de682c2be779779618bc'),(150,166,[247,248,249],'abaccacaacdacdbad',(150,151,152,154,157,159,163),'1f0d20f7231f17692264798a7dc1b39518fb580a196ca0f7e34ef19b8209c414'),(167,195,[249,250,251,252],'dcccbcabcbddbdddabbaaaaaccdda',(173,182,183,186,192,193,194,195),'71aaeb95ef75df8ba80e0a13a03467e9300b62784ab1d30df38d3e57d830ddf2')]
assert bank['subject']=='Biology' and bank['chapter']=='Biotechnology: Principles and Processes'
assert bank['sourceId']=='dr-ali' and bank['sourcePdf']==source
assert bank['exerciseLabel']=='Volume 2 · Chapter 11 · source-reviewed (Q1–Q195; 57 holds excluded)'
qs=bank['questions'];assert len(qs)==138 and len({q['id'] for q in qs})==138
holds=set()
for first,last,pages,grid,held,digest in spans:
    assert len(grid)==last-first+1
    audit=json.loads((R/f'review-data/biology-biotechnology-principles-dr-ali-v2-q{first}-{last}.json').read_text())
    keys=dict(zip(map(str,range(first,last+1)),grid))
    rows=[q for q in qs if first<=q['no']<=last]
    assert audit['status']==('COMPLETE NUMBERED SOURCE REVIEW / PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED' if first==167 else 'PARTIAL LOCAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED')
    assert (audit['source_pdf'],audit['source_sha256'],audit['source_render_manifest_git_blob_shas'],audit['key_render_manifest_git_blob_sha'])==(source,source_hash,{**blobs,**({'247-253':key_blob} if first>=150 else {})},key_blob)
    assert (audit['chapter'],audit['bank_file'],audit['source_question_span'])==(bank['chapter'],name,[first,last])
    assert audit['source_pdf_pages']==pages and audit['source_page_render_sha256']=={str(n):pagehash[n] for n in pages}
    assert audit['printed_key_pdf_page']==252 and audit['printed_key_render_sha256']==key_hash
    assert audit['verified_printed_keys']==keys
    assert list(audit['numbered_holds'])==list(map(str,held)) and all(audit['numbered_holds'].values())
    holds.update(held)
    assert [q['no'] for q in rows]==[n for n in range(first,last+1) if n not in held]
    assert audit['batch_questions_sha256']==digest==sha(canon(rows))
    assert audit['figures']=={} and [r['printed_question'] for r in audit['published']]==[q['no'] for q in rows]
    for q,row in zip(rows,audit['published']):
        n=q['no'];page=230 if n<=13 else 231 if n<=21 else 232 if n<=28 else 233 if n<=41 else 234 if n<=51 else 235 if n<=63 else 236 if n<=73 else 237 if n<=83 else 238 if n<=93 else 239 if n<=105 else 240 if n<=116 else 241 if n<=125 else 242 if n<=133 else 243 if n<=140 else 244 if n<=144 else 245 if n<=146 else 246 if n<=149 else 247 if n<=154 else 248 if n<=162 else 249 if n<=170 else 250 if n<=182 else 251 if n<=193 else 252
        pages_used=[230,231] if n==13 else [233,234] if n==41 else [234,235] if n==51 else [235,236] if n==63 else [236,237] if n==73 else [237,238] if n==83 else [238,239] if n==93 else [239,240] if n==105 else [240,241] if n==116 else [248,249] if n==162 else [249,250] if n==170 else [page]
        assert q['id']==q['qKey']==row['id']==f'biotech-dr-ali-v2-q{n:03}'
        assert q['a']==row['printed_key']==ord(keys[str(n)])-96
        assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
        assert q['c']==bank['chapter'] and q['source']=='dr-ali' and q['section']=='ex1'
        assert q['sourcePdf']==source and q['sourcePage']==row['pdf_page']==page and q['sourcePages']==row['pdf_pages']==pages_used
        assert q['img']==[] and q['optionImages']==[[],[],[],[]]
        assert q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    for page in pages:
        folder='volume-2-review-219-230' if page==230 else 'volume-2-review-231-246' if page<=246 else 'volume-2-review-247-253'
        render=R/f'source-pdfs/dr-ali-review/{folder}/pdf-page-{page:04}.jpg'
        if render.exists():assert sha(render.read_bytes())==pagehash[page]
assert holds==set(range(1,196))-{q['no'] for q in qs} and len(holds)==57
key_render=R/'source-pdfs/dr-ali-review/volume-2-review-247-253/pdf-page-0252.jpg'
if key_render.exists():assert sha(key_render.read_bytes())==key_hash
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert index['files'].count(name)==1 and index['chapterCounts']['Biology|Biotechnology: Principles and Processes']==1373
print('PASS Dr. Ali Biotechnology Principles Q1–Q195: 138 source/key-reviewed cards, 57 numbered holds; complete chapter numbering')
