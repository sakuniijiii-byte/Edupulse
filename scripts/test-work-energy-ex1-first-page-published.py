#!/usr/bin/env python3
"""Guard Exercise I Q1–7, retained hold Q8–76, crop and optional served bytes."""
import argparse,hashlib,json,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NAME='physics-work-energy-and-power-allen-pdf-work-energy-ex1.json'
REF='pdf-figures/physics-work-energy-ex1-q007.png'
def sha(b):return hashlib.sha256(b).hexdigest()
def served(origin,path,raw):
    with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=20) as response:
        assert response.status==200 and response.read()==raw,path
def main(origin):
    data=ROOT/'data';index=json.loads((data/'practice-bank-index.json').read_text())
    manifest=json.loads((data/'pdf-work-energy-ex1-first-page-chapter-manifest.json').read_text())
    audit=json.loads((data/'pdf-work-energy-ex1-first-page-source-review.json').read_text())
    prior=json.loads((data/'pdf-work-energy-partial-chapter-manifest.json').read_text())
    assert manifest['chapter_counts']['Physics|Work, Energy and Power']==36
    later=(data/'pdf-work-energy-ex1-next-page-chapter-manifest.json').exists()
    kinetic=(data/'pdf-work-energy-ex1-kinetic-chapter-manifest.json').exists()
    graphs=(data/'pdf-work-energy-ex1-graphs-chapter-manifest.json').exists()
    graph_match=(data/'pdf-work-energy-ex1-graph-match-chapter-manifest.json').exists()
    dashed=(data/'pdf-work-energy-ex1-dashed-interval-chapter-manifest.json').exists()
    power=(data/'pdf-work-energy-ex1-power-chapter-manifest.json').exists()
    conservative=(data/'pdf-work-energy-ex1-conservative-chapter-manifest.json').exists()
    assert index['chapterCounts']['Physics|Work, Energy and Power']==int((ROOT/'data/physics-work-energy-and-power-allen-pdf-thermal-ex2z01.json').exists())+len(json.loads((ROOT/'data/physics-work-energy-and-power-pikachu.json').read_text())['questions'])+(222 if graph_match else 221 if dashed else 220 if power else 194 if conservative else 180 if graphs else 170 if kinetic else 163 if later else 154)
    assert manifest['source_sha256']==audit['source_sha256']==prior['source_sha256']
    source=ROOT/'source-pdfs'/audit['source_pdf']
    if source.exists():assert sha(source.read_bytes())==audit['source_sha256']
    assert manifest['new_questions']==7 and manifest['new_ordered_choices']==28 and manifest['printed_key_cells']==7
    assert manifest['bank_files']==[NAME] and NAME in index['files']
    assert set(manifest['previously_published_exercises'])==set(prior['bank_files'])
    assert manifest['held_source_questions']=={'exercise':'ex1','numbers':list(range(8,77)),'count':69}
    assert audit['held_numbers']==list(range(8,77)) and audit['printed_key_transcription']==[1,2,3,4,1,3,2]
    assert manifest['local_preview_passed'] and audit['local_published']
    assert not manifest['production_verified'] and not audit['production_verified']
    assert audit['browser_rendered_per_viewport']==7 and len(audit['questions'])==7
    raw=(data/NAME).read_bytes();bank=json.loads(raw)
    if origin:served(origin,'data/'+NAME,raw)
    assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Work, Energy and Power','ex1',audit['source_pdf'])
    assert len(bank['questions'])==7
    for n,(q,r) in enumerate(zip(bank['questions'],audit['questions']),1):
        assert q['id']==q['qKey']==r['id']==f'physics-work-energy-pdf-ex1-q{n:03}' and q['no']==r['printed_number']==n
        assert q['sourcePage']==r['pdf_page']==2 and q['sourcePdf']==audit['source_pdf'] and r['publisher_code']==f'WE{n:04}'
        assert q['a']==r['printed_key']==audit['printed_key_transcription'][n-1] and q['acceptedCorrect']==[q['a']-1]
        assert sha(q['q'].encode())==r['stem_sha256'] and len(q['o'])==4 and all(q['o'])
        assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
        assert q['img']==([REF] if n==7 else []) and q['optionImages']==[[],[],[],[]]
        assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
    figure=audit['figures'][0];assert figure==audit['questions'][6]['figure']
    assert manifest['figure_files']=={REF:figure['sha256']} and manifest['figure_assignments']==1
    assert figure['visually_compared_with_print'] and figure['excludes_neighbouring_options']
    raw=(ROOT/'images'/REF).read_bytes()
    assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==figure['sha256']
    if origin:served(origin,'images/'+REF,raw)
    print('PASS: historical Work/Energy Exercise I Q1–7; 28 ordered choices, seven printed keys, one crop; Q8–76 held at that release'+
          ('; bank and crop served bytes matched at '+origin if origin else ''))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--base-url')
    main(parser.parse_args().base_url)
