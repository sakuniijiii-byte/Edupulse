#!/usr/bin/env python3
"""Prepare a separate unpublished Biomolecules Practice overlay from source reviews.

Does not modify public banks, catalog or legacy manifest. Always inspect the
running desktop/mobile chapter before invoking the separate gated publisher.
"""
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE- BIOMOLECULES (2).pdf'
SHA='d9b70c944fe54d9a345bd680f047882b3173f08f73dbe7c1ee2e5bfa14ec451a'
LEDGER=ROOT/'data/pdf-biomolecules-source-review.json'
PANELS=ROOT/'.cache/pdf-reviews/chemistry-biomolecules'
PREVIEW=ROOT/'.cache/biomolecules-preview'
SLUG='chemistry-biomolecules'
SOURCE_ID='allen-pdf-biomolecules'
COUNTS=(45,20,33)


def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SHA
    report=json.loads(LEDGER.read_text())
    assert report['source_sha256']==SHA and len(report['questions'])==98
    assert report['unreviewed_question_count']==0 and report['reviewed_panels']==10
    data=PREVIEW/'data';assets=PREVIEW/'images/pdf-figures'
    data.mkdir(parents=True,exist_ok=True);assets.mkdir(parents=True,exist_ok=True)
    manifest=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
    assert SLUG not in manifest['chapters']
    manifest['chapters'][SLUG]=[]
    catalog=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    count=catalog['chapterCounts']['Chemistry|Biomolecules']
    assert (count,len(catalog['files'])) in ((0,160),(98,163)), 'unexpected catalog state'
    # A source correction can be re-previewed before replacing a *local* bank.
    # In this state the overlay still takes precedence over published files.
    figures=set()
    for ex,expected in enumerate(COUNTS,1):
        rows=[r for r in report['questions'] if r['id'].startswith(f'{SLUG}-ex{ex}-')]
        assert [r['id'] for r in rows]==[f'{SLUG}-ex{ex}-q{i}' for i in range(1,expected+1)]
        questions=[]
        for n,row in enumerate(rows,1):
            assert row['printed_key'] in 'ABCD' and row['source_sha256']==SHA
            assert row['pdf_page']==row['printed_page']-179
            assert row['question_text'].strip() and set(row['options'])==set('ABCD')
            def figure(panel):
                name=f'{SLUG}-ex{ex}-{panel["file"]}'
                assert name not in figures
                raw=(PANELS/panel['file']).read_bytes()
                assert hashlib.sha256(raw).hexdigest()==panel['sha256']
                (assets/name).write_bytes(raw)
                figures.add(name)
                return 'pdf-figures/'+name
            stems=[figure(panel) for panel in row['stem_panels']]
            choices=[[figure(panel) for panel in row['option_panels'].get(label,[])] for label in 'ABCD']
            assert all(row['options'][label].strip() or choices[i] for i,label in enumerate('ABCD'))
            questions.append({'id':row['id'],'qKey':row['id'],'no':n,
                'q':row['question_text'],'o':[row['options'][label] for label in 'ABCD'],
                'a':'ABCD'.index(row['printed_key'])+1,
                'acceptedCorrect':['ABCD'.index(row['printed_key'])],
                'c':'Biomolecules','source':SOURCE_ID,'section':f'ex{ex}',
                'sourcePdf':SOURCE.name,'sourcePage':row['pdf_page'],
                'lockOrder':True,'img':stems,'optionImages':choices,
                'note':f'Exercise {ex} · Q{n} · p.{row["pdf_page"]}',
                'pdfReviewComplete':False})
        name=f'{SLUG}-{SOURCE_ID}-ex{ex}.json'
        bank={'sourceId':SOURCE_ID,'sourceLabel':'ALLEN PDF · Biomolecules',
            'exercise':f'ex{ex}','exerciseLabel':f'Exercise {ex}',
            'chapter':'Biomolecules','subject':'Chemistry',
            'sourcePdf':SOURCE.name,'questions':questions}
        (data/name).write_text(json.dumps(bank,ensure_ascii=False,separators=(',',':'))+'\n')
        if count==0:catalog['files'].append(name)
        else:assert name in catalog['files']
        manifest['chapters'][SLUG].append({'file':name,'source':SOURCE_ID,'ex':f'ex{ex}',
            'count':expected,'pdf':SOURCE.name,
            'figures':sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)})
    assert len(figures)==10
    catalog['files'].sort();catalog['chapterCounts']['Chemistry|Biomolecules']=98
    (data/'pdf-site-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    (data/'practice-bank-index.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n')
    print(f'Unpublished Biomolecules overlay: {sum(COUNTS)} questions, {len(figures)} reviewed panels, {PREVIEW}')

if __name__=='__main__':main()
