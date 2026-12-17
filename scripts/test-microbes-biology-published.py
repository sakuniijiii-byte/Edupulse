#!/usr/bin/env python3
"""Source-ledger/bank/figure checks; --base-url byte-compares public assets.

Source-PDF glyph comparisons were run locally before publication; CI has only
its hashed review record, not the ignored source PDF. HTTP equality proves
served bytes, not a deployment's READY/PROMOTED state or manual fidelity.
"""
import argparse
import hashlib
import json
import urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'
def sha(b):return hashlib.sha256(b).hexdigest()
def served(base,path):
    with urllib.request.urlopen(base.rstrip('/')+'/'+path,timeout=35) as response:
        assert response.status==200 and response.read()==(ROOT/path).read_bytes(),path

def main(base=None):
    manifest=json.loads((DATA/'pdf-microbes-biology-chapter-manifest.json').read_text())
    source=json.loads((DATA/'pdf-microbes-biology-source-review.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    assert source['local_published'] and not source['production_verified']
    assert manifest['chapter_counts']=={'Biology|Microbes in Human Welfare':102}
    assert index['chapterCounts']['Biology|Microbes in Human Welfare']==102
    assert manifest['source_sha256']==source['source_sha256'] and manifest['source_pdf']==source['source_pdf']
    assert manifest['total_questions']==source['question_count']==102
    assert source['independently_read_printed_key_cells']==manifest['printed_key_cells_independently_read']==102
    assert source['section_counts']==[46,34,22] and len(source['page_glyphs'])==13
    assert manifest['ordered_choices']==408 and manifest['figure_assignments']==10
    assert manifest['chapter_local_preview_passed'] and not manifest['production_verified']
    assert source['browser_preview_rendered_per_viewport']==102 and source['local_browser_viewports']==[1280,390]
    ids=set();figures=set();records={r['id']:r for r in source['questions']}
    assert len(records)==102
    assert len(manifest['bank_files'])==3
    for ex,name in enumerate(manifest['bank_files'],1):
        assert name in index['files']
        bank=json.loads((DATA/name).read_text())
        assert bank['exercise']==f'ex{ex}' and bank['subject']=='Biology' and bank['chapter']=='Microbes in Human Welfare'
        assert len(bank['questions'])==[46,34,22][ex-1]
        for n,q in enumerate(bank['questions'],1):
            r=records[q['id']];assert q['id']==q['qKey'] and q['id'] not in ids
            ids.add(q['id']);assert q['no']==r['printed_number']==n and q['section']==r['exercise']==f'ex{ex}'
            assert q['sourcePdf']==source['source_pdf'] and q['sourcePage']==r['pdf_page']
            assert sha(q['q'].encode())==r['stem_sha256']
            assert len(q['o'])==4 and all(q['o']) and [sha(c.encode()) for c in q['o']]==r['ordered_choices_sha256']
            assert q['a']==r['key_from_rendered_grid'] and q['acceptedCorrect']==[q['a']-1]
            assert q['img']==([r['table_crop']['ref']] if r['table_crop'] else []) and q['optionImages']==[[],[],[],[]]
            assert q['lockOrder'] is True and q['pdfReviewComplete'] is False
            figures.update(q['img'])
        if base:served(base,'data/'+name)
    assert len(ids)==102 and figures==set(manifest['figure_files']) and len(figures)==10
    assert {x['ref']:x['sha256'] for x in source['diagrams']}==manifest['figure_files']
    for ref,digest in manifest['figure_files'].items():
        raw=(ROOT/'images'/ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
        if base:served(base,'images/'+ref)
    if base:
        for name in ('practice-bank-index.json','pdf-microbes-biology-chapter-manifest.json','pdf-microbes-biology-source-review.json'):
            served(base,'data/'+name)
    print('PASS Biology Microbes: 102 IDs, 408 ordered choices, 3 independently read printed grids, 3 banks, 10 PNGs; '+
          ('16 HTTP assets byte-checked at '+base if base else 'local files checked'))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--base-url');args=p.parse_args();main(args.base_url)
