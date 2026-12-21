#!/usr/bin/env python3
"""Guard individually reviewed Dr. Ali Digestion Q1–Q251 with numbered holds."""
import hashlib
import json
from pathlib import Path

R=Path(__file__).resolve().parents[1]
sha=lambda v:hashlib.sha256(v).hexdigest()
canon=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
name='biology-digestion-and-absorption-dr-ali-ex1b.json'
chapter='Digestion and Absorption'
source='DR-ALI-OBJECTIVE-BIOLOGY-VOL-1.pdf'
bank=json.loads((R/'data'/name).read_text())
assert (bank['sourceId'],bank['sourcePdf'],bank['chapter'],bank['subject'])==('dr-ali',source,chapter,'Biology')
assert bank['exerciseLabel']=='Volume 1 · Chapter 16 · source-reviewed Q1–Q251; 27 holds excluded'
refs={'402-417':'0b66acd93ba42c371b2af69fcca1f7a3838486e5','418-425':'a1ddd7bf185bb9a00723692697529aaa7513458c'}
batches=[
 ('q1-29',1,29,{1:'d',2:'c',3:'d',4:'c',5:'c',6:'c',7:'d',8:'a',9:'d',10:'d',11:'c',12:'b',13:'b',14:'a',15:'b',16:'b',17:'a',18:'a',19:'c',20:'d',21:'c',22:'b',23:'a',24:'c',25:'c',26:'a',27:'a',28:'c',29:'d'},
  {28},'769769121aeee926412368ff08211373324f854c356abd0895a1d056c4ad1791','174444514ce3783626bc77f9cf4a168b009b3dddd7ea00e024602e87a8ddd3cb',
  {404:'43a2a4f1b77704a1b602f2b24486f4d05ee32ebf460345844c56626094dc8a4e',405:'7aa5e0194eef479423d58b184770a3f064c8e9170f7dca0fb22b1c8f9b163219'},{}),
 ('q30-40',30,40,{30:'a',31:'a',32:'a',33:'b',34:'d',35:'b',36:'a',37:'d',38:'b',39:'d',40:'a'},
  set(),'5defb19095309f71cafda9594437b35064cf1117a51b1d060075ca3f96ffd622','44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a',
  {406:'e256a46cf516cfeabbc3c508e90b8af23e46dd330464d10c17f55c28c7529839',407:'08b4896643d5eb6d7cbbbecdd0579740df3e8c40cebf7976dc6d422fc2a9fdef'},
  {'pdf-figures/biology-digestion-dr-ali-v1-q30-gut-wall.png':'6c9e0c7290d8bcd4359beca2c81b5166c6a8daffd6457347ffda298691324887','pdf-figures/biology-digestion-dr-ali-v1-q40-villus.png':'6a64857e71e884cf834c9bbc40486d4c9f38ed2135755000d49664c37be611ab'}),
 ('q41-67',41,67,{41:'b',42:'d',43:'a',44:'d',45:'a',46:'a',47:'a',48:'c',49:'d',50:'c',51:'c',52:'a',53:'b',54:'b',55:'d',56:'a',57:'d',58:'b',59:'d',60:'a',61:'d',62:'a',63:'c',64:'b',65:'a',66:'a',67:'d'},
  {67},'c15dc769c2ee1f8f73c6c1b844038ddf6408499696e7164e6e4599dd7a54bc0b','ff7ed26fa8cc52ded2330d13312580d4834e5f2d871d37f16465c3f636c749ab',
  {407:'08b4896643d5eb6d7cbbbecdd0579740df3e8c40cebf7976dc6d422fc2a9fdef',408:'d519734f448d2843d312f96f7eac5b4d8db599ab25615ecf467a21dd7d72a335'},
  {'pdf-figures/biology-digestion-dr-ali-v1-q60-ducts.png':'338d29a4951218717586fcf2f915ce950b1a235e5294c39bb19529f35c56e773'}),
 ('q68-97',68,97,{68:'b',69:'c',70:'a',71:'a',72:'b',73:'a',74:'c',75:'b',76:'c',77:'a',78:'d',79:'d',80:'b',81:'b',82:'d',83:'a',84:'d',85:'a',86:'a',87:'a',88:'d',89:'c',90:'a',91:'a',92:'c',93:'c',94:'a',95:'d',96:'d',97:'b'},
  {83,90},'c741f82ea4eae4ebd51f8b0ee0a0f9ee5951c4c7b9a1094d3beb805ebc8642b7','966b7ec76e9376b98bcfdc6d4b01fba3f22b241ac9b4eec37753f21097789582',
  {409:'6b4ca2660499c325c9bc0f0f585f7bd9b339edb6d2daee8444a67ea35bcafa77',410:'e8a3fdb6bc43767e3956005026d20c97935064d6c7b77e4c43574ddede5e387d'},{}),
 ('q98-120',98,120,{98:'b',99:'a',100:'a',101:'d',102:'b',103:'b',104:'d',105:'c',106:'a',107:'b',108:'a',109:'b',110:'b',111:'d',112:'a',113:'a',114:'c',115:'c',116:'c',117:'c',118:'d',119:'c',120:'c'},
  set(),'abd843ac25e9a59fd2835add2448d7bafed0ee6c2c418123c0cd4b7badba0fd6','44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a',
  {411:'12e130b908bcc2a4c887e9d077a205c0ed6a6f87f28f565b9e7d97d69cb3d550',412:'b096ec5fa561b0e6910b718f2ad62f5e01f8126d2a677bd3eefc17354b4585bd'},
  {'pdf-figures/biology-digestion-dr-ali-v1-q110-carbohydrate-pathways.png':'b9e9c30e9e388b5aa3f3f93a8220c3d6efc866029ce05518a48fc159e90da2f3'}),
 ('q121-140',121,140,{121:'b',122:'a',123:'c',124:'d',125:'d',126:'c',127:'d',128:'a',129:'b',130:'c',131:'a',132:'d',133:'d',134:'a',135:'c',136:'d',137:'d',138:'c',139:'d',140:'a'},
  set(),'f83074d38bd87d1dfe7ebd730148431bc6280456f395539408d777ccd8992cc3','44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a',
  {412:'b096ec5fa561b0e6910b718f2ad62f5e01f8126d2a677bd3eefc17354b4585bd',413:'d966b81059fa519232107f0e20781353f0ed4eee4dfd1255f7c23bf1ffd4252e',414:'6dbd59a29fc0be89dcce97ac81b42b9a71fe0411e106abdf3a753e53fb6d4ad8'},
  {'pdf-figures/biology-digestion-dr-ali-v1-q140-digestive-system.png':'523422e9f7f9b2f90f56b377e335b710cf8dcc9ec44de11a55efb2ceec81e98a'}),
 ('q141-173',141,173,{141:'d',142:'c',143:'a',144:'b',145:'c',146:'b',147:'d',148:'d',149:'d',150:'b',151:'c',152:'d',153:'c',154:'b',155:'c',156:'d',157:'d',158:'b',159:'d',160:'b',161:'d',162:'c',163:'d',164:'b',165:'c',166:'a',167:'c',168:'d',169:'a',170:'a',171:'c',172:'b',173:'a'},
  {142,168,170},'7818f491dc5f0a8cc2b62cb779a930d7f8f7006235dc715127a55ca9179246c7','374549201982517ceaf086d2d293dcc0d637d1b5545dca51ceda157cd5b5db88',
  {415:'7fe3d278b80ee208211880c64a65f7dea46c7e97adccd7cb5e41dec55d17fd19',416:'eb3772b542a03d3ee234062997e0a0991a20e7a5bf5c3dc9cccfb667bfe10cb4'},
  {'pdf-figures/biology-digestion-dr-ali-v1-q173-malnutrition-statements.png':'c2c83b5d03fb31941db8f856d9e67a6fc18cf3dc69e380906f53ee33d0cc3162'}),
 ('q174-193',174,193,{174:'a',175:'a',176:'a',177:'d',178:'b',179:'b',180:'a',181:'b',182:'d',183:'a',184:'c',185:'b',186:'d',187:'c',188:'a',189:'b',190:'d',191:'c',192:'c',193:'d'},
  {175,178,180,181,184,189,190,192},'f3ad272749bb6a5d8fe9781c619ead8a285b4ace14bcf700c11b11347020b89f','621cd2f1f982a4066331316867fbe2b62d18e18c3cc85609454b85854f0200cb',
  {416:'eb3772b542a03d3ee234062997e0a0991a20e7a5bf5c3dc9cccfb667bfe10cb4',417:'dc173e848e4a4e453bb42b790a699454896926073dfa8801e8dc95a20b57435d',418:'40679876dc5fcf30c3bbfae22e378c7c2b9d125d6fe5d4de8689c2c70b9b82f9',419:'e18d1e96199ca5f9250a0d106de9442f0c723cee6143a04f332a10bfb3b15851'},{}),
 ('q194-216',194,216,{194:'c',195:'a',196:'a',197:'a',198:'d',199:'c',200:'a',201:'d',202:'d',203:'b',204:'a',205:'a',206:'b',207:'d',208:'a',209:'c',210:'b',211:'a',212:'a',213:'d',214:'a',215:'d',216:'c'},
  {196,199,213,214,216},'e3593b4cc689f2d9c96bf41f9da94b93a6fe364f4e3eb2a31e36993de38d8cf5','e83fe8a34890bb59bafd42342fedfe01ce4ed3e56826438876f6b93da801baad',
  {419:'e18d1e96199ca5f9250a0d106de9442f0c723cee6143a04f332a10bfb3b15851',420:'421decd01a6b62093451d87070b941303bb5be611b0184cf84cd53de02948b73'},{'pdf-figures/biology-digestion-dr-ali-v1-q210-transport-routes.png': '14d00df29da550816e6ef73db7fad3094dc661881bfc36966aa9ea2fba5204ef'}),
 ('q217-236',217,236,{217:'d',218:'b',219:'d',220:'a',221:'c',222:'b',223:'d',224:'d',225:'a',226:'d',227:'b',228:'a',229:'c',230:'a',231:'a',232:'c',233:'b',234:'c',235:'b',236:'d'},
  {217,224,228,231},'9e53856198c9c2dd24611cc1b1d1cf944028ab65cfe316dd921852425730dd37','ae339acb683ae2841918988e21e576fc1e93b3f2000457465746f9173e001153',
  {421:'2ddfe7d1a0ec60046cf355c6426f22af443d3267fcabb9a1bf415c429790477a',422:'2ce65627980badef90a552b0d05e967dc9511d9fd8b1c830960c1fe385a7addb'},{}),
 ('q237-251',237,251,{237:'a',238:'d',239:'c',240:'c',241:'d',242:'c',243:'b',244:'a',245:'c',246:'c',247:'a',248:'b',249:'c',250:'a',251:'a'},
  {238,241,249},'d210f997597c559c41e90570d1afbd785f19157d908f1da0c8d6b837a9119b54','d43660aa2145a101909eea1808e785b623737fe9ef4ed677ab6d735d5decec1b',
  {423:'a49e2a5cbecaee98add41cff4b21592f4361985a791c0bbf9ba3e2de8830ef2a',424:'d39fa3ac925eb7434aeeabd2b15ec7f2106133fa81df8f958c7fcafa050dd921'},{}),
]
held_all=set()
for label,first,last,keys,held,batch_digest,hold_digest,pages,figures in batches:
    l=json.loads((R/f'review-data/biology-digestion-dr-ali-v1-{label}.json').read_text())
    assert l['status']=='PARTIAL SOURCE-VERIFIED RELEASE / PRODUCTION UNVERIFIED'
    assert (l['source_pdf'],l['source_sha256'],l['source_render_manifest_git_blob_shas'])==(source,'f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd',refs)
    assert l['chapter']==chapter and l['bank_file']==name
    assert l['source_question_span']==[first,last] and l['source_pdf_pages']==list(pages)
    assert l['source_page_render_sha256']=={str(n):v for n,v in pages.items()}
    assert l['printed_key_pdf_page']==425 and l['printed_key_render_sha256']=='c7309abd7429226027f424817fd70134fb4f5ef603ab5ceb5910aaaf95fb59cf'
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
    assert sha(canon(cards))==l['batch_questions_sha256']==batch_digest
    assert [r['printed_question'] for r in l['published']]==[q['no'] for q in cards]
    for q,row in zip(cards,l['published']):
        n=q['no'];pp=q['sourcePages']
        assert q['id']==q['qKey']==row['id']==f'digestion-dr-ali-v1-q{n:03}'
        assert q['a']==row['printed_key']==ord(keys[n])-96 and q['acceptedCorrect']==[q['a']-1]
        assert q['sourcePage']==row['pdf_page']==pp[0] and pp==row['pdf_pages'] and set(pp).issubset(pages)
        assert q['source']=='dr-ali' and q['section']=='ex1b' and q['sourcePdf']==source
        assert q['c']==q['topic']==chapter and q['lockOrder'] is True
        assert q['img']==row['figure_refs'] and set(q['img']).issubset(figures)
        assert q['optionImages']==[[],[],[],[]] and q['q'] and q['s'] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==row['stem_sha256']
        assert [sha(o.encode()) for o in q['o']]==row['ordered_choices_sha256']
    for pg,digest in pages.items():
        folder='402-417' if pg<=417 else '418-425'
        image=R/f'source-pdfs/dr-ali-review/volume-1-review-{folder}/pdf-page-{pg:04}.jpg'
        if image.exists():assert sha(image.read_bytes())==digest
    held_all|=held
image=R/'source-pdfs/dr-ali-review/volume-1-review-418-425/pdf-page-0425.jpg'
if image.exists():assert sha(image.read_bytes())=='c7309abd7429226027f424817fd70134fb4f5ef603ab5ceb5910aaaf95fb59cf'
assert len(bank['questions'])==224 and len(held_all)==27
assert sorted({q['no'] for q in bank['questions']}|held_all)==list(range(1,252))
index=json.loads((R/'data/practice-bank-index.json').read_text())
assert name in index['files'] and index['chapterCounts']['Biology|Digestion and Absorption']==224
for app in ('index.html','Js/core.js'):
    text=(R/app).read_text()
    assert "'Plant Growth and Development','Digestion and Absorption','Breathing and Exchange of Gases'" in text
print('PASS Volume 1 Digestion Q1–Q251: 224 scored, 27 numbered holds; chapter numbering complete')
