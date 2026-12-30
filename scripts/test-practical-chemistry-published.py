#!/usr/bin/env python3
"""Audit all published Practical Chemistry bank slots, keys and 35 PNG hashes.

Use --base-url to additionally byte-compare the files served from a local or
production origin. Neither a local preview nor this test alone proves a live
production deployment.
"""
import argparse
import hashlib
import json
import urllib.request
import runpy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data';IMAGES=ROOT/'images/pdf-figures'
SHA='408dd9866425fdd8f7c9950471b27e1aadce96edc1f9e315f4c1bde1e77d03ae'
SECTIONS=(('physical','CRP','crp',47,5),('inorganic','CPI','cpi',90,5),
          ('organic','CRO','cro',55,25))

def served(base,path):
    with urllib.request.urlopen(base.rstrip('/')+'/'+path,timeout=20) as response:
        assert response.status==200 and response.read()==(ROOT/path).read_bytes(),path

def main(base=None):
    report=json.loads((DATA/'pdf-practical-chemistry-chapter-manifest.json').read_text())
    intake=json.loads((DATA/'pdf-practical-chemistry-intake.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    fixture=runpy.run_path(str(ROOT/'scripts/test-practical-chemistry-source-keys.py'))['PRINTED']
    assert report['source_sha256']==intake['class_12_sha256']==SHA
    assert report['total_questions']==intake['published']==192 and index['chapterCounts'][report['chapter']]==1008
    assert intake['independently_source_reviewed']==192 and intake['unreviewed']==0
    assert report['section_counts']=={'physical':47,'inorganic':90,'organic':55}
    assert report['unique_figures']==35 and report['stem_panel_assignments']==17
    assert report['option_panel_assignments']==21 and report['desktop_mobile_section_and_combined_preview_passed']
    assert report['final_published_rows_independently_compared_to_print'] is True
    assert report['final_print_review_fixture']=='data/pdf-practical-chemistry-final-print-review.json'
    verified=report['production_verified'] is True
    if verified:
        assert report['production_verification_fixture']=='data/pdf-practical-chemistry-production-verification.json'
        evidence=json.loads((ROOT/report['production_verification_fixture']).read_text())
        assert evidence['chapter']==report['chapter'] and evidence['public_origin']=='https://edupulse.cc.cd'
        assert evidence['release_pull_request']==145
        assert evidence['first_production_deployment']['deployment_id']=='dpl_CRoHZC2HgyixuXRVb8EYXguLkbPP'
        assert evidence['first_production_deployment']['merge_commit']=='ad08f9e49acaa56be7c31114a0265db3ac817573'
        assert evidence['first_production_deployment']['target']=='production'
        assert evidence['first_production_deployment']['ready_state']=='READY'
        assert evidence['first_production_deployment']['alias_assigned'] is True
        assert evidence['public_domain_byte_comparison']['github_actions_run']==50043769581
        assert evidence['public_domain_byte_comparison']['conclusion']=='success'
        assert evidence['public_domain_byte_comparison']['practical_chapter_files_checked']==40
        assert evidence['public_domain_browser_comparison']['github_actions_run']==50043770493
        assert evidence['public_domain_browser_comparison']['conclusion']=='success'
        assert evidence['public_domain_browser_comparison']['chapter_questions_rendered_per_viewport']==192
        assert evidence['public_domain_browser_comparison']['chapter_figures_decoded_per_viewport']==35
        assert evidence['public_domain_browser_comparison']['viewports']==['desktop','mobile']
    refs={};ids=set();stems=0;choices=0
    for section,prefix,id_prefix,count,panels in SECTIONS:
        filename=f'chemistry-principles-related-to-practical-chemistry-allen-pdf-practical-{section}-ex1.json'
        assert filename in index['files'] and filename in report['bank_files']
        bank=json.loads((DATA/filename).read_text())
        ledger=json.loads((DATA/f'pdf-practical-{section}-source-review.json').read_text())
        digits=''.join(fixture[prefix]);assert len(digits)==count
        assert bank['subject']=='Chemistry' and bank['chapter']=='Principles Related to Practical Chemistry'
        assert len(bank['questions'])==len(ledger['questions'])==count
        section_refs=set()
        for n,(q,row,digit) in enumerate(zip(bank['questions'],ledger['questions'],digits),1):
            id=f'chemistry-practical-chemistry-{id_prefix}-q{n}'
            assert q['id']==q['qKey']==row['id']==id and id not in ids;ids.add(id)
            assert q['q']==row['question_text'] and q['o']==[row['options'][k] for k in 'ABCD']
            assert q['a']==int(digit)=='ABCD'.index(row['printed_key'])+1
            assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True
            assert q['sourcePage']==row['pdf_page'] and q['sourcePdf']==row['source_pdf']
            assert q['section']==section and q['pdfReviewComplete'] is False
            assert len(q['optionImages'])==4 and all(
                q['o'][i].strip() or q['optionImages'][i] for i in range(4))
            assert q['img']==[f'pdf-figures/chemistry-practical-{section}-{p["file"]}' for p in row['stem_panels']]
            for i,label in enumerate('ABCD'):
                assert q['optionImages'][i]==[f'pdf-figures/chemistry-practical-{section}-{p["file"]}'
                     for p in row['option_panels'].get(label,[])]
            stems+=len(q['img']);choices+=sum(map(len,q['optionImages']))
            for ref,p in [(r,p) for r,p in zip(q['img'],row['stem_panels'])]+[
                (r,p) for i,label in enumerate('ABCD') for r,p in zip(q['optionImages'][i],row['option_panels'].get(label,[]))]:
                raw=(ROOT/'images'/ref).read_bytes()
                assert raw.startswith(b'\x89PNG\r\n\x1a\n') and hashlib.sha256(raw).hexdigest()==p['sha256']
                if ref in refs:assert refs[ref]==p['sha256']
                refs[ref]=p['sha256'];section_refs.add(ref)
        assert len(section_refs)==panels
        if base:served(base,'data/'+filename)
    assert len(ids)==192 and len(refs)==35 and stems==17 and choices==21
    assert {p.name for p in IMAGES.glob('chemistry-practical-*.png')}=={r.split('/')[-1] for r in refs}
    if base:
        for ref in sorted(refs):served(base,'images/'+ref)
        served(base,'data/practice-bank-index.json')
        served(base,'data/pdf-practical-chemistry-chapter-manifest.json')
        if verified:served(base,report['production_verification_fixture'])
    print('PASS Practical Chemistry: 192 IDs / 768 ordered choices / 192 keys, 3 banks, 35 PNGs; '+
          (f'{40+int(verified)} served files byte-checked' if base else 'local files checked'))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--base-url');args=parser.parse_args()
    main(args.base_url)
