#!/usr/bin/env python3
"""Lock the six Biology Practice banks and figures to audited PDF source rows.

With --base-url, byte-compare every published Biology bank, figure, index and
review record against the specified origin. Local checks alone do not establish
that a deployment is live or assigned to the public domain.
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
    with urllib.request.urlopen(base.rstrip('/')+'/'+path,timeout=30) as response:
        assert response.status==200 and response.read()==(ROOT/path).read_bytes(),path

def main(base=None):
    manifest=json.loads((DATA/'pdf-cell-biology-chapter-manifest.json').read_text())
    source=json.loads((DATA/'pdf-cell-biology-source-review.json').read_text())
    grid=json.loads((DATA/'pdf-cell-biology-answer-grid-review.json').read_text())
    intake=json.loads((DATA/'pdf-cell-biology-intake.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    assert manifest['chapter_counts']=={'Biology|Cell Cycle and Cell Division':152,'Biology|Cell: The Unit of Life':192}
    assert manifest['total_questions']==344 and manifest['ordered_choice_slots']==1376
    assert manifest['independently_transcribed_printed_key_cells']==grid['independently_transcribed_printed_key_cells']==344
    assert manifest['source_glyphs_and_row_boundaries_checked']==344
    assert manifest['unique_diagram_crops']==13 and manifest['diagram_assignments']==17
    assert manifest['desktop_mobile_combined_preview_passed'] and manifest['source_sha256']==source['sources']==grid['source_sha256']
    assert len(source['page_glyphs'])==42 and len(source['questions'])==344 and source['local_publication_verified']
    assert source['question_count']==intake['published']==344 and intake['source_glyphs_and_row_boundaries_checked']==344
    assert source['figure_assignments']==17 and len(source['diagram_files'])==13
    assert intake['public_chapter_counts']==manifest['chapter_counts']
    # This manifest fixes the six independently reviewed Allen banks at their
    # original release counts; newer Dr. Ali cards share both chapter routes.
    expected_live=dict(manifest['chapter_counts'])
    ali=json.loads((DATA/'biology-cell-the-unit-of-life-dr-ali-ex1b.json').read_text())
    assert ali['chapter']=='Cell: The Unit of Life' and len(ali['questions'])==311
    expected_live['Biology|Cell: The Unit of Life']+=len(ali['questions'])+5
    cycle=json.loads((DATA/'biology-cell-cycle-and-cell-division-dr-ali-ex1b.json').read_text())
    assert cycle['chapter']=='Cell Cycle and Cell Division' and len(cycle['questions'])==261
    expected_live['Biology|Cell Cycle and Cell Division']+=len(cycle['questions'])
    # Ten independently audited XI Tests I/II/III cells join this live Practice route.
    expected_live['Biology|Cell Cycle and Cell Division']+=10
    nks=json.loads((DATA/'biology-cell-cycle-and-cell-division-nksharma.json').read_text())
    assert nks['chapter']=='Cell Cycle and Cell Division' and len(nks['questions'])==105
    expected_live['Biology|Cell Cycle and Cell Division']+=len(nks['questions'])
    nks_cell=json.loads((DATA/'biology-cell-the-unit-of-life-nksharma.json').read_text())
    assert nks_cell['chapter']=='Cell: The Unit of Life' and len(nks_cell['questions'])==115
    expected_live['Biology|Cell: The Unit of Life']+=len(nks_cell['questions'])
    pk_cell=json.loads((DATA/'biology-cell-the-unit-of-life-pikachu.json').read_text())
    assert pk_cell['chapter']=='Cell: The Unit of Life' and len(pk_cell['questions'])==907
    expected_live['Biology|Cell: The Unit of Life']+=len(pk_cell['questions'])
    pk_cycle=json.loads((DATA/'biology-cell-cycle-and-cell-division-pikachu.json').read_text())
    assert pk_cycle['chapter']=='Cell Cycle and Cell Division' and len(pk_cycle['questions'])==708
    expected_live['Biology|Cell Cycle and Cell Division']+=len(pk_cycle['questions'])
    assert {c:index['chapterCounts'][c] for c in expected_live}==expected_live
    assert source['production_verified'] is False or manifest['production_verified'] is True
    if manifest['production_verified']:
        assert source['production_verified'] is True
        assert manifest['production_verification_fixture']=='data/pdf-cell-biology-production-verification.json'
        evidence=json.loads((ROOT/manifest['production_verification_fixture']).read_text())
        assert evidence['chapters']==manifest['chapter_counts'] and evidence['total_questions']==344
        assert evidence['unique_diagram_crops']==13 and evidence['public_origin']=='https://edupulse.cc.cd'
        assert evidence['release_pull_request']==147
        first=evidence['first_production_deployment']
        assert first['deployment_id']=='dpl_GSY5toRQHsGB6EjKdRwYVL63fkUH'
        assert first['merge_commit']=='e41f3b17d07599da919ef138de36255a8150fc70'
        assert first['target']=='production' and first['ready_state']=='READY'
        assert first['ready_substate']=='PROMOTED' and first['alias_assigned'] is True
        byte=evidence['public_domain_byte_comparison']
        assert byte['github_actions_run']==50057976183 and byte['passing_attempt']==2
        assert byte['conclusion']=='success' and byte['biology_files_checked']==24
        render=evidence['public_domain_browser_comparison']
        assert render['github_actions_run']==50057981633 and render['conclusion']=='success'
        assert render['chapter_questions_rendered_per_viewport']==344
        assert render['chapter_figures_decoded_per_viewport']==13
        assert render['legacy_pdf_cards_rendered_per_viewport']==2642
        assert render['viewports']==['desktop','mobile']
    ids=set();codes=set();figures=set();assignments=0;choices=0
    review={r['code']:r for r in source['questions']};assert len(review)==344
    for name in manifest['bank_files']:
        assert name in index['files'] and name.startswith('biology-cell-')
        bank=json.loads((DATA/name).read_text())
        assert bank['chapter'] in {c.split('|')[1] for c in manifest['chapter_counts']}
        for q in bank['questions']:
            code=q['note'].split(' · ')[-1];r=review[code]
            assert q['id']==q['qKey'] and q['id'] not in ids and code not in codes
            ids.add(q['id']);codes.add(code)
            assert q['no']==r['printed_no'] and q['section']=='ex'+str(r['exercise'])
            assert q['sourcePdf']==r['pdf_source'] and q['sourcePage']==r['pdf_page']
            assert sha(q['q'].encode())==r['stem_sha256'] and [sha(o.encode()) for o in q['o']]==r['ordered_choices_sha256']
            assert len(q['o'])==4 and all(q['o']) and q['a']=='ABCD'.index(r['printed_key'])+1
            assert q['acceptedCorrect']==[q['a']-1] and q['lockOrder'] is True and q['pdfReviewComplete'] is False
            assert q['img']==r['figure_refs'] and q['optionImages']==[[],[],[],[]]
            figures.update(q['img']);assignments+=len(q['img']);choices+=len(q['o'])
        if base:served(base,'data/'+name)
    assert len(ids)==len(codes)==344 and choices==1376 and assignments==17
    assert len(figures)==13 and figures==set(source['diagram_files'])
    # The original Allen figure set remains fixed; Dr. Ali has its own
    # separately source-pinned figure guard and must not mutate this fixture.
    assert {p.name for p in (ROOT/'images/pdf-figures').glob('biology-cell-*.png')
            if not p.name.startswith(('biology-cell-unit-dr-ali-', 'biology-cell-cycle-dr-ali-'))}=={f.split('/')[-1] for f in figures}
    for ref in figures:
        raw=(ROOT/'images'/ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==source['diagram_files'][ref]
        if base:served(base,'images/'+ref)
    if base:
        for name in ('practice-bank-index.json','pdf-cell-biology-chapter-manifest.json',
                     'pdf-cell-biology-source-review.json','pdf-cell-biology-answer-grid-review.json',
                     'pdf-cell-biology-intake.json'):
            served(base,'data/'+name)
        if manifest['production_verified']:served(base,manifest['production_verification_fixture'])
    print('PASS Biology: 344 IDs / 1376 ordered choices / 344 printed keys, 6 banks, 13 PNGs; '+
          (f'{6+13+5+int(manifest["production_verified"])} served files byte-checked' if base else 'local files checked'))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--base-url');args=parser.parse_args()
    main(args.base_url)
