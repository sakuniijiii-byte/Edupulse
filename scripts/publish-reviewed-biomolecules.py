#!/usr/bin/env python3
"""Publish the source-locked Biomolecules chapter AFTER desktop/mobile preview.

The original 19-source PDF manifest remains legacy-only; this chapter has its
own manifest and is found through practice-bank-index.json. Never publish the
raw parser draft or use the draft figure archive.
"""
import hashlib
import json
from pathlib import Path
import shutil

ROOT=Path(__file__).resolve().parents[1]
PREVIEW=ROOT/'.cache/biomolecules-preview'
LEDGER=ROOT/'data/pdf-biomolecules-source-review.json'
DEST=ROOT/'images/pdf-figures'
SHA='d9b70c944fe54d9a345bd680f047882b3173f08f73dbe7c1ee2e5bfa14ec451a'
PREFIX='chemistry-biomolecules-allen-pdf-biomolecules-ex'
COUNTS=(45,20,33)


def main():
    report=json.loads(LEDGER.read_text());audit=json.loads((PREVIEW/'browser-audit.json').read_text())
    assert report['source_sha256']==SHA and len(report['questions'])==98
    assert report['unreviewed_question_count']==0 and report['reviewed_panels']==10
    assert hashlib.sha256((ROOT/'source-pdfs/EXERCISE- BIOMOLECULES (2).pdf').read_bytes()).hexdigest()==SHA
    assert audit['source']=='local unpublished overlay' and audit['errors']==[]
    assert [(v['width'],v['rendered'],v['decodedFigures'],v['loaded']['normalized'],v['loaded']['count'])
            for v in audit['viewports']]==[(1280,98,10,98,98),(390,98,10,98,98)]
    assert len(audit['knownPreviewWarnings'])<=2 and all('tailwind is not defined' in s for s in audit['knownPreviewWarnings'])
    candidate=PREVIEW/'images/pdf-figures';DEST.mkdir(parents=True,exist_ok=True)
    banks=[];figure_refs=[]
    for ex,count in enumerate(COUNTS,1):
        name=f'{PREFIX}{ex}.json';banks.append(name)
        bank=json.loads((PREVIEW/'data'/name).read_text())
        assert len(bank['questions'])==count
        source_rows=[r for r in report['questions'] if r['id'].startswith(f'chemistry-biomolecules-ex{ex}-')]
        assert len(source_rows)==count
        for n,(q,source) in enumerate(zip(bank['questions'],source_rows),1):
            assert q['id']==source['id']==f'chemistry-biomolecules-ex{ex}-q{n}'
            assert q['q']==source['question_text'] and q['o']==[source['options'][k] for k in 'ABCD']
            assert q['a']=='ABCD'.index(source['printed_key'])+1
            assert q['sourcePage']==source['pdf_page'] and q['sourcePdf']==source['source_pdf']
            assert q['img']==[f'pdf-figures/chemistry-biomolecules-ex{ex}-{p["file"]}' for p in source['stem_panels']]
            for i,label in enumerate('ABCD'):
                assert q['optionImages'][i]==[f'pdf-figures/chemistry-biomolecules-ex{ex}-{p["file"]}'
                                              for p in source['option_panels'].get(label,[])]
            for ref,slot in [(r,p) for r,p in zip(q['img'],source['stem_panels'])]+[
                (r,p) for i,label in enumerate('ABCD') for r,p in zip(q['optionImages'][i],source['option_panels'].get(label,[]))]:
                raw=(candidate/ref.rsplit('/',1)[-1]).read_bytes()
                assert hashlib.sha256(raw).hexdigest()==slot['sha256']
                figure_refs.append(ref)
    assert len(figure_refs)==len(set(figure_refs))==10
    assert {p.name for p in candidate.glob('*.png')}=={ref.rsplit('/',1)[-1] for ref in figure_refs}
    assert not any((ROOT/'data'/name).exists() for name in banks),'chapter already published; refuse overwrite'
    assert not any((DEST/ref.rsplit('/',1)[-1]).exists() for ref in figure_refs),'figure already published; refuse overwrite'
    for ref in figure_refs:shutil.copyfile(candidate/ref.rsplit('/',1)[-1],DEST/ref.rsplit('/',1)[-1])
    for name in banks:shutil.copyfile(PREVIEW/'data'/name,ROOT/'data'/name)
    info={'source_pdf':'EXERCISE- BIOMOLECULES (2).pdf','source_sha256':SHA,
        'chapter':'Chemistry|Biomolecules','source_id':'allen-pdf-biomolecules',
        'bank_files':banks,'question_counts':{'ex1':45,'ex2':20,'ex3':33},
        'total_questions':98,'stem_panels':2,'option_panels':8,
        'total_figures':10,'desktop_mobile_preview_passed':True,
        'legacy_manifest_scope':'pdf-site-manifest.json tracks only its original 19-source corpus; reviewed chapters are indexed separately.',
        'production_verified':False}
    (ROOT/'data/pdf-biomolecules-chapter-manifest.json').write_text(json.dumps(info,indent=2)+'\n')
    print('Published local Biomolecules assets: 3 banks, 98 questions, 10 reviewed figures. Regenerate index and verify production separately.')

if __name__=='__main__':main()
