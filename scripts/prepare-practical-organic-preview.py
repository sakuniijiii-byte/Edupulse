#!/usr/bin/env python3
"""Create a strictly local unpublished 55-MCQ organic-section Practice overlay."""
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REVIEW=ROOT/'data/pdf-practical-organic-source-review.json'
SOURCE=ROOT/'source-pdfs/206_Inorganic_Chemistry_Principles_Related_To_Practical_Chemistr.pdf'
SHA='408dd9866425fdd8f7c9950471b27e1aadce96edc1f9e315f4c1bde1e77d03ae'
CROPS=ROOT/'review-assets/practical-organic'
DEST=ROOT/'.cache/practical-organic-preview'
CHAPTER='Principles Related to Practical Chemistry'
SLUG='chemistry-principles-related-to-practical-chemistry'
BANK='chemistry-practical-chemistry-allen-pdf-practical-organic-ex1.json'

def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SHA
    ledger=json.loads(REVIEW.read_text())
    assert ledger['source_sha256']==SHA and ledger['source_reviewed_stems_and_options']==55
    assert ledger['unique_reviewed_panels']==25 and len(ledger['questions'])==55
    catalog=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    assert catalog['chapterCounts']['Chemistry|'+CHAPTER]==0 and BANK not in catalog['files']
    manifest=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
    assert SLUG not in manifest['chapters']
    (DEST/'data').mkdir(parents=True,exist_ok=True)
    (DEST/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
    questions=[];figures=set()
    for n,row in enumerate(ledger['questions'],1):
        assert row['id']==f'chemistry-practical-chemistry-cro-q{n}'
        assert row['review_status']=='compared_with_rendered_print'
        assert row['printed_key'] in 'ABCD' and row['source_sha256']==SHA
        assert len(row['options'])==4 and all(
            row['options'][k].strip() or row['option_panels'].get(k) for k in 'ABCD')
        images=[]
        for p in row['stem_panels']:
            assert p['visual_review_status']=='compared_with_rendered_pdf_page'
            raw=(CROPS/p['file']).read_bytes()
            assert hashlib.sha256(raw).hexdigest()==p['sha256']
            filename='chemistry-practical-organic-'+p['file']
            figures.add(filename)
            (DEST/'images/pdf-figures'/filename).write_bytes(raw)
            images.append('pdf-figures/'+filename)
        options_images=[]
        for label in 'ABCD':
            image_refs=[]
            for p in row['option_panels'].get(label,[]):
                assert p['slot']==label and p['visual_review_status']=='compared_with_rendered_pdf_page'
                raw=(CROPS/p['file']).read_bytes()
                assert hashlib.sha256(raw).hexdigest()==p['sha256']
                filename='chemistry-practical-organic-'+p['file']
                figures.add(filename)
                (DEST/'images/pdf-figures'/filename).write_bytes(raw)
                image_refs.append('pdf-figures/'+filename)
            options_images.append(image_refs)
        questions.append({'id':row['id'],'qKey':row['id'],'no':n,
            'q':row['question_text'],'o':[row['options'][k] for k in 'ABCD'],
            'a':'ABCD'.index(row['printed_key'])+1,
            'acceptedCorrect':['ABCD'.index(row['printed_key'])],
            'c':CHAPTER,'source':'allen-pdf-practical-organic','section':'organic',
            'sourcePdf':SOURCE.name,'sourcePage':row['pdf_page'],'lockOrder':True,
            'img':images,'optionImages':options_images,
            'note':f'Organic Chemistry · Q{n} · p.{row["printed_page"]}',
            'pdfReviewComplete':False})
    assert len(figures)==25
    bank={'sourceId':'allen-pdf-practical-organic','sourceLabel':'ALLEN PDF · Practical Chemistry (Organic)',
          'exercise':'ex1','exerciseLabel':'Organic Chemistry · MCQs',
          'chapter':CHAPTER,'subject':'Chemistry','sourcePdf':SOURCE.name,'questions':questions}
    (DEST/'data'/BANK).write_text(json.dumps(bank,ensure_ascii=False,separators=(',',':'))+'\n')
    catalog['files'].append(BANK);catalog['files'].sort()
    catalog['chapterCounts']['Chemistry|'+CHAPTER]=55
    (DEST/'data/practice-bank-index.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n')
    manifest['chapters'][SLUG]=[{'file':BANK,'source':'allen-pdf-practical-organic',
        'ex':'ex1','count':55,'pdf':SOURCE.name,'figures':25}]
    (DEST/'data/pdf-site-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Unpublished organic-section overlay: 55 reviewed MCQs, 25 panels; all 192 source-reviewed; public banks unchanged')
if __name__=='__main__':main()
