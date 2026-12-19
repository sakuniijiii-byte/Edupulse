#!/usr/bin/env python3
"""Check the Exercise I release ledger, all 64 cards, five crops and optional served bytes."""
import argparse,hashlib,json,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NAME='physics-motion-in-a-plane-allen-pdf-circular-ex1.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def served(origin,path,raw):
    with urllib.request.urlopen(origin.rstrip('/')+'/'+path,timeout=20) as response:
        assert response.status==200 and response.read()==raw,path

def main(origin):
    data=ROOT/'data';index=json.loads((data/'practice-bank-index.json').read_text())
    manifest=json.loads((data/'pdf-circular-ex1-chapter-manifest.json').read_text())
    audit=json.loads((data/'pdf-circular-ex1-source-review.json').read_text())
    prior=json.loads((data/'pdf-circular-physics-partial-chapter-manifest.json').read_text())
    # The release ledger records 89 at that point; later reviewed Kinematics cards also use this chapter.
    assert manifest['chapter_counts']['Physics|Motion in a Plane']==89
    assert index['chapterCounts']['Physics|Motion in a Plane']>=89
    assert manifest['source_sha256']==audit['source_sha256']==prior['source_sha256']
    source=ROOT/'source-pdfs'/audit['source_pdf']
    if source.exists():assert sha(source.read_bytes())==audit['source_sha256']
    assert manifest['new_questions']==64 and manifest['new_ordered_choices']==256
    assert manifest['printed_key_cells']==64 and len(audit['printed_key_transcription'])==64
    assert manifest['bank_files']==[NAME] and NAME in index['files']
    assert set(manifest['previously_published_exercises'])==set(prior['bank_files'])
    assert manifest['local_preview_passed'] and audit['local_published']
    assert not manifest['production_verified'] and not audit['production_verified']
    assert audit['hold_questions']==[] and audit['browser_rendered_per_viewport']==64
    file=data/NAME;raw=file.read_bytes();bank=json.loads(raw)
    if origin:served(origin,'data/'+NAME,raw)
    assert (bank['subject'],bank['chapter'],bank['exercise'],bank['sourcePdf'])==('Physics','Motion in a Plane','ex1',audit['source_pdf'])
    assert len(bank['questions'])==len(audit['questions'])==64
    rows={r['id']:r for r in audit['questions']};assert len(rows)==64
    refs=manifest['figure_files'];assert len(refs)==manifest['figure_assignments']==5
    used=0
    for n,q in enumerate(bank['questions'],1):
        r=rows[q['id']];assert q['id']==q['qKey'] and q['no']==r['printed_number']==n
        assert q['sourcePage']==r['pdf_page'] and q['sourcePdf']==audit['source_pdf']
        assert q['a']==r['printed_key']==audit['printed_key_transcription'][n-1]
        assert q['acceptedCorrect']==[q['a']-1] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==r['stem_sha256']
        assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
        assert q['img']==([r['figure']['ref']] if r['figure'] else [])
        assert q['lockOrder'] and not q['pdfReviewComplete'] and q['optionImages']==[[],[],[],[]]
        assert r['transcribed_from_print'];used+=len(q['img'])
    assert used==5
    assert bank['questions'][25]['o'][1]=='m' and bank['questions'][25]['a']==4
    for ref,digest in refs.items():
        raw=(ROOT/'images'/ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
        if origin:served(origin,'images/'+ref,raw)
    print('PASS: Circular Exercise I 64 cards, 256 ordered alternatives, 64 printed keys, 5 crops; 89 chapter total'+
          ('; six served assets byte-matched at '+origin if origin else ''))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--base-url')
    main(parser.parse_args().base_url)
