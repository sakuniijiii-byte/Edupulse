#!/usr/bin/env python3
"""Guard Exercise I Q19–25, printed keys and hold; optional served-byte check."""
import argparse,hashlib,json,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NAME='physics-work-energy-and-power-allen-pdf-work-energy-ex1z02.json'
KEYS=[2,1,3,4,1,2,1];HELD=[8,18]+list(range(26,77))
CODES={19:'WE0086',20:'WE0018',21:'WE0019',22:'WE0020',23:'WE0021',24:'WE0022',25:'WE0023'}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def served(origin,path,raw):
    with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=20) as response:
        assert response.status==200 and response.read()==raw,path
def main(origin):
    data=ROOT/'data';index=json.loads((data/'practice-bank-index.json').read_text())
    manifest=json.loads((data/'pdf-work-energy-ex1-kinetic-chapter-manifest.json').read_text())
    audit=json.loads((data/'pdf-work-energy-ex1-kinetic-source-review.json').read_text())
    prior=json.loads((data/'pdf-work-energy-ex1-next-page-chapter-manifest.json').read_text())
    assert manifest['chapter_counts']['Physics|Work, Energy and Power']==52
    graphs=(data/'pdf-work-energy-ex1-graphs-chapter-manifest.json').exists()
    graph_match=(data/'pdf-work-energy-ex1-graph-match-chapter-manifest.json').exists()
    dashed=(data/'pdf-work-energy-ex1-dashed-interval-chapter-manifest.json').exists()
    power=(data/'pdf-work-energy-ex1-power-chapter-manifest.json').exists()
    conservative=(data/'pdf-work-energy-ex1-conservative-chapter-manifest.json').exists()
    assert index['chapterCounts']['Physics|Work, Energy and Power']==int((ROOT/'data/physics-work-energy-and-power-allen-pdf-thermal-ex2z01.json').exists())+len(json.loads((ROOT/'data/physics-work-energy-and-power-pikachu.json').read_text())['questions'])+(222 if graph_match else 221 if dashed else 220 if power else 194 if conservative else 180 if graphs else 170)
    assert manifest['source_sha256']==audit['source_sha256']==prior['source_sha256']
    source=ROOT/'source-pdfs'/audit['source_pdf']
    if source.exists():assert sha(source.read_bytes())==audit['source_sha256']
    assert manifest['new_questions']==7 and manifest['new_ordered_choices']==28 and manifest['printed_key_cells']==7
    assert manifest['bank_files']==[NAME] and NAME in index['files']
    assert set(manifest['previously_published_exercises'])==set(prior['previously_published_exercises']+prior['bank_files'])
    assert manifest['held_source_questions']=={'exercise':'ex1','numbers':HELD,'count':53}
    assert audit['held_numbers']==HELD and audit['printed_key_transcription']==KEYS
    assert manifest['local_preview_passed'] and audit['local_published'] and audit['browser_rendered_per_viewport']==7
    assert not manifest['production_verified'] and not audit['production_verified']
    assert manifest['figure_files']=={} and manifest['figure_assignments']==0 and audit['figures']==[]
    raw=(data/NAME).read_bytes();bank=json.loads(raw)
    if origin:served(origin,'data/'+NAME,raw)
    assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'],bank['exerciseLabel'])==('Physics','Work, Energy and Power','ex1',audit['source_pdf'],'Exercise 1 (partial)')
    assert len(bank['questions'])==len(audit['questions'])==7
    for n,(q,r) in enumerate(zip(bank['questions'],audit['questions']),19):
        assert q['id']==q['qKey']==r['id']==f'physics-work-energy-pdf-ex1-q{n:03}' and q['no']==r['printed_number']==n
        assert q['sourcePage']==r['pdf_page']==(3 if n==19 else 4) and q['sourcePdf']==audit['source_pdf']
        assert r['publisher_code']==CODES[n] and q['a']==r['printed_key']==KEYS[n-19]
        assert q['acceptedCorrect']==[q['a']-1] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
        assert q['img']==[] and q['optionImages']==[[],[],[],[]] and r['figure'] is None
        assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
    print('PASS: Work/Energy Exercise I Q19–25, 28 choices, seven printed keys, no figures; Q8, Q18 and Q26–76 held; chapter 52'+
          ('; bank bytes matched at '+origin if origin else ''))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--base-url')
    main(parser.parse_args().base_url)
