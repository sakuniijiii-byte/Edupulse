#!/usr/bin/env python3
"""Combine three reviewed, UNPUBLISHED Practice overlays without touching public files."""
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/practical-combined-preview'
SLUG='chemistry-principles-related-to-practical-chemistry'
CHAPTER='Chemistry|Principles Related to Practical Chemistry'
SECTIONS=(('physical','crp',47,5),('inorganic','cpi',90,5),('organic','cro',55,25))

def main():
    report=json.loads((ROOT/'data/pdf-practical-chemistry-intake.json').read_text())
    assert report['independently_source_reviewed']==192 and report['unreviewed']==report['published']==0
    index=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    assert index['chapterCounts'][CHAPTER]==0
    manifest=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
    assert SLUG not in manifest['chapters']
    (DEST/'data').mkdir(parents=True,exist_ok=True)
    (DEST/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
    chapters=[];banks=[];figures=set();ids=set()
    for name,prefix,count,panel_count in SECTIONS:
        src=ROOT/f'.cache/practical-{name}-preview'
        bank_name=f'chemistry-practical-chemistry-allen-pdf-practical-{name}-ex1.json'
        data=(src/'data'/bank_name).read_bytes();bank=json.loads(data)
        assert len(bank['questions'])==count
        assert [q['id'] for q in bank['questions']]==[
            f'chemistry-practical-chemistry-{prefix}-q{n}' for n in range(1,count+1)]
        assert all(q['pdfReviewComplete'] is False for q in bank['questions'])
        for q in bank['questions']:
            assert q['id'] not in ids;ids.add(q['id'])
            for ref in q['img']+[r for refs in q['optionImages'] for r in refs]:
                raw=(src/'images'/ref).read_bytes()
                target=DEST/'images'/ref
                if target.exists():assert hashlib.sha256(target.read_bytes()).digest()==hashlib.sha256(raw).digest()
                else:target.write_bytes(raw)
                figures.add(ref)
        (DEST/'data'/bank_name).write_bytes(data)
        index['files'].append(bank_name)
        banks.append(bank_name)
        chapters.append({'file':bank_name,'source':bank['sourceId'],'ex':'ex1',
                         'count':count,'pdf':bank['sourcePdf'],'figures':panel_count})
    assert len(ids)==192 and len(figures)==35
    index['files'].sort();index['chapterCounts'][CHAPTER]=192
    (DEST/'data/practice-bank-index.json').write_text(json.dumps(index,ensure_ascii=False,indent=2)+'\n')
    manifest['chapters'][SLUG]=chapters
    (DEST/'data/pdf-site-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Unpublished combined overlay: 192 reviewed questions / 35 unique panels; public count 0')
if __name__=='__main__':main()
