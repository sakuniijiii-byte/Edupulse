#!/usr/bin/env python3
"""Guard published Ecology split, held rows and source assets; optional HTTP byte audit."""
import argparse,hashlib,json,urllib.request
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CHAPTERS={'Organisms and Populations':81,'Ecosystem':123,'Biodiversity and Conservation':89}
def sha(b):return hashlib.sha256(b).hexdigest()
def served(base,path):
    with urllib.request.urlopen(base.rstrip('/')+'/'+path,timeout=35) as response:
        assert response.status==200 and response.read()==(ROOT/path).read_bytes(),path
def main(base=None):
    data=ROOT/'data'
    manifest=json.loads((data/'pdf-ecology-biology-chapter-manifest.json').read_text())
    review=json.loads((data/'pdf-ecology-biology-source-review.json').read_text())
    routing=json.loads((data/'pdf-ecology-biology-routing-review.json').read_text())
    catalog=json.loads((data/'practice-bank-index.json').read_text())
    assert review['local_published'] and review['routing_approved'] and review['all_crops_visually_reviewed']
    assert not review['production_verified'] and not manifest['production_verified']
    assert routing['content_publication_approved'] and routing['routing_is_final']
    assert manifest['chapter_counts']=={'Biology|'+ch:count for ch,count in CHAPTERS.items()}
    # The manifest pins the independent Allen Ecology release; the live route
    # additionally includes source-reviewed Dr. Ali Organisms and Ecosystem
    # cards. Their own guards pin the cards and numbered, unscored holds.
    ali_additions={'Organisms and Populations':136,'Ecosystem':166,'Biodiversity and Conservation':71}
    # NK Sharma Masterclass banks also join these live routes (their own
    # import report pins the cards); assert their exact sizes here.
    nk_additions={}
    for ch,f in [('Organisms and Populations','biology-organisms-and-populations-nksharma.json'),
                 ('Ecosystem','biology-ecosystem-nksharma.json'),
                 ('Biodiversity and Conservation','biology-biodiversity-and-conservation-nksharma.json')]:
        bank=json.loads((data/f).read_text()); assert bank['chapter']==ch
        nk_additions[ch]=len(bank['questions'])
    assert nk_additions=={'Organisms and Populations':101,'Ecosystem':76,'Biodiversity and Conservation':96}
    # Pikachu Books (PW) banks join the same live routes.
    pk_additions={}
    for ch,f in [('Organisms and Populations','biology-organisms-and-populations-pikachu.json'),
                 ('Ecosystem','biology-ecosystem-pikachu.json'),
                 ('Biodiversity and Conservation','biology-biodiversity-and-conservation-pikachu.json')]:
        bank=json.loads((data/f).read_text()); assert bank['chapter']==ch
        pk_additions[ch]=len(bank['questions'])
    assert pk_additions=={'Organisms and Populations':620,'Ecosystem':541,'Biodiversity and Conservation':643}
    assert all(catalog['chapterCounts']['Biology|'+ch]==count+ali_additions.get(ch,0)+nk_additions.get(ch,0)+pk_additions.get(ch,0)
               for ch,count in CHAPTERS.items())
    assert manifest['source_sha256']==review['source_sha256']==routing['source_sha256']
    assert manifest['source_pdf']==review['source_pdf']==routing['source_pdf']
    assert manifest['total_source_questions']==review['question_count']==318
    assert review['independently_read_printed_key_cells']==manifest['printed_key_cells_independently_read']==318
    assert review['section_counts']==[78,125,115] and len(review['page_glyphs'])==38
    assert manifest['total_questions']==len(review['questions'])==293 and manifest['ordered_choices']==1172
    assert manifest['figure_assignments']==len(manifest['figure_files'])==18
    assert manifest['chapter_local_preview_passed'] and review['browser_preview_rendered_per_viewport']==293
    assert review['local_browser_viewports']==[1280,390]
    route_by_source={r['source_id']:r for r in routing['questions']};assert len(route_by_source)==318
    records={r['id']:r for r in review['questions']};assert len(records)==293
    held=set(manifest['held_source_ids']);assert len(held)==manifest['held_question_count']==len(review['held'])==25
    assert held=={x['source_id'] for x in review['held']}
    assert all(route_by_source[x]['draft_topic_route'].startswith('HOLD') for x in held)
    ids=set();seen_sources=set();figures=set();counts=Counter();numbers={f'ex{x}':set() for x in (1,2,3)}
    for name in manifest['bank_files']:
        assert name in catalog['files']
        bank=json.loads((data/name).read_text())
        chapter=bank['chapter'];ex=bank['exercise']
        assert chapter in CHAPTERS and ex in numbers and bank['subject']=='Biology'
        assert name.startswith('biology-'+chapter.lower().replace(' ','-')+'-allen-pdf-eco-') and name.endswith(ex+'.json')
        counts[chapter]+=len(bank['questions'])
        for q in bank['questions']:
            r=records[q['id']];source_id=f'{review["source_sha256"][:12]}-{ex}-q{q["no"]:03}'
            assert source_id in route_by_source and route_by_source[source_id]['draft_topic_route']==chapter
            assert source_id not in held and source_id not in seen_sources;seen_sources.add(source_id)
            assert q['id']==q['qKey'] and q['id'] not in ids;ids.add(q['id'])
            assert q['no']==r['printed_number'] and q['no'] not in numbers[ex];numbers[ex].add(q['no'])
            assert q['section']==r['exercise']==ex and q['c']==chapter
            assert q['sourcePdf']==review['source_pdf'] and q['sourcePage']==r['pdf_page']
            assert sha(q['q'].encode())==r['stem_sha256']
            assert len(q['o'])==4 and all(q['o']) and [sha(v.encode()) for v in q['o']]==r['ordered_choices_sha256']
            assert q['a']==r['key_from_rendered_grid'] and q['acceptedCorrect']==[q['a']-1]
            assert q['img']==[x['ref'] for x in ([r['figure']] if r['figure'] else [])] and q['optionImages']==[[],[],[],[]]
            assert q['lockOrder'] is True and q['pdfReviewComplete'] is False
            figures.update(q['img'])
        if base:served(base,'data/'+name)
    assert len(manifest['bank_files'])==9 and len(ids)==len(seen_sources)==293 and dict(counts)==CHAPTERS
    assert len(seen_sources|held)==len(route_by_source)==318
    for h in review['held']:
        assert h['source_id'] in held and h['printed_answer']==int(review['printed_key_transcription'][int(h['exercise'][-1])-1][h['printed_number']-1])
        numbers[h['exercise']].add(h['printed_number'])
    assert [len(numbers[f'ex{ex}']) for ex in (1,2,3)]==[78,125,115]
    assert figures==set(manifest['figure_files']) and len(figures)==18
    assert {x['ref']:x['sha256'] for x in review['diagrams']}==manifest['figure_files']
    for ref,digest in manifest['figure_files'].items():
        blob=(ROOT/'images'/ref).read_bytes();assert blob.startswith(b'\x89PNG\r\n\x1a\n') and sha(blob)==digest
        if base:served(base,'images/'+ref)
    if base:
        for name in ('practice-bank-index.json','pdf-ecology-biology-chapter-manifest.json','pdf-ecology-biology-source-review.json','pdf-ecology-biology-routing-review.json'):
            served(base,'data/'+name)
    print('PASS Ecology split: 293 IDs, 1172 ordered choices, 318 independently read printed keys, 25 held, 9 banks, 18 PNGs; '+
          ('31 HTTP assets byte-checked at '+base if base else 'local files checked'))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--base-url');args=p.parse_args();main(args.base_url)
