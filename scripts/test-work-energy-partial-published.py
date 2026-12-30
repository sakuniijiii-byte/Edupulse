#!/usr/bin/env python3
"""Exercise II/III source/bank/crop release guard; optional HTTP served-byte check."""
import argparse,hashlib,json,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def sha(b):return hashlib.sha256(b).hexdigest()
def served(origin,path,raw):
    with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=20) as response:
        assert response.status==200 and response.read()==raw,path

def main(origin):
    data=ROOT/'data';index=json.loads((data/'practice-bank-index.json').read_text())
    manifest=json.loads((data/'pdf-work-energy-partial-chapter-manifest.json').read_text())
    audit=json.loads((data/'pdf-work-energy-partial-source-review.json').read_text())
    # This historical II/III manifest records its 29-card release; later Exercise I
    # Q1–7 is counted by a separate manifest and guard.
    assert manifest['chapter_counts']['Physics|Work, Energy and Power']==29
    ex1_exists=(data/'pdf-work-energy-ex1-first-page-chapter-manifest.json').exists()
    next_exists=(data/'pdf-work-energy-ex1-next-page-chapter-manifest.json').exists()
    kinetic_exists=(data/'pdf-work-energy-ex1-kinetic-chapter-manifest.json').exists()
    graphs_exists=(data/'pdf-work-energy-ex1-graphs-chapter-manifest.json').exists()
    graph_match_exists=(data/'pdf-work-energy-ex1-graph-match-chapter-manifest.json').exists()
    dashed_exists=(data/'pdf-work-energy-ex1-dashed-interval-chapter-manifest.json').exists()
    power_exists=(data/'pdf-work-energy-ex1-power-chapter-manifest.json').exists()
    conservative_exists=(data/'pdf-work-energy-ex1-conservative-chapter-manifest.json').exists()
    assert index['chapterCounts']['Physics|Work, Energy and Power']==int((ROOT/'data/physics-work-energy-and-power-allen-pdf-thermal-ex2z01.json').exists())+len(json.loads((ROOT/'data/physics-work-energy-and-power-pikachu.json').read_text())['questions'])+(222 if graph_match_exists else 221 if dashed_exists else 220 if power_exists else 194 if conservative_exists else 180 if graphs_exists else 170 if kinetic_exists else 163 if next_exists else 154 if ex1_exists else 147)
    assert manifest['source_sha256']==audit['source_sha256']
    source=ROOT/'source-pdfs'/audit['source_pdf']
    if source.exists():assert sha(source.read_bytes())==audit['source_sha256']
    assert manifest['total_questions']==29 and manifest['ordered_choices']==116
    assert manifest['printed_key_cells_for_published_questions']==29
    assert manifest['held_source_questions']['count']==76 and audit['held_count']==76
    assert manifest['local_preview_passed'] and audit['local_published']
    assert not manifest['production_verified'] and not audit['production_verified']
    assert len(audit['questions'])==29 and audit['browser_rendered_per_viewport']==29
    rows={r['id']:r for r in audit['questions']};assert len(rows)==29
    refs=manifest['figure_files'];assert len(refs)==manifest['figure_assignments']==5
    seen=set();used=0
    for ex,filename in zip((2,3),manifest['bank_files']):
        assert filename==f'physics-work-energy-and-power-allen-pdf-work-energy-ex{ex}.json'
        assert filename in index['files']
        raw=(data/filename).read_bytes();bank=json.loads(raw)
        if origin:served(origin,'data/'+filename,raw)
        assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Work, Energy and Power',f'ex{ex}',audit['source_pdf'])
        assert len(bank['questions'])==audit['section_counts'][f'ex{ex}_preview']
        for n,q in enumerate(bank['questions'],1):
            r=rows[q['id']];assert q['id']==q['qKey'] and q['id'] not in seen;seen.add(q['id'])
            assert q['no']==r['printed_number']==n and q['sourcePage']==r['pdf_page']
            assert q['sourcePdf']==audit['source_pdf'] and q['section']==r['exercise']==f'ex{ex}'
            assert q['a']==r['printed_key']==audit['printed_keys'][str(ex)][n-1]
            assert q['acceptedCorrect']==[q['a']-1] and len(q['o'])==4 and all(q['o'])
            assert sha(q['q'].encode())==r['stem_sha256']
            assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
            assert q['img']==([r['figure']['ref']] if r['figure'] else [])
            assert q['optionImages']==[[],[],[],[]] and q['lockOrder'] and not q['pdfReviewComplete']
            used+=len(q['img'])
    assert len(seen)==29 and used==5 and all(r['transcribed_from_print'] for r in rows.values())
    assert all(f['visually_compared_with_print'] and f['ocr_text'] for f in audit['figures'])
    for ref,digest in refs.items():
        raw=(ROOT/'images'/ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
        if origin:served(origin,'images/'+ref,raw)
    print('PASS: historical Work/Energy Exercises II/III 29 cards, 116 choices, 29 printed keys, 5 crops; 76 Exercise I held at that release'+
          ('; seven served assets byte-matched at '+origin if origin else ''))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--base-url')
    main(parser.parse_args().base_url)
