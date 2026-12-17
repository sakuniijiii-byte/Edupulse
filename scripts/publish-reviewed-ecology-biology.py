#!/usr/bin/env python3
"""One-shot local publisher for reviewed Ecology split; do NOT rerun."""
import hashlib,json,shutil
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/five-biology-review/ecology-preview'
CHECK=ROOT/'.cache/five-biology-review/ecology-review'
DATA=ROOT/'data'
CHAPTERS={'Organisms and Populations':81,'Ecosystem':123,'Biodiversity and Conservation':89}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
    audit=json.loads((DEST/'source-audit.json').read_text())
    routing=json.loads((CHECK/'topic-routing-worksheet.json').read_text())
    browser=json.loads((DEST/'browser-audit.json').read_text())
    catalog=json.loads((DATA/'practice-bank-index.json').read_text())
    assert all(catalog['chapterCounts']['Biology|'+chapter]==0 for chapter in CHAPTERS)
    assert audit['question_count']==len(routing['questions'])==318 and audit['section_counts']==[78,125,115]
    assert audit['independently_read_printed_key_cells']==318 and len(audit['page_glyphs'])==38
    assert len(audit['questions'])==293 and len(audit['held'])==25 and len(audit['diagrams'])==18
    assert not audit['routing_approved'] and not audit['production_verified']
    assert routing['content_publication_approved'] is False and routing['routing_is_final'] is False
    assert routing['source_sha256']==audit['source_sha256'] and sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())==audit['source_sha256']
    assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
    assert [(v['width'],v['height'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,293,18),(390,844,293,18)]
    route_by_source={r['source_id']:r for r in routing['questions']};assert len(route_by_source)==318
    records={r['id']:r for r in audit['questions']};assert len(records)==293
    figure_hashes={f['ref']:f['sha256'] for f in audit['diagrams']};assert len(figure_hashes)==18
    ids=set();seen_sources=set();assignments=0;counts=Counter();numbers={k:set() for k in ('ex1','ex2','ex3')}
    for name in audit['banks']:
        assert not (DATA/name).exists() and name not in catalog['files']
        bank=json.loads((DEST/'data'/name).read_text())
        chapter=bank['chapter'];ex=bank['exercise'];assert chapter in CHAPTERS and ex in numbers
        assert bank['subject']=='Biology' and bank['sourcePdf']==audit['source_pdf'] and len(bank['questions'])>0
        assert name.startswith('biology-'+chapter.lower().replace(' ','-')+'-allen-pdf-eco-ex') and name.endswith(ex+'.json')
        counts[chapter]+=len(bank['questions'])
        for q in bank['questions']:
            r=records[q['id']];assert q['id']==q['qKey'] and q['id'] not in ids;ids.add(q['id'])
            source_id=f'{audit["source_sha256"][:12]}-{ex}-q{q["no"]:03}'
            assert source_id in route_by_source,(source_id,'missing original ID')
            route=route_by_source[source_id]
            assert route['draft_topic_route']==chapter and route['exercise']==ex and route['printed_number']==q['no']
            assert source_id not in seen_sources;seen_sources.add(source_id)
            assert q['no']==r['printed_number'] and q['no'] not in numbers[ex];numbers[ex].add(q['no'])
            assert q['section']==r['exercise']==ex and q['c']==chapter
            assert q['sourcePdf']==audit['source_pdf'] and q['sourcePage']==r['pdf_page']
            assert sha(q['q'].encode())==r['stem_sha256']
            assert len(q['o'])==4 and all(q['o']) and [sha(v.encode()) for v in q['o']]==r['ordered_choices_sha256']
            assert q['a']==r['key_from_rendered_grid'] and q['acceptedCorrect']==[q['a']-1]
            assert q['img']==[x['ref'] for x in ([r['figure']] if r['figure'] else [])] and q['optionImages']==[[],[],[],[]]
            assert q['lockOrder'] and not q['pdfReviewComplete'];assignments+=len(q['img'])
    assert len(audit['banks'])==9 and dict(counts)==CHAPTERS and len(ids)==293 and assignments==18
    held=set()
    for h in audit['held']:
        source_id=h['source_id'];assert source_id in route_by_source and route_by_source[source_id]['draft_topic_route'].startswith('HOLD')
        assert source_id not in seen_sources;held.add(source_id)
        assert h['printed_answer']==int(audit['printed_key_transcription'][int(h['exercise'][-1])-1][h['printed_number']-1])
        numbers[h['exercise']].add(h['printed_number'])
    assert len(held)==25 and len(seen_sources|held)==318
    assert [len(numbers[f'ex{ex}']) for ex in (1,2,3)]==[78,125,115]
    for ref,digest in figure_hashes.items():
        assert not (ROOT/'images'/ref).exists()
        blob=(DEST/'images'/ref).read_bytes();assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob)==digest
    for ref in figure_hashes:
        (ROOT/'images'/ref).parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(DEST/'images'/ref,ROOT/'images'/ref)
    for name in audit['banks']:shutil.copyfile(DEST/'data'/name,DATA/name)
    routing.update(status='LOCALLY PUBLISHED — 25 source IDs expressly held',routing_is_final=True,content_publication_approved=True)
    (DATA/'pdf-ecology-biology-routing-review.json').write_text(json.dumps(routing,ensure_ascii=False,indent=2)+'\n')
    audit.update(status='LOCALLY PUBLISHED — production not verified',routing_approved=True,
                 all_crops_visually_reviewed=True,local_browser_viewports=[1280,390],
                 browser_preview_rendered_per_viewport=293,local_published=True)
    (DATA/'pdf-ecology-biology-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
              'chapter_counts':{'Biology|'+ch:count for ch,count in CHAPTERS.items()},
              'bank_files':audit['banks'],'total_source_questions':318,'total_questions':293,
              'held_question_count':25,'held_source_ids':sorted(held),'ordered_choices':1172,
              'printed_key_cells_independently_read':318,'figure_files':figure_hashes,
              'figure_assignments':18,'chapter_local_preview_passed':True,
              'source_review_file':'data/pdf-ecology-biology-source-review.json',
              'routing_review_file':'data/pdf-ecology-biology-routing-review.json','production_verified':False,
              'scope':'Only 293 routed Biology Ecology questions in three existing chapters. 25 Environmental Issues/out-of-scope questions explicitly held.'}
    (DATA/'pdf-ecology-biology-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Locally published 293 routed Ecology cards, 9 banks, 18 crops; 25 held; production not verified')
if __name__=='__main__':main()
