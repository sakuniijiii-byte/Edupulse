#!/usr/bin/env python3
"""Verify published Physics/Atoms banks against the recorded reviewed source ledger.

CI doesn't have ignored source PDFs; this checks saved hashes/mappings, NOT a
fresh PDF-page review or a public-domain deployment.
"""
import argparse
import hashlib
import json
import urllib.request
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'
def sha(text):return hashlib.sha256(text.encode()).hexdigest()


def main(base_url=None):
    manifest=json.loads((DATA/'pdf-modern3-physics-chapter-manifest.json').read_text())
    audit=json.loads((DATA/'pdf-modern3-physics-source-review.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    assert manifest['source_sha256']==audit['source_sha256']
    assert manifest['total_questions']==42 and manifest['chapter_counts']=={'Physics|Atoms':42}
    assert index['chapterCounts']['Physics|Atoms']==1025
    assert manifest['printed_key_cells_independently_read']==audit['independently_read_printed_key_cells']==42
    assert audit['section_counts']==[17,20,5] and len(audit['page_glyphs'])==7
    assert audit['local_published'] and manifest['local_preview_passed']
    assert not audit['production_verified'] and not manifest['production_verified']
    rows={q['id']:q for q in audit['questions']};assert len(rows)==42
    ids=set()
    for ex,filename in enumerate(manifest['bank_files'],1):
        assert filename==f'physics-atoms-allen-pdf-modern3-ex{ex}.json'
        assert filename in index['files']
        bank_path=DATA/filename
        bank=json.loads(bank_path.read_text())
        if base_url:
            with urllib.request.urlopen(base_url.rstrip('/')+'/data/'+filename,timeout=20) as response:
                assert response.status==200 and response.read()==bank_path.read_bytes(),filename
        assert (bank['subject'],bank['chapter'],bank['exercise'])==('Physics','Atoms',f'ex{ex}')
        assert len(bank['questions'])==audit['section_counts'][ex-1]
        for n,q in enumerate(bank['questions'],1):
            row=rows[q['id']];assert q['id']==q['qKey'] and q['id'] not in ids;ids.add(q['id'])
            assert row['exercise']==q['section']==f'ex{ex}' and row['printed_number']==q['no']==n
            assert q['sourcePdf']==audit['source_pdf'] and q['sourcePage']==row['pdf_page']
            assert q['a']==row['printed_key']==audit['printed_key_transcription'][ex-1][n-1]
            assert q['acceptedCorrect']==[q['a']-1] and len(q['o'])==4 and all(q['o'])
            assert sha(q['q'])==row['stem_sha256']
            assert [sha(x) for x in q['o']]==row['ordered_choice_sha256']
            assert q['img']==[] and q['optionImages']==[[],[],[],[]]
            assert q['lockOrder'] and not q['pdfReviewComplete']
    assert len(ids)==42
    print('PASS: 42 Physics Atoms cards, 168 choices, 42 printed keys, 3 source-locked banks' +
          ('; 3 served banks byte-matched at '+base_url if base_url else ''))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--base-url')
    main(parser.parse_args().base_url)
