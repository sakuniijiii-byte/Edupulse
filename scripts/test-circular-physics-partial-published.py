#!/usr/bin/env python3
"""Verify historical Circular Motion Exercises II/III release (25 cards).

Its original manifest records the 64-question hold *at that release*. The
subsequent Exercise I release is guarded separately and brings the total to 89.
"""
import argparse,hashlib,json,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data'
def sha(b):return hashlib.sha256(b).hexdigest()
def served(origin,path,raw):
    with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=20) as response:
        assert response.status==200 and response.read()==raw,path

def main(origin):
    manifest=json.loads((DATA/'pdf-circular-physics-partial-chapter-manifest.json').read_text())
    audit=json.loads((DATA/'pdf-circular-physics-partial-source-review.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    assert manifest['source_sha256']==audit['source_sha256']
    assert manifest['chapter_counts']=={'Physics|Motion in a Plane':25}
    assert index['chapterCounts']['Physics|Motion in a Plane']>=89  # Later reviewed banks share the chapter.
    assert manifest['total_questions']==25 and manifest['ordered_choices']==100
    assert manifest['printed_key_cells_for_published_questions']==25
    assert manifest['printed_key_cells_independently_read_in_pdf']==audit['independently_read_printed_key_cells']==89
    assert manifest['held_source_questions']['exercise']==audit['held_exercise']=='ex1'
    assert manifest['held_source_questions']['count']==audit['held_count']==64
    assert audit['section_counts']=={'ex1_held':64,'ex2_preview':17,'ex3_preview':8}
    assert len(audit['page_glyphs'])==13 and len(audit['questions'])==25
    assert audit['local_published'] and manifest['local_preview_passed']
    assert not audit['production_verified'] and not manifest['production_verified']
    figures=manifest['figure_files'];assert len(figures)==4 and manifest['figure_assignments']==4
    for ref,digest in figures.items():
        file=ROOT/'images'/ref;raw=file.read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest,ref
        if origin:served(origin,'images/'+ref,raw)
    rows={r['id']:r for r in audit['questions']};assert len(rows)==25
    seen=set();placements=0
    for ex,filename in zip((2,3),manifest['bank_files']):
        assert filename==f'physics-motion-in-a-plane-allen-pdf-circular-ex{ex}.json' and filename in index['files']
        file=DATA/filename;bank=json.loads(file.read_text())
        if origin:served(origin,'data/'+filename,file.read_bytes())
        assert (bank['subject'],bank['chapter'],bank['exercise'])==('Physics','Motion in a Plane',f'ex{ex}')
        assert len(bank['questions'])==audit['section_counts'][f'ex{ex}_preview']
        for n,q in enumerate(bank['questions'],1):
            r=rows[q['id']];assert q['id']==q['qKey'] and q['id'] not in seen;seen.add(q['id'])
            assert q['no']==r['printed_number']==n and q['section']==r['exercise']==f'ex{ex}'
            assert q['sourcePdf']==audit['source_pdf'] and q['sourcePage']==r['pdf_page']
            assert q['a']==r['printed_key']==audit['printed_keys'][str(ex)][n-1]
            assert q['acceptedCorrect']==[q['a']-1] and len(q['o'])==4 and all(q['o'])
            assert sha(q['q'].encode())==r['stem_sha256']
            assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
            assert q['img']==([r['figure']['ref']] if r['figure'] else [])
            assert q['optionImages']==[[],[],[],[]] and q['lockOrder'] and not q['pdfReviewComplete']
            placements+=len(q['img'])
    assert len(seen)==25 and placements==4
    assert (DATA/'physics-motion-in-a-plane-allen-pdf-circular-ex1.json').exists()
    print('PASS: historical Exercises II/III release: 25 cards, 100 choices, 25 printed keys, 4 source crops'+
          ('; 6 served assets byte-matched at '+origin if origin else ''))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--base-url')
    main(parser.parse_args().base_url)
