#!/usr/bin/env python3
"""Verify Physics/Nuclei banks and source-crop bytes against saved review ledger.

Ignored source PDF is not in CI; this does not redo printed-page verification.
"""
import argparse
import hashlib
import json
import urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'

def sha(data):return hashlib.sha256(data).hexdigest()
def served(base_url,relative,expected):
    with urllib.request.urlopen(base_url.rstrip('/')+'/'+relative,timeout=20) as response:
        assert response.status==200 and response.read()==expected,relative

def main(base_url=None):
    manifest=json.loads((DATA/'pdf-modern2-physics-chapter-manifest.json').read_text())
    audit=json.loads((DATA/'pdf-modern2-physics-source-review.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    assert manifest['source_sha256']==audit['source_sha256']
    assert manifest['chapter_counts']=={'Physics|Nuclei':82} and manifest['total_questions']==82
    assert index['chapterCounts']['Physics|Nuclei']==989
    assert manifest['printed_key_cells_independently_read']==audit['independently_read_printed_key_cells']==82
    assert audit['section_counts']==[53,11,18] and len(audit['page_glyphs'])==9
    assert audit['local_published'] and manifest['local_preview_passed']
    assert not audit['production_verified'] and not manifest['production_verified']
    figures=manifest['figure_files'];assert len(figures)==2 and manifest['figure_assignments']==2
    for ref,digest in figures.items():
        p=ROOT/'images'/ref;raw=p.read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest,ref
        if base_url:served(base_url,'images/'+ref,raw)
    rows={q['id']:q for q in audit['questions']};assert len(rows)==82
    seen=set();placements=0
    for ex,filename in enumerate(manifest['bank_files'],1):
        assert filename==f'physics-nuclei-allen-pdf-modern2-ex{ex}.json' and filename in index['files']
        file=DATA/filename;bank=json.loads(file.read_text())
        if base_url:served(base_url,'data/'+filename,file.read_bytes())
        assert (bank['subject'],bank['chapter'],bank['exercise'])==('Physics','Nuclei',f'ex{ex}')
        assert len(bank['questions'])==audit['section_counts'][ex-1]
        for n,q in enumerate(bank['questions'],1):
            r=rows[q['id']];assert q['id']==q['qKey'] and q['id'] not in seen;seen.add(q['id'])
            assert q['no']==r['printed_number']==n and q['section']==r['exercise']==f'ex{ex}'
            assert q['sourcePdf']==audit['source_pdf'] and q['sourcePage']==r['pdf_page']
            assert q['a']==r['printed_key']==audit['printed_key_transcription'][ex-1][n-1]
            assert q['acceptedCorrect']==[q['a']-1] and len(q['o'])==4 and all(q['o'])
            assert sha(q['q'].encode())==r['stem_sha256']
            assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
            assert q['img']==([r['figure']['ref']] if r['figure'] else [])
            assert q['optionImages']==[[],[],[],[]] and q['lockOrder'] and not q['pdfReviewComplete']
            placements+=len(q['img'])
    assert len(seen)==82 and placements==2
    print('PASS: 82 Physics Nuclei cards, 328 choices, 82 printed keys, 2 source crops' +
          ('; 5 served assets byte-matched at '+base_url if base_url else ''))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--base-url')
    main(parser.parse_args().base_url)
