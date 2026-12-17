#!/usr/bin/env python3
"""One-shot correction to three topic placements after local Ecology release.

Does not rerun the chapter publisher or change the 293 questions' text, keys,
figures, or 25 held decisions. Requires a freshly reviewed three-topic overlay.
"""
import json,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data';OVER=ROOT/'.cache/five-biology-review/ecology-preview'
REV=ROOT/'.cache/five-biology-review/ecology-review'
CHAPTERS={'Organisms and Populations':81,'Ecosystem':123,'Biodiversity and Conservation':89}
CHANGES={('ex2',122):('Biodiversity and Conservation','Organisms and Populations'),
         ('ex3',36):('Biodiversity and Conservation','Organisms and Populations'),
         ('ex3',53):('Biodiversity and Conservation','Ecosystem')}
def main():
    manifest=json.loads((DATA/'pdf-ecology-biology-chapter-manifest.json').read_text())
    before=json.loads((DATA/'pdf-ecology-biology-source-review.json').read_text())
    after=json.loads((OVER/'source-audit.json').read_text())
    routing=json.loads((REV/'topic-routing-worksheet.json').read_text())
    browser=json.loads((OVER/'browser-audit.json').read_text())
    assert manifest['chapter_counts']=={'Biology|Organisms and Populations':79,'Biology|Ecosystem':122,'Biology|Biodiversity and Conservation':92}
    assert browser['errors']==[] and [v['rendered'] for v in browser['viewports']]==[293,293]
    assert manifest['held_source_ids']==sorted(x['source_id'] for x in after['held'])
    assert manifest['source_sha256']==after['source_sha256']==before['source_sha256']==routing['source_sha256']
    assert manifest['figure_files']=={x['ref']:x['sha256'] for x in after['diagrams']}
    def questions(where,names):
        out={}
        for name in names:
            for q in json.loads((where/name).read_text())['questions']:
                assert q['id'] not in out;out[q['id']]=q
        return out
    old=questions(DATA,manifest['bank_files']);new=questions(OVER/'data',after['banks'])
    assert set(old)==set(new) and len(new)==293
    changed={}
    for id,q in new.items():
        prev=old[id];ex=q['section'];n=q['no']
        assert {k:v for k,v in q.items() if k!='c'}=={k:v for k,v in prev.items() if k!='c'},id
        if q['c']!=prev['c']:
            changed[(ex,n)]=(prev['c'],q['c'])
    assert changed==CHANGES,changed
    assert set(manifest['bank_files'])==set(after['banks']) and len(after['diagrams'])==18
    # Confirm ledger differs only in the corresponding chapter-route fields.
    oldrecords={r['id']:r for r in before['questions']};newrecords={r['id']:r for r in after['questions']}
    assert set(oldrecords)==set(newrecords)==set(old)
    for id,newrecord in newrecords.items():
        oldrecord=oldrecords[id]
        assert {k:v for k,v in newrecord.items() if k!='draft_topic_route'}=={k:v for k,v in oldrecord.items() if k!='draft_topic_route'}
        assert (oldrecord['draft_topic_route']!=newrecord['draft_topic_route'])==((newrecord['exercise'],newrecord['printed_number']) in CHANGES)
    for name in after['banks']:shutil.copyfile(OVER/'data'/name,DATA/name)
    routing.update(status='LOCALLY PUBLISHED — 25 source IDs expressly held',routing_is_final=True,content_publication_approved=True)
    (DATA/'pdf-ecology-biology-routing-review.json').write_text(json.dumps(routing,ensure_ascii=False,indent=2)+'\n')
    after.update(status='LOCALLY PUBLISHED — production not verified',routing_approved=True,
                 all_crops_visually_reviewed=True,local_browser_viewports=[1280,390],
                 browser_preview_rendered_per_viewport=293,local_published=True,
                 content_route_reconciliation=[{'exercise':ex,'printed_number':n,'from':frm,'to':to} for (ex,n),(frm,to) in sorted(changed.items())])
    (DATA/'pdf-ecology-biology-source-review.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
    manifest['chapter_counts']={'Biology|'+name:count for name,count in CHAPTERS.items()}
    manifest['route_reconciled_after_local_preview']=after['content_route_reconciliation']
    (DATA/'pdf-ecology-biology-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('One-shot Ecology route correction: ex2 Q122 and ex3 Q36 → Organisms; ex3 Q53 → Ecosystem; keys, choices, figures and holds unchanged')
if __name__=='__main__':main()
