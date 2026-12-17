#!/usr/bin/env python3
"""Publish the source-locked 192-MCQ chapter AFTER section and combined previews.

The original 19-source PDF manifest remains unchanged. This chapter is found
through the Practice index; its own manifest records the publication boundary.
Never publish candidate spans or the Class 11 theory-only source as MCQs.
"""
import hashlib
import json
import shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SHA='408dd9866425fdd8f7c9950471b27e1aadce96edc1f9e315f4c1bde1e77d03ae'
SOURCE=ROOT/'source-pdfs/206_Inorganic_Chemistry_Principles_Related_To_Practical_Chemistr.pdf'
PREVIEW=ROOT/'.cache/practical-combined-preview'
ASSETS=ROOT/'images/pdf-figures'
SECTIONS=(('physical','crp',47,5),('inorganic','cpi',90,5),('organic','cro',55,25))

def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SHA
    intake=json.loads((ROOT/'data/pdf-practical-chemistry-intake.json').read_text())
    catalog=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    assert intake['class_12_sha256']==SHA and intake['class_12_exercise_questions']==192
    assert intake['independently_source_reviewed']==192 and intake['unreviewed']==0
    assert intake['published']==catalog['chapterCounts']['Chemistry|Principles Related to Practical Chemistry']==0
    assert intake['class_11_mcq_exercises']==0 and intake['duplicate_sha256']==SHA
    audits=[('physical',47,5),('inorganic',90,5),('organic',55,25),('combined',192,35)]
    for name,count,figs in audits:
        audit=json.loads((ROOT/f'.cache/practical-{name}-preview/browser-audit.json').read_text())
        assert audit['source']=='local unpublished overlay' and audit['errors']==[]
        assert [(v['width'],v['height'],v['rendered'],v['decodedFigures'],v['loaded']['normalized'],v['loaded']['count'])
                for v in audit['viewports']]==[(1280,900,count,figs,count,count),(390,844,count,figs,count,count)]
        assert len(audit['knownPreviewWarnings'])<=2
        assert all('tailwind is not defined' in s for s in audit['knownPreviewWarnings'])
    banks=[];refs={};seen=set();stems=0;choices=0
    for name,prefix,count,fig_count in SECTIONS:
        ledger=json.loads((ROOT/f'data/pdf-practical-{name}-source-review.json').read_text())
        assert ledger['source_sha256']==SHA and len(ledger['questions'])==count
        name_file=f'chemistry-practical-chemistry-allen-pdf-practical-{name}-ex1.json'
        public_name=f'chemistry-principles-related-to-practical-chemistry-allen-pdf-practical-{name}-ex1.json'
        bank=json.loads((PREVIEW/'data'/name_file).read_text());banks.append(public_name)
        assert len(bank['questions'])==count and bank['sourcePdf']==SOURCE.name
        section_refs=set()
        for n,(q,row) in enumerate(zip(bank['questions'],ledger['questions']),1):
            expected=f'chemistry-practical-chemistry-{prefix}-q{n}'
            assert q['id']==q['qKey']==row['id']==expected and expected not in seen
            seen.add(expected)
            assert q['q']==row['question_text'] and q['o']==[row['options'][label] for label in 'ABCD']
            assert q['a']=='ABCD'.index(row['printed_key'])+1 and q['acceptedCorrect']==[q['a']-1]
            assert q['sourcePage']==row['pdf_page'] and q['sourcePdf']==row['source_pdf']
            assert q['lockOrder'] is True and q['pdfReviewComplete'] is False
            assert len(q['optionImages'])==4
            assert q['img']==[f'pdf-figures/chemistry-practical-{name}-{p["file"]}' for p in row['stem_panels']]
            stems+=len(q['img'])
            for idx,label in enumerate('ABCD'):
                assert q['optionImages'][idx]==[
                    f'pdf-figures/chemistry-practical-{name}-{p["file"]}'
                    for p in row['option_panels'].get(label,[])]
                choices+=len(q['optionImages'][idx])
            panels=[(ref,p) for ref,p in zip(q['img'],row['stem_panels'])]+[
                (ref,p) for idx,label in enumerate('ABCD')
                for ref,p in zip(q['optionImages'][idx],row['option_panels'].get(label,[]))]
            for ref,p in panels:
                raw=(PREVIEW/'images'/ref).read_bytes()
                assert raw.startswith(b'\x89PNG\r\n\x1a\n') and hashlib.sha256(raw).hexdigest()==p['sha256']
                if ref in refs:assert refs[ref]==p['sha256']
                refs[ref]=p['sha256'];section_refs.add(ref)
        assert len(section_refs)==fig_count
    assert len(seen)==192 and len(refs)==35 and stems==17 and choices==21
    assert {p.name for p in (PREVIEW/'images/pdf-figures').glob('*.png')}=={r.split('/')[-1] for r in refs}
    assert not any((ROOT/'data'/name).exists() for name in banks),'chapter bank already published'
    assert not any((ROOT/'images'/r).exists() for r in refs),'chapter figure already published'
    assert not (ROOT/'data/pdf-practical-chemistry-chapter-manifest.json').exists(),'manifest already published'
    ASSETS.mkdir(parents=True,exist_ok=True)
    for ref in sorted(refs):shutil.copyfile(PREVIEW/'images'/ref,ROOT/'images'/ref)
    for section,(label,_,_,_) in enumerate(SECTIONS):
        preview_file=f'chemistry-practical-chemistry-allen-pdf-practical-{label}-ex1.json'
        shutil.copyfile(PREVIEW/'data'/preview_file,ROOT/'data'/banks[section])
    report={'source_pdf':SOURCE.name,'source_sha256':SHA,
        'chapter':'Chemistry|Principles Related to Practical Chemistry',
        'bank_files':banks,'section_counts':{'physical':47,'inorganic':90,'organic':55},
        'total_questions':192,'stem_panel_assignments':stems,'option_panel_assignments':choices,
        'unique_figures':35,'desktop_mobile_section_and_combined_preview_passed':True,
        'legacy_manifest_scope':'pdf-site-manifest.json tracks only its original 19-source corpus; this chapter is indexed separately.',
        'final_published_rows_independently_compared_to_print':False,
        'production_verified':False}
    (ROOT/'data/pdf-practical-chemistry-chapter-manifest.json').write_text(json.dumps(report,indent=2)+'\n')
    print('Published local Practical Chemistry: 192 questions, 3 banks, 35 unique images; regenerate index and verify deployment separately')
if __name__=='__main__':main()
