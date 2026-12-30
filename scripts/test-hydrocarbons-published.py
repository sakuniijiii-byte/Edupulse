#!/usr/bin/env python3
"""Independently audit published Hydrocarbons banks/PNG mappings and catalog.

Use --base-url to also byte-check every served bank and PNG from a local or
production origin. The source ledger captures printed keys and crop SHA-256s;
this test cannot substitute for the separate desktop/mobile visual preview.
"""
import argparse
import hashlib
import json
import urllib.request
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'
IMAGES=ROOT/'images/pdf-figures'
SOURCE='EXERCISE - HYDROCARBON.pdf'
SHA='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'


def served(base,path):
    with urllib.request.urlopen(base.rstrip('/')+'/'+path,timeout=20) as response:
        assert response.status==200
        assert response.read()==(ROOT/path).read_bytes(),f'served bytes differ: {path}'


def main(base):
    ledger=json.loads((DATA/'pdf-hydrocarbons-source-review.json').read_text())
    m=json.loads((DATA/'pdf-hydrocarbons-chapter-manifest.json').read_text())
    catalog=json.loads((DATA/'practice-bank-index.json').read_text())
    assert ledger['source_sha256']==m['source_sha256']==SHA
    assert ledger['unreviewed_question_count']==0 and len(ledger['questions'])==151
    assert m['question_counts']=={'ex1':71,'ex2':47,'ex3':33}
    assert m['total_questions']==151 and m['total_figures']==236
    assert m['desktop_mobile_preview_passed'] is True
    assert catalog['chapterCounts']['Chemistry|Hydrocarbons']==1827
    assert set(m['bank_files'])<=set(catalog['files']) and len(catalog['files'])>=163
    seen=set();refs=set();panels=0;stem_panels=0;option_panels=0
    for ex,count in enumerate((71,47,33),1):
        file=f'chemistry-hydrocarbons-allen-pdf-hydrocarbons-ex{ex}.json'
        assert file==m['bank_files'][ex-1]
        b=json.loads((DATA/file).read_text());assert b['sourceId']=='allen-pdf-hydrocarbons'
        assert (b['subject'],b['chapter'],b['sourcePdf'])==('Chemistry','Hydrocarbons',SOURCE)
        assert len(b['questions'])==count
        for n,q in enumerate(b['questions'],1):
            id=f'chemistry-hydrocarbons-ex{ex}-q{n}';assert q['id']==q['qKey']==id and id not in seen;seen.add(id)
            source=next(x for x in ledger['questions'] if x['id']==id)
            assert q['q']==source['question_text'] and q['o']==[source['options'][k] for k in 'ABCD']
            assert q['a']=='ABCD'.index(source['printed_key'])+1
            assert q['acceptedCorrect']==[q['a']-1] and q['sourcePage']==source['pdf_page']
            assert q['lockOrder'] and q['section']==f'ex{ex}' and q['sourcePdf']==SOURCE
            assert len(q['optionImages'])==4 and all(text.strip() or q['optionImages'][i] for i,text in enumerate(q['o']))
            def check(group,slots):
                nonlocal panels
                assert len(group)==len(slots)
                for ref,slot in zip(group,slots):
                    assert ref==f'pdf-figures/chemistry-hydrocarbons-ex{ex}-{slot["file"]}'
                    assert ref not in refs;refs.add(ref)
                    raw=(ROOT/'images'/ref).read_bytes()
                    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and hashlib.sha256(raw).hexdigest()==slot['sha256']
                    panels+=1
            check(q['img'],source['stem_panels']);stem_panels+=len(q['img'])
            for idx,label in enumerate('ABCD'):
                check(q['optionImages'][idx],source['option_panels'].get(label,[]))
                option_panels+=len(q['optionImages'][idx])
        if base:served(base,'data/'+file)
    assert len(seen)==151 and len(refs)==panels==236
    assert stem_panels==m['stem_panels'] and option_panels==m['option_panels']
    assert {p.name for p in IMAGES.glob('chemistry-hydrocarbons-ex*.png')}=={ref.split('/')[-1] for ref in refs}
    if base:
        for ref in sorted(refs):served(base,'images/'+ref)
        served(base,'data/practice-bank-index.json')
        served(base,'data/pdf-hydrocarbons-chapter-manifest.json')
    print(f'PASS Hydrocarbons: 151 IDs and printed keys, 3 banks, {stem_panels} stem + {option_panels} choice diagrams; '+
          ('241 served files byte-checked' if base else 'local files checked'))

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--base-url');args=parser.parse_args()
    try:
        main(args.base_url)
    except Exception as exc:
        # GitHub's artifact/log CDN may be unavailable to the caller; surface
        # the precise failing asset or assertion directly as a check annotation.
        print(f'::error title=Hydrocarbons bank/asset verification failed::{type(exc).__name__}: {exc}',flush=True)
        raise
