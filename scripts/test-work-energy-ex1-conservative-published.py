#!/usr/bin/env python3
"""Guard Exercise I Q36–49 source keys, duplicate printed choices, ordered plots and bytes."""
from pathlib import Path
import argparse,hashlib,json,urllib.request
ROOT=Path(__file__).resolve().parents[1]
NAME='physics-work-energy-and-power-allen-pdf-work-energy-ex1z04.json'
KEYS=[4,2,1,3,4,1,2,1,3,4,3,1,2,2];HELD=[8,18]+list(range(50,77))
def sha(raw):return hashlib.sha256(raw).hexdigest()
def served(origin,path,raw):
    with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=20) as response:
        assert response.status==200 and response.read()==raw,path
def main(origin):
    data=ROOT/'data';index=json.loads((data/'practice-bank-index.json').read_text())
    manifest=json.loads((data/'pdf-work-energy-ex1-conservative-chapter-manifest.json').read_text())
    audit=json.loads((data/'pdf-work-energy-ex1-conservative-source-review.json').read_text())
    prior=json.loads((data/'pdf-work-energy-ex1-graphs-chapter-manifest.json').read_text())
    assert manifest['chapter_counts']['Physics|Work, Energy and Power']==76
    graph_match=(data/'pdf-work-energy-ex1-graph-match-chapter-manifest.json').exists()
    dashed=(data/'pdf-work-energy-ex1-dashed-interval-chapter-manifest.json').exists()
    power=(data/'pdf-work-energy-ex1-power-chapter-manifest.json').exists()
    assert index['chapterCounts']['Physics|Work, Energy and Power']==int((ROOT/'data/physics-work-energy-and-power-allen-pdf-thermal-ex2z01.json').exists())+len(json.loads((ROOT/'data/physics-work-energy-and-power-pikachu.json').read_text())['questions'])+(222 if graph_match else 221 if dashed else 220 if power else 194)
    assert manifest['source_sha256']==audit['source_sha256']==prior['source_sha256']
    source=ROOT/'source-pdfs'/audit['source_pdf']
    if source.exists():assert sha(source.read_bytes())==audit['source_sha256']
    assert manifest['new_questions']==14 and manifest['new_ordered_choices']==56 and manifest['printed_key_cells']==14
    assert manifest['bank_files']==[NAME] and NAME in index['files']
    assert set(manifest['previously_published_exercises'])==set(prior['previously_published_exercises']+prior['bank_files'])
    assert manifest['held_source_questions']=={'exercise':'ex1','numbers':HELD,'count':29}
    assert audit['held_numbers']==HELD and audit['printed_key_transcription']==KEYS
    assert manifest['local_preview_passed'] and audit['local_published'] and audit['browser_rendered_per_viewport']==14
    assert not manifest['production_verified'] and not audit['production_verified']
    raw=(data/NAME).read_bytes();bank=json.loads(raw)
    if origin:served(origin,'data/'+NAME,raw)
    assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'],bank['exerciseLabel'])==('Physics','Work, Energy and Power','ex1',audit['source_pdf'],'Exercise 1 (partial)')
    assert len(bank['questions'])==len(audit['questions'])==14
    used=[]
    for n,(q,r) in enumerate(zip(bank['questions'],audit['questions']),36):
        assert q['id']==q['qKey']==r['id']==f'physics-work-energy-pdf-ex1-q{n:03}' and q['no']==r['printed_number']==n
        assert q['sourcePage']==r['pdf_page']==(5 if n<=39 else 6) and q['sourcePdf']==audit['source_pdf']
        assert r['publisher_code']==f'WE{n-2:04}' and q['a']==r['printed_key']==KEYS[n-36]
        assert q['acceptedCorrect']==[q['a']-1] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
        assert q['img']==r['stem_figures'] and q['optionImages']==r['ordered_option_figures']
        assert len(q['img'])==(1 if n in (38,43,47) else 0) and [len(v) for v in q['optionImages']]==([1]*4 if n==41 else [0]*4)
        assert r['printed_duplicate_choices_retained']==(n==39)
        if n==39:assert q['o'][0]==q['o'][3] and q['a']==3
        assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
        used+=q['img']+[x for group in q['optionImages'] for x in group]
    refs=manifest['figure_files'];assert len(refs)==manifest['figure_assignments']==len(audit['figures'])==7
    assert len(used)==7 and set(used)==set(refs)
    for figure in audit['figures']:
        ref=figure['ref'];assert figure['pdf_page']==(5 if figure['printed_number']==38 else 6)
        assert figure['slot']==(f'option_{int(ref[-5])}' if figure['printed_number']==41 else 'stem')
        assert figure['visually_compared_with_print'] and figure['excludes_neighbouring_options']
        raw=(ROOT/'images'/ref).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==refs[ref]==figure['sha256']
        if origin:served(origin,'images/'+ref,raw)
    print('PASS: Work/Energy Exercise I Q36–49, 56 choices, 14 printed keys, 7 crops; Q8, Q18, Q50–76 held; chapter 76'+
          ('; bank and crops byte-matched at '+origin if origin else ''))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--base-url')
    main(parser.parse_args().base_url)
