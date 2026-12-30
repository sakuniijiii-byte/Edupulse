#!/usr/bin/env python3
"""Guard 26 published-local Exercise I cards, printed keys and four diagrams."""
from pathlib import Path
import argparse,hashlib,json,urllib.request
ROOT=Path(__file__).resolve().parents[1]
NAME='physics-work-energy-and-power-allen-pdf-work-energy-ex1z05.json'
KEYS={50:1,51:4,53:2,54:3,55:2,56:4,57:4,58:3,59:2,60:4,61:1,62:1,63:1,64:1,65:1,66:2,67:3,68:4,69:2,70:3,71:3,72:1,73:3,74:1,75:1,76:2};HELD=[8,18,52]
def sha(raw):return hashlib.sha256(raw).hexdigest()
def served(origin,path,raw):
    with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=20) as response:
        assert response.status==200 and response.read()==raw,path
def page(n):return 7 if n<=59 else 8 if n<=73 else 9
def code(n):return 'WE0082' if n==76 else f'WE{n-2:04}'
def main(origin):
    data=ROOT/'data';index=json.loads((data/'practice-bank-index.json').read_text())
    manifest=json.loads((data/'pdf-work-energy-ex1-power-chapter-manifest.json').read_text())
    audit=json.loads((data/'pdf-work-energy-ex1-power-source-review.json').read_text())
    prior=json.loads((data/'pdf-work-energy-ex1-conservative-chapter-manifest.json').read_text())
    assert manifest['chapter_counts']['Physics|Work, Energy and Power']==102
    graph_match=(data/'pdf-work-energy-ex1-graph-match-chapter-manifest.json').exists()
    dashed=(data/'pdf-work-energy-ex1-dashed-interval-chapter-manifest.json').exists()
    assert index['chapterCounts']['Physics|Work, Energy and Power']==int((ROOT/'data/physics-work-energy-and-power-allen-pdf-thermal-ex2z01.json').exists())+len(json.loads((ROOT/'data/physics-work-energy-and-power-pikachu.json').read_text())['questions'])+(222 if graph_match else 221 if dashed else 220)
    assert manifest['source_sha256']==audit['source_sha256']==prior['source_sha256']
    source=ROOT/'source-pdfs'/audit['source_pdf']
    if source.exists():assert sha(source.read_bytes())==audit['source_sha256']
    assert manifest['new_questions']==26 and manifest['new_ordered_choices']==104 and manifest['printed_key_cells']==26
    assert manifest['bank_files']==[NAME] and NAME in index['files']
    assert set(manifest['previously_published_exercises'])==set(prior['previously_published_exercises']+prior['bank_files'])
    assert manifest['held_source_questions']=={'exercise':'ex1','numbers':HELD,'count':3}
    assert audit['held_numbers']==HELD and audit['printed_key_transcription']==list(KEYS.values())
    assert manifest['local_preview_passed'] and audit['local_published'] and audit['browser_rendered_per_viewport']==26
    assert 'B^2/(4A)' in audit['held_q52_reason'] and 'WE0082' in audit['q76_code_exception']
    assert not manifest['production_verified'] and not audit['production_verified']
    raw=(data/NAME).read_bytes();bank=json.loads(raw)
    if origin:served(origin,'data/'+NAME,raw)
    assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'],bank['exerciseLabel'])==('Physics','Work, Energy and Power','ex1',audit['source_pdf'],'Exercise 1 (partial)')
    assert len(bank['questions'])==len(audit['questions'])==26 and [q['no'] for q in bank['questions']]==list(KEYS)
    used=[]
    for (n,key),q,r in zip(KEYS.items(),bank['questions'],audit['questions']):
        assert q['id']==q['qKey']==r['id']==f'physics-work-energy-pdf-ex1-q{n:03}' and q['no']==r['printed_number']==n
        assert q['sourcePage']==r['pdf_page']==page(n) and q['sourcePdf']==audit['source_pdf']
        assert r['publisher_code']==code(n) and code(n) in q['note'] and q['a']==r['printed_key']==key
        assert q['acceptedCorrect']==[q['a']-1] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==r['stem_sha256'] and [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
        assert q['img']==r['stem_figures'] and q['optionImages']==r['ordered_option_figures']==[[],[],[],[]]
        assert len(q['img'])==(1 if n in (53,60,67,75) else 0)
        assert r['nonsequential_printed_code_retained']==(n==76)
        assert q['lockOrder'] and not q['pdfReviewComplete'] and r['transcribed_from_print']
        used+=q['img']+[x for group in q['optionImages'] for x in group]
    refs=manifest['figure_files'];assert len(refs)==manifest['figure_assignments']==len(audit['figures'])==4
    assert len(used)==4 and set(used)==set(refs)
    for figure in audit['figures']:
        ref=figure['ref'];assert figure['pdf_page']==page(figure['printed_number'])
        assert figure['slot']=='stem' and figure['visually_compared_with_print'] and figure['excludes_neighbouring_options']
        raw=(ROOT/'images'/ref).read_bytes();assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==refs[ref]==figure['sha256']
        if origin:served(origin,'images/'+ref,raw)
    print('PASS: Work/Energy Exercise I Q50–51/Q53–76, 104 choices, 26 printed keys, 4 crops; Q8, Q18, Q52 held; chapter 102'+
          ('; bank and crops byte-matched at '+origin if origin else ''))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--base-url')
    main(parser.parse_args().base_url)
