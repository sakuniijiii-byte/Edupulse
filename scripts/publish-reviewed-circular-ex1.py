#!/usr/bin/env python3
"""ONE-SHOT local publisher for Circular Motion Exercise I after preview review.

Never run when the bank exists. Earlier Exercise II/III banks are left intact;
their historical partial-release ledger remains a snapshot of that release.
"""
import hashlib,json,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PREVIEW=ROOT/'.cache/new-physics-review/circular-ex1-preview'
DATA=ROOT/'data'
NAME='physics-motion-in-a-plane-allen-pdf-circular-ex1.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
    assert not (DATA/NAME).exists(),'Already published; do not rerun'
    audit=json.loads((PREVIEW/'source-audit.json').read_text())
    browser=json.loads((PREVIEW/'browser-audit.json').read_text())
    old=json.loads((DATA/'pdf-circular-physics-partial-chapter-manifest.json').read_text())
    index=json.loads((DATA/'practice-bank-index.json').read_text())
    bank=json.loads((PREVIEW/'data'/NAME).read_text())
    staged=json.loads((PREVIEW/'data/practice-bank-index.json').read_text())
    assert audit['status'].startswith('UNPUBLISHED SOURCE-PAGE PREVIEW')
    assert audit['section_count']==64 and audit['hold_questions']==[]
    assert audit['source_sha256']==old['source_sha256']==sha((ROOT/'source-pdfs'/audit['source_pdf']).read_bytes())
    assert len(audit['questions'])==64 and len(audit['printed_key_transcription'])==64 and len(audit['figures'])==5
    assert browser['status'].startswith('UNPUBLISHED') and browser['errors']==[]
    assert [(v['width'],v['height'],v['loaded'],v['rendered'],v['decodedFigures']) for v in browser['viewports']]==[(1280,900,89,64,5),(390,844,89,64,5)]
    assert index['chapterCounts']['Physics|Motion in a Plane']==25
    assert NAME not in index['files'] and staged['files']==sorted(index['files']+[NAME])
    assert staged['chapterCounts']=={**index['chapterCounts'],'Physics|Motion in a Plane':89}
    assert old['total_questions']==25 and set(old['bank_files'])=={
      'physics-motion-in-a-plane-allen-pdf-circular-ex2.json',
      'physics-motion-in-a-plane-allen-pdf-circular-ex3.json'}
    assert bank['subject']=='Physics' and bank['chapter']=='Motion in a Plane' and bank['exercise']=='ex1'
    assert bank['sourcePdf']==audit['source_pdf'] and len(bank['questions'])==64
    rows={row['id']:row for row in audit['questions']};assert len(rows)==64
    refs={f['ref']:f['sha256'] for f in audit['figures']};assert len(refs)==5
    seen=set();used=0
    for n,q in enumerate(bank['questions'],1):
        r=rows[q['id']];assert q['id']==q['qKey'] and q['id'] not in seen;seen.add(q['id'])
        assert (q['no'],r['printed_number'],q['sourcePage'],r['pdf_page'])==(n,n,r['pdf_page'],r['pdf_page'])
        assert q['a']==r['printed_key']==audit['printed_key_transcription'][n-1]
        assert q['acceptedCorrect']==[q['a']-1] and len(q['o'])==4 and all(q['o'])
        assert sha(q['q'].encode())==r['stem_sha256']
        assert [sha(x.encode()) for x in q['o']]==r['ordered_choice_sha256']
        assert q['img']==([r['figure']['ref']] if r['figure'] else [])
        assert q['optionImages']==[[],[],[],[]] and q['lockOrder'] and not q['pdfReviewComplete']
        assert r['transcribed_from_print'] and q['section']=='ex1'
        used+=len(q['img'])
    assert len(seen)==64 and used==5
    for ref,digest in refs.items():
        raw=(PREVIEW/'images'/ref).read_bytes()
        assert raw.startswith(b'\x89PNG\r\n\x1a\n') and sha(raw)==digest
        assert not (ROOT/'images'/ref).exists()
    # All gates precede any write to tracked release files.
    for ref in refs:
        dst=ROOT/'images'/ref;dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(PREVIEW/'images'/ref,dst)
    shutil.copyfile(PREVIEW/'data'/NAME,DATA/NAME)
    # The earlier bank's label advertised a now-obsolete hold; card content stays unchanged.
    for filename in old['bank_files']:
        file=DATA/filename;other=json.loads(file.read_text())
        assert other['sourceLabel']=='ALLEN PDF · Circular Motion (Exercises II/III; Exercise I held)'
        other['sourceLabel']='ALLEN PDF · Circular Motion'
        file.write_text(json.dumps(other,ensure_ascii=False,indent=2)+'\n')
    shutil.copyfile(PREVIEW/'data/practice-bank-index.json',DATA/'practice-bank-index.json')
    audit.update(status='LOCALLY PUBLISHED EXERCISE I; production not verified',local_published=True,
                 local_browser_viewports=[1280,390],browser_rendered_per_viewport=64)
    (DATA/'pdf-circular-ex1-source-review.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    manifest={'source_pdf':audit['source_pdf'],'source_sha256':audit['source_sha256'],
      'chapter_counts':{'Physics|Motion in a Plane':89},'bank_files':[NAME],
      'previously_published_exercises':old['bank_files'],
      'new_questions':64,'new_ordered_choices':256,'printed_key_cells':64,
      'figure_files':refs,'figure_assignments':5,
      'source_review_file':'data/pdf-circular-ex1-source-review.json',
      'local_preview_passed':True,'production_verified':False,
      'source_oddities':{'26':'Alternative 2 is only the unit “m” in print; preserve it verbatim. Key 4 is 2 m.'},
      'scope':'Exercise I now locally released alongside the previously published Exercises II and III.'}
    (DATA/'pdf-circular-ex1-chapter-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Locally published Circular Motion Exercise I: 64 source-page-transcribed cards, 256 choices, 64 printed keys, 5 crops; chapter total 89')
if __name__=='__main__':main()
