#!/usr/bin/env python3
"""Audit all published Biomolecules IDs, printed keys, bank slots and PNG hashes.

--base-url additionally byte-compares every file at a live origin. Structural
checks do not replace page-by-page source review or desktop/mobile browser QA.
"""
import argparse
import hashlib
import json
import urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data';IMAGES=ROOT/'images/pdf-figures'
SHA='d9b70c944fe54d9a345bd680f047882b3173f08f73dbe7c1ee2e5bfa14ec451a'
SOURCE='EXERCISE- BIOMOLECULES (2).pdf'
KEYS=('123122131443144231444343211133222121144221111',
      '43241131432411212324',
      '411434431322343121132144412332444')


def served(base,path):
    with urllib.request.urlopen(base.rstrip('/')+'/'+path,timeout=20) as response:
        assert response.status==200 and response.read()==(ROOT/path).read_bytes(),f'served bytes differ: {path}'


def main(base):
    ledger=json.loads((DATA/'pdf-biomolecules-source-review.json').read_text())
    m=json.loads((DATA/'pdf-biomolecules-chapter-manifest.json').read_text())
    catalog=json.loads((DATA/'practice-bank-index.json').read_text())
    assert ledger['source_sha256']==m['source_sha256']==SHA
    assert ledger['unreviewed_question_count']==0 and len(ledger['questions'])==98
    assert m['question_counts']=={'ex1':45,'ex2':20,'ex3':33}
    assert m['total_questions']==98 and m['total_figures']==10
    assert m['desktop_mobile_preview_passed'] is True
    assert catalog['chapterCounts']['Chemistry|Biomolecules']==1432
    assert set(m['bank_files'])<=set(catalog['files']) and len(catalog['files'])>=163
    ids=set();refs=set();stem=0;choice=0
    for ex,count in enumerate((45,20,33),1):
        file=f'chemistry-biomolecules-allen-pdf-biomolecules-ex{ex}.json'
        assert file==m['bank_files'][ex-1]
        bank=json.loads((DATA/file).read_text())
        assert bank['sourceId']=='allen-pdf-biomolecules'
        assert (bank['subject'],bank['chapter'],bank['sourcePdf'])==('Chemistry','Biomolecules',SOURCE)
        assert len(bank['questions'])==count and len(KEYS[ex-1])==count
        rows=[r for r in ledger['questions'] if r['id'].startswith(f'chemistry-biomolecules-ex{ex}-')]
        for n,(q,row,digit) in enumerate(zip(bank['questions'],rows,KEYS[ex-1]),1):
            id=f'chemistry-biomolecules-ex{ex}-q{n}'
            assert q['id']==q['qKey']==row['id']==id and id not in ids
            ids.add(id)
            assert q['q']==row['question_text'] and q['o']==[row['options'][k] for k in 'ABCD']
            assert q['a']==int(digit)=='ABCD'.index(row['printed_key'])+1
            assert q['acceptedCorrect']==[q['a']-1] and q['sourcePage']==row['pdf_page']
            assert q['lockOrder'] and q['section']==f'ex{ex}' and q['sourcePdf']==SOURCE
            assert len(q['optionImages'])==4 and all(text.strip() or q['optionImages'][i] for i,text in enumerate(q['o']))
            def check(group,slots):
                assert len(group)==len(slots)
                for ref,slot in zip(group,slots):
                    assert ref==f'pdf-figures/chemistry-biomolecules-ex{ex}-{slot["file"]}'
                    assert ref not in refs;refs.add(ref)
                    raw=(ROOT/'images'/ref).read_bytes()
                    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and hashlib.sha256(raw).hexdigest()==slot['sha256']
            check(q['img'],row['stem_panels']);stem+=len(q['img'])
            for i,label in enumerate('ABCD'):
                check(q['optionImages'][i],row['option_panels'].get(label,[]));choice+=len(q['optionImages'][i])
        if base:served(base,'data/'+file)
    assert len(ids)==98 and len(refs)==m['total_figures']==10
    assert stem==m['stem_panels']==2 and choice==m['option_panels']==8
    assert {p.name for p in IMAGES.glob('chemistry-biomolecules-ex*.png')}=={ref.split('/')[-1] for ref in refs}
    if base:
        for ref in sorted(refs):served(base,'images/'+ref)
        served(base,'data/practice-bank-index.json');served(base,'data/pdf-biomolecules-chapter-manifest.json')
    print('PASS Biomolecules: 98 IDs / printed keys, 3 banks, 2 stem + 8 choice diagrams; '+
        ('15 served files byte-checked' if base else 'local files checked'))

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--base-url');args=parser.parse_args()
    try:main(args.base_url)
    except Exception as exc:
        print(f'::error title=Biomolecules bank/asset verification failed::{type(exc).__name__}: {exc}',flush=True)
        raise
