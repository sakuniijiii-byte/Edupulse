#!/usr/bin/env python3
"""One-shot publication of source-audited Biology PDFs after dual viewport preview.

Fail closed on any missing source, mismatched row, incomplete key transcription,
missing image, browser error, or an already-published bank. Do not rerun after
publication; audits and source hash are separately checked by the release test.
"""
import hashlib
import json
import shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/cell-biology-preview'
DATA=ROOT/'data'
IMAGES=ROOT/'images/pdf-figures'
CHAPTERS={'Biology|Cell Cycle and Cell Division':152,'Biology|Cell: The Unit of Life':192}

def digest(b):return hashlib.sha256(b).hexdigest()

def main():
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    assert all(index['chapterCounts'][c]==0 for c in CHAPTERS)
    source=json.loads((DATA/'pdf-cell-biology-source-review.json').read_text())
    grid=json.loads((DATA/'pdf-cell-biology-answer-grid-review.json').read_text())
    intake=json.loads((DATA/'pdf-cell-biology-intake.json').read_text())
    browser=json.loads((DEST/'browser-audit.json').read_text())
    assert source['question_count']==344 and source['pdf_pages_glyph_checked']==42
    assert source['section_counts']==[55,57,40,70,52,70]
    assert source['independently_transcribed_printed_key_cells']==grid['independently_transcribed_printed_key_cells']==344
    assert source['figure_assignments']==17 and len(source['diagram_files'])==13
    assert len(source['questions'])==344 and len({q['code'] for q in source['questions']})==344
    assert len(source['page_glyphs'])==42 and source['local_publication_verified'] is False and source['production_verified'] is False
    assert browser['errors']==[] and len(browser['viewports'])==2
    assert [(v['width'],v['height'],[q['rendered'] for q in v['chapters']],v['decodedFigures'])
            for v in browser['viewports']]==[(1280,900,[152,192],13),(390,844,[152,192],13)]
    assert browser['source'].startswith('local unpublished candidate overlay')
    for filename,sha in source['sources'].items():
        assert digest((ROOT/'source-pdfs'/filename).read_bytes())==sha==grid['source_sha256'][filename]
    audit={r['code']:r for r in source['questions']};assert all(r['source_verified'] for r in audit.values())
    preview_files=sorted((DEST/'data').glob('biology-cell-*-allen-pdf-*-ex[123].json'))
    assert len(preview_files)==6
    banks=[];assignments=0;seen=set()
    for file in preview_files:
        assert not (DATA/file.name).exists(),file.name
        bank=json.loads(file.read_text());assert bank['chapter'] in {c.split('|')[1] for c in CHAPTERS}
        assert bank['exercise'] in ('ex1','ex2','ex3')
        for q in bank['questions']:
            code=q['note'].split(' · ')[-1];r=audit[code]
            assert q['id']==q['qKey'] and q['id'] not in seen;seen.add(q['id'])
            assert q['sourcePdf']==r['pdf_source'] and q['sourcePage']==r['pdf_page']
            assert q['no']==r['printed_no'] and q['section']=='ex'+str(r['exercise'])
            assert digest(q['q'].encode())==r['stem_sha256']
            assert len(q['o'])==4 and [digest(x.encode()) for x in q['o']]==r['ordered_choices_sha256']
            assert q['a']=='ABCD'.index(r['printed_key'])+1 and q['acceptedCorrect']==[q['a']-1]
            assert q['img']==r['figure_refs'] and q['lockOrder'] is True and q['pdfReviewComplete'] is False
            assert q['optionImages']==[[],[],[],[]]
            assignments+=len(q['img'])
        banks.append(file.name)
    assert len(seen)==344 and assignments==17
    for ref,expected in source['diagram_files'].items():
        assert not (ROOT/'images'/ref).exists(),ref
        raw=(DEST/'images'/ref).read_bytes()
        assert digest(raw)==expected and raw.startswith(b'\x89PNG\r\n\x1a\n')
    assert not (DATA/'pdf-cell-biology-chapter-manifest.json').exists()
    assert not any(b in index['files'] for b in banks)
    IMAGES.mkdir(parents=True,exist_ok=True)
    for ref in sorted(source['diagram_files']):shutil.copyfile(DEST/'images'/ref,ROOT/'images'/ref)
    for file in preview_files:shutil.copyfile(file,DATA/file.name)
    source['local_publication_verified']=True
    (DATA/'pdf-cell-biology-source-review.json').write_text(json.dumps(source,ensure_ascii=False,indent=2)+'\n')
    intake['status']='LOCAL PUBLICATION — 344 source-glyph-audited MCQs; production deployment not yet verified'
    intake['published']=344
    intake['public_chapter_counts']=CHAPTERS
    intake['source_glyphs_and_row_boundaries_checked']=344
    intake['independently_transcribed_printed_key_cells']=344
    intake['publication_status']='local banks published; production deployment not yet verified'
    intake['caution']='Digitally typeset PDF glyphs and all row boundaries were audited; six printed answer grids and figure/table layout exceptions were visually checked. This is not a separate human re-transcription of all 344 MCQs; production deployment still needs independent live checks.'
    for section in intake['source_files']:
        section['published']=CHAPTERS[section['chapter']]
        section['source_glyphs_and_row_boundaries_checked']=CHAPTERS[section['chapter']]
        for row in section['sections']:
            row['published_questions']=row['printed_question_count']
            row['source_glyphs_and_row_boundaries_checked']=row['printed_question_count']
            row['independently_checked_printed_key_cells']=row['printed_question_count']
    (DATA/'pdf-cell-biology-intake.json').write_text(json.dumps(intake,ensure_ascii=False,indent=2)+'\n')
    manifest={'chapter_counts':CHAPTERS,'bank_files':banks,'source_sha256':source['sources'],
       'total_questions':344,'ordered_choice_slots':1376,'independently_transcribed_printed_key_cells':344,
       'source_glyphs_and_row_boundaries_checked':344,
       'review_method':source['method'],
       'unique_diagram_crops':13,'diagram_assignments':17,
       'desktop_mobile_combined_preview_passed':True,'production_verified':False,
       'legacy_manifest_scope':'The original PDF-site manifest tracks its 19-source corpus; these six Biology exercise banks are indexed separately.'}
    (DATA/'pdf-cell-biology-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Local Biology publication: 344 MCQs, 6 banks, 13 PNG crops, 17 assignments; regenerate Practice catalog and verify production')
if __name__=='__main__':main()
