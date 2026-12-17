#!/usr/bin/env python3
"""Build a separate, unpublished Hydrocarbons Practice preview from the reviewed ledger.

Use the original PDF to regenerate the source ledger first. Only .cache is
written; this does NOT modify the public Practice manifest or existing banks.
"""
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
LEDGER=ROOT/'data/pdf-hydrocarbons-source-review.json'
REVIEWS=ROOT/'.cache/pdf-reviews/chemistry-hydrocarbons'
PREVIEW=ROOT/'.cache/hydrocarbons-preview'
SOURCE=ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf'
SHA='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
SLUG='chemistry-hydrocarbons'
SOURCE_ID='allen-pdf-hydrocarbons'
COUNTS=(71,47,33)


def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SHA
    report=json.loads(LEDGER.read_text())
    assert report['source_sha256']==SHA
    assert report['unreviewed_question_count']==0 and len(report['questions'])==151
    data=PREVIEW/'data';assets=PREVIEW/'images/pdf-figures'
    data.mkdir(parents=True,exist_ok=True);assets.mkdir(parents=True,exist_ok=True)
    manifest=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
    assert SLUG not in manifest['chapters'], 'already published: do not preview over an existing bank'
    manifest['chapters'][SLUG]=[]
    catalog=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    assert catalog['chapterCounts']['Chemistry|Hydrocarbons']==0
    assert len(catalog['files'])==157
    figures=set()
    for exercise,expected in enumerate(COUNTS,1):
        rows=[q for q in report['questions'] if q['id'].startswith(f'{SLUG}-ex{exercise}-')]
        assert len(rows)==expected
        assert [q['id'] for q in rows]==[f'{SLUG}-ex{exercise}-q{i}' for i in range(1,expected+1)]
        questions=[]
        for number,row in enumerate(rows,1):
            assert row['source_sha256']==SHA and row['printed_key'] in 'ABCD'
            assert row['pdf_page']==row['printed_page']-134
            assert row['question_text'].strip() and set(row['options'])==set('ABCD')
            def figure(panel):
                name=f'{SLUG}-ex{exercise}-{panel["file"]}'
                assert name not in figures
                raw=(REVIEWS/f'ex{exercise}-page{row["pdf_page"]}'/panel['file']).read_bytes()
                assert hashlib.sha256(raw).hexdigest()==panel['sha256']
                (assets/name).write_bytes(raw)
                figures.add(name)
                return 'pdf-figures/'+name
            stem=[figure(panel) for panel in row['stem_panels']]
            choices=[[figure(panel) for panel in row['option_panels'].get(label,[])] for label in 'ABCD']
            assert all(text.strip() or choices[i] for i,text in enumerate(row['options'].values()))
            questions.append({
                'id':row['id'],'qKey':row['id'],'no':number,
                'q':row['question_text'],'o':[row['options'][label] for label in 'ABCD'],
                'a':'ABCD'.index(row['printed_key'])+1,
                'acceptedCorrect':['ABCD'.index(row['printed_key'])],
                'c':'Hydrocarbons','source':SOURCE_ID,'section':f'ex{exercise}',
                'sourcePdf':SOURCE.name,'sourcePage':row['pdf_page'],
                'lockOrder':True,'img':stem,'optionImages':choices,
                'note':f'Exercise {exercise} · Q{number} · p.{row["pdf_page"]}',
                'pdfReviewComplete':False,
            })
        file=f'{SLUG}-{SOURCE_ID}-ex{exercise}.json'
        bank={'sourceId':SOURCE_ID,'sourceLabel':'ALLEN PDF · Hydrocarbons',
              'exercise':f'ex{exercise}','exerciseLabel':f'Exercise {exercise}',
              'chapter':'Hydrocarbons','subject':'Chemistry',
              'sourcePdf':SOURCE.name,'questions':questions}
        (data/file).write_text(json.dumps(bank,ensure_ascii=False,separators=(',',':'))+'\n')
        catalog['files'].append(file)
        manifest['chapters'][SLUG].append({'file':file,'source':SOURCE_ID,'ex':f'ex{exercise}',
                                            'count':expected,'pdf':SOURCE.name,
                                            'figures':sum(len(q['img'])+sum(map(len,q['optionImages'])) for q in questions)})
    assert len(figures)==236
    catalog['files'].sort()
    catalog['chapterCounts']['Chemistry|Hydrocarbons']=151
    (data/'pdf-site-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    (data/'practice-bank-index.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n')
    print(f'Unpublished Practice preview prepared: {sum(COUNTS)} questions, {len(figures)} source-checked panels, {PREVIEW}')

if __name__=='__main__':main()
