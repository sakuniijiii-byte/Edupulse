#!/usr/bin/env python3
"""Publish the separately previewed Hydrocarbons chapter from checked local assets.

Unlike the 19-source legacy publisher, this chapter has source-review records
instead of raw figure-ZIP crops. Requires the original PDF, regenerable review
panels, and an independently run desktop/mobile Practice preview. The legacy
pdf-site-manifest.json continues to describe only its original 19 PDFs; this
chapter has its own manifest and is discovered through practice-bank-index.json.
"""
import hashlib
import json
from pathlib import Path
import shutil

ROOT=Path(__file__).resolve().parents[1]
PREVIEW=ROOT/'.cache/hydrocarbons-preview'
LEDGER=ROOT/'data/pdf-hydrocarbons-source-review.json'
DEST=ROOT/'images/pdf-figures'
SHA='d58bbc266964e7a4c129173446c421cd5f972c56178c994870e5be052f88a9d6'
PREFIX='chemistry-hydrocarbons-allen-pdf-hydrocarbons-ex'


def main():
    report=json.loads(LEDGER.read_text());audit=json.loads((PREVIEW/'browser-audit.json').read_text())
    assert report['source_sha256']==SHA and len(report['questions'])==151 and report['unreviewed_question_count']==0
    assert hashlib.sha256((ROOT/'source-pdfs/EXERCISE - HYDROCARBON.pdf').read_bytes()).hexdigest()==SHA
    assert audit['source']=='local unpublished overlay' and audit['errors']==[]
    assert [(v['width'],v['rendered'],v['decodedFigures'],v['loaded']['normalized'],v['loaded']['count'])
            for v in audit['viewports']]==[(1280,151,236,151,151),(390,151,236,151,151)]
    assert len(audit['knownPreviewWarnings'])<=2 and all('tailwind is not defined' in s for s in audit['knownPreviewWarnings'])
    candidate=PREVIEW/'images/pdf-figures';DEST.mkdir(parents=True,exist_ok=True)
    banks=[];figure_refs=[]
    for ex,count in enumerate((71,47,33),1):
        name=f'{PREFIX}{ex}.json'
        bank=json.loads((PREVIEW/'data'/name).read_text());banks.append(name)
        assert len(bank['questions'])==count
        for n,(q,source) in enumerate(zip(bank['questions'],[r for r in report['questions'] if r['id'].startswith(f'chemistry-hydrocarbons-ex{ex}-')]),1):
            assert q['id']==source['id']==f'chemistry-hydrocarbons-ex{ex}-q{n}'
            assert q['q']==source['question_text'] and q['o']==[source['options'][k] for k in 'ABCD']
            assert q['a']=='ABCD'.index(source['printed_key'])+1
            assert q['sourcePage']==source['pdf_page'] and q['sourcePdf']==source['source_pdf']
            assert [r.rsplit('/',1)[-1] for r in q['img']]==[f'chemistry-hydrocarbons-ex{ex}-{p["file"]}' for p in source['stem_panels']]
            for i,label in enumerate('ABCD'):
                assert [r.rsplit('/',1)[-1] for r in q['optionImages'][i]]==[
                    f'chemistry-hydrocarbons-ex{ex}-{p["file"]}' for p in source['option_panels'].get(label,[])]
            for ref,slot in [(r,p) for r,p in zip(q['img'],source['stem_panels'])]+[
                    (r,p) for i,label in enumerate('ABCD') for r,p in zip(q['optionImages'][i],source['option_panels'].get(label,[]))]:
                assert ref.startswith('pdf-figures/chemistry-hydrocarbons-ex')
                raw=(candidate/ref.rsplit('/',1)[-1]).read_bytes()
                assert hashlib.sha256(raw).hexdigest()==slot['sha256']
                figure_refs.append(ref)
    assert len(figure_refs)==len(set(figure_refs))==236
    assert {p.name for p in candidate.glob('*.png')}=={p.rsplit('/',1)[-1] for p in figure_refs}
    assert not any((ROOT/'data'/name).exists() for name in banks), 'chapter bank exists: refuse to overwrite publication'
    assert not any((DEST/ref.rsplit('/',1)[-1]).exists() for ref in figure_refs), 'chapter figure exists: refuse to overwrite publication'
    for ref in figure_refs:shutil.copyfile(candidate/ref.rsplit('/',1)[-1],DEST/ref.rsplit('/',1)[-1])
    for name in banks:shutil.copyfile(PREVIEW/'data'/name,ROOT/'data'/name)
    info={'source_pdf':'EXERCISE - HYDROCARBON.pdf','source_sha256':SHA,
          'chapter':'Chemistry|Hydrocarbons','source_id':'allen-pdf-hydrocarbons',
          'bank_files':banks,'question_counts':{'ex1':71,'ex2':47,'ex3':33},
          'total_questions':151,'stem_panels':sum(len(q['stem_panels']) for q in report['questions']),
          'option_panels':sum(sum(map(len,q['option_panels'].values())) for q in report['questions']),
          'total_figures':236,'desktop_mobile_preview_passed':True,
          'legacy_manifest_scope':'pdf-site-manifest.json tracks only its original 19-source corpus; this chapter is indexed separately.',
          'production_verified':False}
    (ROOT/'data/pdf-hydrocarbons-chapter-manifest.json').write_text(json.dumps(info,indent=2)+'\n')
    print(f'Published local chapter assets: 3 banks, 151 questions, 236 figures. Run Practice index --write and production checks separately.')

if __name__=='__main__':main()
