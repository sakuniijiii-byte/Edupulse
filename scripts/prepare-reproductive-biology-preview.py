#!/usr/bin/env python3
"""UNPUBLISHED Reproductive Health overlay; source glyph and print-grid checks.

Read every page render separately. The three key rows below were manually read
from PDF pp.4, 9, 12. Question text uses PDF glyphs, except printed table and
inline-option repairs. This does not certify all mathematical/medical answers.
"""
import hashlib
import json
import re
from pathlib import Path
import pymupdf
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/five-biology-review/reproductive-preview'
FILENAME='Botany  Zoology  Reproductive Health  Exercises  S.pdf'
KEY_ROWS=(
    ([3,2,4,2,3,1,1,2,4,1,2,3,3,2,2],[4,2,3,2,3,3,4,2,3,1,3,3,2,4,3],[1]),
    ([1,2,2,3,4,3,4,3,2,4,1,3,1,3,2],[2,3,2,2,1,1,3,1,3,1,2,3,2,3,4],[4,4,2]),
    ([3,3,4,4,3,4,3,4,2,1,3,3,3,3,2],[3,1,3,2,3,3,4,4,3,4,3,1]),
)
# (exercise, printed Q, part) -> (PDF page, x0,y0,x1,y1) in points.
FIGURES={
    (1,30,1):(4,61,175,293,335),
    (2,5,1):(5,62,722,292,757),
    (2,5,2):(5,311,122,548,275),
    (2,18,1):(6,330,590,545,745),
    (2,20,1):(7,50,359,292,542),
    (2,25,1):(8,77,229,292,310),
    (2,27,1):(8,77,590,292,724),
    (2,31,1):(9,80,356,290,485),
    (2,32,1):(9,331,137,546,285),
    (3,16,1):(11,119,448,220,521),
    (3,16,2):(11,89,524,292,656),
    (3,19,1):(11,467,350,546,417),
}
STEMS={
    (1,30):'Given below are four methods (A–D) and their modes of action (a–d) in achieving contraception. Select their correct matching from the four options that follow, using the printed table below.',
    (2,18):'Match List-I with List-II. Choose the correct answer using the printed table below.',
    (2,20):'Match List-I with List-II with respect to methods of contraception and their respective actions. See the printed table below.',
    (2,25):'Match List I with List II. Choose the correct answer using the printed columns below.',
    (2,27):'Match List-I with List-II using the printed table below.',
    (2,31):'Match List-I with List-II using the printed table below.',
    (2,32):'Match List-I with List-II relating to examples of IUDs and barriers, using the printed table below.',
    (3,16):'Identify the contraceptive device shown below as well as the related site of its implantation into a woman. Select the option with correct matching using the printed image and table.',
}
OVERRIDES={
    # Printed alternatives are four numbered table rows crossing the columns.
    (2,5):('Which of the following approaches does not give the defined action of contraceptive? Compare the four numbered rows in the two printed table panels.',
           ['Row (1)','Row (2)','Row (3)','Row (4)']),
    (2,22):('IUDs are small objects made up of plastic or copper that are inserted in the uterine cavity. Which of the following statements are correct about IUDs? (a) IUDs decrease phagocytosis of sperm within the uterus. (b) The released copper ions suppress the sperm motility. (c) IUDs do not make the cervix hostile to the sperm. (d) IUDs suppress the fertilization capacity of sperm. (e) The IUDs require surgical intervention for their insertion in the uterine cavity. Choose the most appropriate answer from the options given below:',
              ['(a), (d) and (e) only','(b) and (c) only','(b) and (d) only','(d) only']),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def compact(s):return ''.join(s.split())

def main():
    intake=json.loads((ROOT/'data/pdf-five-biology-intake.json').read_text())
    source=next(s for s in intake['sources'] if s['source_pdf']==FILENAME)
    raw=(ROOT/'source-pdfs'/FILENAME).read_bytes();assert sha(raw)==source['source_sha256']
    doc=pymupdf.open(stream=raw,filetype='pdf');assert len(doc)==12
    rows=[r for r in json.loads((ROOT/'.cache/five-biology-review/candidates.json').read_text()) if r['source_pdf']==FILENAME]
    assert len(rows)==91
    keys=[''.join(str(n) for group in groups for n in group) for groups in KEY_ROWS]
    assert list(map(len,keys))==[31,33,27]
    assert keys==[s['text_layer_key_candidate'] for s in source['sections']], 'printed grid differs from text-layer candidate'
    glyph_pages=[]
    for i,page in enumerate(doc,1):
        glyph=''.join(''.join(c['c'] for c in span['chars']) for b in page.get_text('rawdict')['blocks']
                      if b['type']==0 for line in b['lines'] for span in line['spans'])
        text=page.get_text();assert compact(glyph)==compact(text),(i,'rawdict/text mismatch')
        assert re.findall(r'\bBRH\d{3}\b',text)==[c for r in rows if r.get('continuation_pdf_page',r['pdf_page'])==i for c in r['publisher_codes']],(i,'code order')
        glyph_pages.append({'pdf_page':i,'glyph_sha256':sha(glyph.encode()),'text_sha256':sha(text.encode())})
    (DEST/'data').mkdir(parents=True,exist_ok=True)
    (DEST/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
    images={};by_question={}
    for (ex,n,part),(page,x0,y0,x1,y1) in FIGURES.items():
        row=next(r for r in rows if r['exercise']==f'ex{ex}' and r['printed_number']==n)
        assert row['pdf_page']==page
        path=DEST/f'images/pdf-figures/biology-reproductive-ex{ex}-q{n:03}-fig{part}.png'
        doc[page-1].get_pixmap(matrix=pymupdf.Matrix(4.2,4.2),clip=pymupdf.Rect(x0,y0,x1,y1),alpha=False).save(path)
        detail={'ref':'pdf-figures/'+path.name,'sha256':sha(path.read_bytes()),'pdf_page':page,
                'clip_points':[x0,y0,x1,y1],'part':part}
        images[(ex,n,part)]=detail;by_question.setdefault((ex,n),[]).append(detail)
    banks=[];reviews=[]
    for ex,section in enumerate(source['sections'],1):
        entries=[]
        for row in [r for r in rows if r['exercise']==f'ex{ex}']:
            n=row['printed_number'];code=row['publisher_codes'][0]
            stem,choices=OVERRIDES.get((ex,n),(row['stem_draft'],row['choices_draft']))
            if (ex,n) in STEMS:stem=STEMS[(ex,n)]
            assert stem and choices and len(choices)==4 and all(choices),(ex,n)
            assert row['answer_key_text_layer_candidate']==keys[ex-1][n-1]
            assert not any(x in stem+' '.join(choices) for x in ('$//','www.allen','ANSWER KEY')),(ex,n)
            a=int(keys[ex-1][n-1]);identifier=f'biology-reproductive-health-pdf-brh-ex{ex}-q{n:03}'
            figs=by_question.get((ex,n),[])
            entry={'id':identifier,'qKey':identifier,'no':n,'q':stem,'o':choices,
                   'a':a,'acceptedCorrect':[a-1],'c':'Reproductive Health',
                   'source':'allen-pdf-reproductive-health','section':f'ex{ex}',
                   'sourcePdf':FILENAME,'sourcePage':row['pdf_page'],'lockOrder':True,
                   'img':[x['ref'] for x in figs],'optionImages':[[],[],[],[]],
                   'note':f'Exercise {ex} · Q{n} · PDF p.{row["pdf_page"]} · {code}',
                   'pdfReviewComplete':False}
            entries.append(entry)
            reviews.append({'id':identifier,'code':code,'pdf_page':row['pdf_page'],
                            'continuation_pdf_page':row.get('continuation_pdf_page'),
                            'exercise':f'ex{ex}','printed_number':n,'key_from_rendered_grid':a,
                            'source_text_layer_sha256':sha(row['raw_text_layer_candidate'].encode()),
                            'stem_sha256':sha(stem.encode()),
                            'ordered_choices_sha256':[sha(c.encode()) for c in choices],
                            'figures':figs,
                            'review_scope':'PDF page inspected; printed layout kept in source crops' if figs else 'PDF page and glyph order inspected; not separately retyped'})
        assert len(entries)==section['printed_question_count']
        file=f'biology-reproductive-health-allen-pdf-brh-ex{ex}.json'
        bank={'sourceId':'allen-pdf-reproductive-health','sourceLabel':'ALLEN PDF · Reproductive Health',
              'exercise':f'ex{ex}','exerciseLabel':f'Exercise {ex}',
              'chapter':'Reproductive Health','subject':'Biology','sourcePdf':FILENAME,'questions':entries}
        (DEST/'data'/file).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
        banks.append(file)
    audit={'status':'SOURCE-PAGE AND PRINTED-KEY AUDIT; UNPUBLISHED PREVIEW',
           'source_pdf':FILENAME,'source_sha256':source['source_sha256'],
           'question_count':91,'section_counts':[31,33,27],
           'printed_key_transcription':keys,'independently_read_printed_key_cells':91,
           'page_rendered_review_scope':'PDF pp.1–12 inspected; question boundaries, split-page rows, tables and illustrations checked. Not 91 separate re-transcriptions.',
           'page_glyphs':glyph_pages,'banks':banks,'questions':reviews,'diagrams':list(images.values()),
           'all_math_proofread':False,'all_crops_visually_reviewed':False,'production_verified':False}
    (DEST/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    index=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    assert index['chapterCounts']['Biology|Reproductive Health']==0
    index['files']=sorted(index['files']+banks);index['chapterCounts']['Biology|Reproductive Health']=91
    (DEST/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
    print('UNPUBLISHED Reproductive Health preview: 91 rows, 364 choices, 12 crops, 3 independently read printed grids')
if __name__=='__main__':main()
