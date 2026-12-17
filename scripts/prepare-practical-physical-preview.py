#!/usr/bin/env python3
"""Create a strictly local unpublished 47-MCQ physical-section Practice overlay."""
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REVIEW=ROOT/'data/pdf-practical-physical-source-review.json'
SOURCE=ROOT/'source-pdfs/206_Inorganic_Chemistry_Principles_Related_To_Practical_Chemistr.pdf'
SHA='408dd9866425fdd8f7c9950471b27e1aadce96edc1f9e315f4c1bde1e77d03ae'
CROPS=ROOT/'review-assets/practical-physical'
DEST=ROOT/'.cache/practical-physical-preview'
CHAPTER='Principles Related to Practical Chemistry'
SLUG='chemistry-principles-related-to-practical-chemistry'
BANK='chemistry-practical-chemistry-allen-pdf-practical-physical-ex1.json'

def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SHA
    ledger=json.loads(REVIEW.read_text())
    assert ledger['source_sha256']==SHA and ledger['fully_text_reviewed']==47
    assert ledger['stem_panels_visually_reviewed']==5 and len(ledger['questions'])==47
    catalog=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    assert catalog['chapterCounts']['Chemistry|'+CHAPTER]==0 and BANK not in catalog['files']
    manifest=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
    assert SLUG not in manifest['chapters']
    (DEST/'data').mkdir(parents=True,exist_ok=True)
    (DEST/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
    questions=[];figures=set()
    for n,row in enumerate(ledger['questions'],1):
        assert row['id']==f'chemistry-practical-chemistry-crp-q{n}'
        assert row['text_review_status']=='stem_and_four_ordered_choices_compared_with_rendered_print'
        assert row['printed_key'] in 'ABCD' and row['source_sha256']==SHA
        assert len(row['options'])==4 and all(row['options'][k].strip() for k in 'ABCD')
        images=[]
        for p in row['stem_panels']:
            assert p['visual_review_status']=='compared_with_rendered_pdf_page'
            raw=(CROPS/p['file']).read_bytes()
            assert hashlib.sha256(raw).hexdigest()==p['sha256']
            filename='chemistry-practical-physical-'+p['file']
            assert filename not in figures;figures.add(filename)
            (DEST/'images/pdf-figures'/filename).write_bytes(raw)
            images.append('pdf-figures/'+filename)
        questions.append({'id':row['id'],'qKey':row['id'],'no':n,
            'q':row['question_text'],'o':[row['options'][k] for k in 'ABCD'],
            'a':'ABCD'.index(row['printed_key'])+1,
            'acceptedCorrect':['ABCD'.index(row['printed_key'])],
            'c':CHAPTER,'source':'allen-pdf-practical-physical','section':'physical',
            'sourcePdf':SOURCE.name,'sourcePage':row['pdf_page'],'lockOrder':True,
            'img':images,'optionImages':[[],[],[],[]],
            'note':f'Physical Chemistry · Q{n} · p.{row["printed_page"]}',
            'pdfReviewComplete':False})
    assert len(figures)==5
    bank={'sourceId':'allen-pdf-practical-physical','sourceLabel':'ALLEN PDF · Practical Chemistry (Physical)',
          'exercise':'ex1','exerciseLabel':'Physical Chemistry · MCQs',
          'chapter':CHAPTER,'subject':'Chemistry','sourcePdf':SOURCE.name,'questions':questions}
    (DEST/'data'/BANK).write_text(json.dumps(bank,ensure_ascii=False,separators=(',',':'))+'\n')
    catalog['files'].append(BANK);catalog['files'].sort()
    catalog['chapterCounts']['Chemistry|'+CHAPTER]=47
    (DEST/'data/practice-bank-index.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n')
    manifest['chapters'][SLUG]=[{'file':BANK,'source':'allen-pdf-practical-physical',
        'ex':'ex1','count':47,'pdf':SOURCE.name,'figures':5}]
    (DEST/'data/pdf-site-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print('Unpublished physical-section overlay: 47 reviewed MCQs, 5 diagrams; other 145 still unreviewed; public banks unchanged')
if __name__=='__main__':main()
