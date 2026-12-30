#!/usr/bin/env python3
"""Check printed Exercise I Q9–17 ledger, hold, crops and optional served bytes."""
import argparse,hashlib,json,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NAME='physics-work-energy-and-power-allen-pdf-work-energy-ex1z01.json'
KEYS=[3,2,3,4,3,2,1,4,4]
HELD=[8]+list(range(18,77))
def sha(raw):return hashlib.sha256(raw).hexdigest()
def served(origin,path,raw):
    with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=20) as response:
        assert response.status==200 and response.read()==raw,path
def main(origin):
    data=ROOT/'data';index=json.loads((data/'practice-bank-index.json').read_text())
    manifest=json.loads((data/'pdf-work-energy-ex1-next-page-chapter-manifest.json').read_text())
    audit=json.loads((data/'pdf-work-energy-ex1-next-page-source-review.json').read_text())
    first=json.loads((data/'pdf-work-energy-ex1-first-page-chapter-manifest.json').read_text())
    older=json.loads((data/'pdf-work-energy-partial-chapter-manifest.json').read_text())
    assert manifest['chapter_counts']['Physics|Work, Energy and Power']==45
    kinetic=(data/'pdf-work-energy-ex1-kinetic-chapter-manifest.json').exists()
    graphs=(data/'pdf-work-energy-ex1-graphs-chapter-manifest.json').exists()
    graph_match=(data/'pdf-work-energy-ex1-graph-match-chapter-manifest.json').exists()
    dashed=(data/'pdf-work-energy-ex1-dashed-interval-chapter-manifest.json').exists()
    power=(data/'pdf-work-energy-ex1-power-chapter-manifest.json').exists()
    conservative=(data/'pdf-work-energy-ex1-conservative-chapter-manifest.json').exists()
    assert index['chapterCounts']['Physics|Work, Energy and Power']==int((ROOT/'data/physics-work-energy-and-power-allen-pdf-thermal-ex2z01.json').exists())+len(json.loads((ROOT/'data/physics-work-energy-and-power-pikachu.json').read_text())['questions'])+(222 if graph_match else 221 if dashed else 220 if power else 194 if conservative else 180 if graphs else 170 if kinetic else 163)
    assert manifest['source_sha256']==audit['source_sha256']==first['source_sha256']==older['source_sha256']
    source=ROOT/'source-pdfs'/audit['source_pdf']
    if source.exists():assert sha(source.read_bytes())==audit['source_sha256']
    assert manifest['new_questions']==9 and manifest['new_ordered_choices']==36 and manifest['printed_key_cells']==9
    assert manifest['bank_files']==[NAME] and NAME in index['files']
    assert set(manifest['previously_published_exercises'])==set(older['bank_files']+first['bank_files'])
    assert manifest['held_source_questions']=={'exercise':'ex1','numbers':HELD,'count':60}
    assert audit['held_numbers']==HELD and audit['printed_key_transcription']==KEYS
    assert manifest['local_preview_passed'] and audit['local_published'] and audit['browser_rendered_per_viewport']==9
    assert not manifest['production_verified'] and not audit['production_verified']
    raw=(data/NAME).read_bytes();bank=json.loads(raw)
    if origin:served(origin,'data/'+NAME,raw)
    assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Work, Energy and Power','ex1',audit['source_pdf'])
    assert len(bank['questions'])==len(audit['questions'])==9
    assert bank['exerciseLabel']==json.loads((data/first['bank_files'][0]).read_text())['exerciseLabel']=='Exercise 1 (partial)'
    refs=manifest['figure_files'];assert len(refs)==manifest['figure_assignments']==2
    used=[]
    for n,(q,r) in enumerate(zip(bank['questions'],audit['questions']),9):
        assert q['id']==q['qKey']==r['id']==f'physics-work-energy-pdf-ex1-q{n:03}' and q['no']==r['printed_number']==n
        assert q['sourcePage']==r['pdf_page']==(2 if n==9 else 3) and q['sourcePdf']==audit['source_pdf']
        assert r['publisher_code']==f'WE{n:04}' and q['a']==r['printed_key']==KEYS[n-9]
        assert q['acceptedCorrect']==[q['a']-1] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==r['stem_sha256']
        assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
        assert q['img']==([r['figure']['ref']] if r['figure'] else []) and q['optionImages']==[[],[],[],[]]
        assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print'];used+=q['img']
    assert len(used)==2 and set(used)==set(refs)
    for figure in audit['figures']:
        ref=figure['ref'];assert figure['pdf_page']==3 and figure['slot']=='stem'
        assert figure['visually_compared_with_print'] and figure['excludes_neighbouring_options']
        raw=(ROOT/'images'/ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==refs[ref]==figure['sha256']
        if origin:served(origin,'images/'+ref,raw)
    print('PASS: historical Work/Energy Exercise I Q9–17, 36 ordered choices, nine printed keys, two crops; Q8 and Q18–76 held at that release'+
          ('; bank and two crops byte-matched at '+origin if origin else ''))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--base-url')
    main(parser.parse_args().base_url)
