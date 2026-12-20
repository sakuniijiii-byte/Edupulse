#!/usr/bin/env python3
"""Check published Biology Reproductive Health ledger; optional served-byte audit."""
import argparse
import hashlib
import json
import urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def sha(b):return hashlib.sha256(b).hexdigest()
def served(base,path):
    with urllib.request.urlopen(base.rstrip('/')+'/'+path,timeout=35) as response:
        assert response.status==200 and response.read()==(ROOT/path).read_bytes(),path
def main(base=None):
    data=ROOT/'data'
    manifest=json.loads((data/'pdf-reproductive-biology-chapter-manifest.json').read_text())
    review=json.loads((data/'pdf-reproductive-biology-source-review.json').read_text())
    catalog=json.loads((data/'practice-bank-index.json').read_text())
    assert review['local_published'] and not review['production_verified']
    assert manifest['chapter_counts']=={'Biology|Reproductive Health':91}
    # This manifest certifies only the older three PDF banks; newer Dr. Ali cards
    # have their own source/key/hold guard and add to the combined app chapter.
    assert catalog['chapterCounts']['Biology|Reproductive Health']==155
    assert manifest['source_sha256']==review['source_sha256'] and manifest['source_pdf']==review['source_pdf']
    assert manifest['total_questions']==review['question_count']==91
    assert review['independently_read_printed_key_cells']==manifest['printed_key_cells_independently_read']==91
    assert review['section_counts']==[31,33,27] and len(review['page_glyphs'])==12
    assert manifest['ordered_choices']==364 and manifest['figure_assignments']==12
    assert manifest['chapter_local_preview_passed'] and not manifest['production_verified']
    assert review['browser_preview_rendered_per_viewport']==91 and review['local_browser_viewports']==[1280,390]
    records={r['id']:r for r in review['questions']};assert len(records)==91
    ids=set();figures=set()
    for ex,name in enumerate(manifest['bank_files'],1):
        assert name in catalog['files']
        bank=json.loads((data/name).read_text())
        assert bank['subject']=='Biology' and bank['chapter']=='Reproductive Health' and bank['exercise']==f'ex{ex}'
        assert len(bank['questions'])==[31,33,27][ex-1]
        for n,q in enumerate(bank['questions'],1):
            r=records[q['id']];assert q['id']==q['qKey'] and q['id'] not in ids;ids.add(q['id'])
            assert q['no']==r['printed_number']==n and q['section']==r['exercise']==f'ex{ex}'
            assert q['sourcePdf']==review['source_pdf'] and q['sourcePage']==r['pdf_page']
            assert sha(q['q'].encode())==r['stem_sha256']
            assert len(q['o'])==4 and all(q['o']) and [sha(c.encode()) for c in q['o']]==r['ordered_choices_sha256']
            assert q['a']==r['key_from_rendered_grid'] and q['acceptedCorrect']==[q['a']-1]
            assert q['img']==[x['ref'] for x in r['figures']] and q['optionImages']==[[],[],[],[]]
            assert q['lockOrder'] is True and q['pdfReviewComplete'] is False
            figures.update(q['img'])
        if base:served(base,'data/'+name)
    assert len(ids)==91 and figures==set(manifest['figure_files']) and len(figures)==12
    assert {x['ref']:x['sha256'] for x in review['diagrams']}==manifest['figure_files']
    for ref,digest in manifest['figure_files'].items():
        raw=(ROOT/'images'/ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
        if base:served(base,'images/'+ref)
    if base:
        for name in ('practice-bank-index.json','pdf-reproductive-biology-chapter-manifest.json','pdf-reproductive-biology-source-review.json'):
            served(base,'data/'+name)
    print('PASS Biology Reproductive Health: 91 IDs, 364 ordered choices, 3 printed grids, 3 banks, 12 PNGs; '+
          ('18 HTTP assets byte-checked at '+base if base else 'local files checked'))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--base-url');args=p.parse_args();main(args.base_url)
