#!/usr/bin/env python3
"""Prepare an UNPUBLISHED Microbes Practice overlay from the reviewed source pages.

Three answer grids below were transcribed from rendered PDF pp.6,11,13, not
copied from the text-layer parser. The glyph audit checks structural equality;
it is not a separate manual retyping of all 102 questions. Figure crops are
printed matching tables and checked from page renders. Never run this as a
publisher: it writes only to ignored scratch.
"""
import hashlib
import json
import re
from pathlib import Path
import pymupdf

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/five-biology-review/microbes-preview'
FILENAME='EXERCISE - MICROBES IN HUMAN WELFARE (1).pdf'
# Visually read, in printed row order (15/15/15/1; 15/15/4; 20/2).
PRINTED_KEYS=(
    ('433214113211134','231234422342414','314324222231124','3'),
    ('212433443311323','212243331144122','3412'),
    ('42342422131412242434','21'),
)
# Printed table panels in PDF points (page, x0, y0, x1, y1).
TABLES={
    (1,31):(4,302,320,546,397),
    (2,3):(7,55,476,292,652),
    (2,4):(7,310,160,545,370),
    (2,7):(8,76,136,274,239),
    (2,16):(8,325,545,545,643),
    (2,23):(9,325,244,545,398),
    (2,26):(10,54,107,284,360),
    (2,28):(10,53,639,292,765),
    (3,9):(12,326,246,545,341),
    (3,10):(12,325,458,545,557),
}
# These are the exact opening clauses before the flattened matching/table text;
# the rendered table crop supplies the full labelled columns.
STEMS={
    (1,31):'Read the following statement having two blanks (A and B): "A drug used for ____(A)___ patients is obtained from a species of the organism ____(B)____." The one correct option for the two blanks is shown below.',
    (2,3):'Match the following list of microbes and their importance using the printed table below.',
    (2,4):'Which of the following is wrongly matched in the printed table below?',
    (2,7):'Match Column-I with Column-II and select the correct option using the codes in the printed table below.',
    (2,16):'Match the following organisms with the products they produce, using the printed table below.',
    (2,23):'Match the following columns and select the correct option using the printed table below.',
    (2,26):'Match the following columns and select the correct option using the printed table below.',
    (2,28):'Match List-I with List-II using the printed table below.',
    (3,9):'Match the following using the printed table below.',
    (3,10):'Match the following using the printed table below.',
}
OVERRIDES={
    (1,5):('Which of the following Microorganisms use for swisss cheese:',
           ['Propionibacterium','Geotrichum','Penicillium','Streptococcus']),
    (2,12):('Biochemical Oxygen Demand (BOD) may not be a good index for pollution for water bodies receiving effluents from:',
            ['Petroleum industry','Sugar industry','Domestic sewage','Dairy industry']),
    (1,14):('The technology of biogas production was developed in India mainly due to the efforts of',
            ['IARI','KVIC','both (1) and (2)','WHO']),
    # Keep the printed table itself visible; its four numbered rows are the
    # choices, and repeating the damaged PDF glyphs in prose is misleading.
    (2,4):('Which of the following is wrongly matched in the printed table below?',
           ['Row (1)','Row (2)','Row (3)','Row (4)']),
}

def sha(b):return hashlib.sha256(b).hexdigest()
def compact(s):return ''.join(s.split())

def main():
    intake=json.loads((ROOT/'data/pdf-five-biology-intake.json').read_text())
    source=next(s for s in intake['sources'] if s['source_pdf']==FILENAME)
    raw=(ROOT/'source-pdfs'/FILENAME).read_bytes()
    assert sha(raw)==source['source_sha256']
    doc=pymupdf.open(stream=raw,filetype='pdf');assert len(doc)==13
    rows=[r for r in json.loads((ROOT/'.cache/five-biology-review/candidates.json').read_text()) if r['source_pdf']==FILENAME]
    assert len(rows)==102
    keys=[''.join(parts) for parts in PRINTED_KEYS]
    assert list(map(len,keys))==[46,34,22]
    assert keys==[s['text_layer_key_candidate'] for s in source['sections']], 'independent printed key transcription disagrees with PDF text layer'
    assert all(r['answer_key_text_layer_candidate']==keys[int(r['exercise'][-1])-1][r['printed_number']-1] for r in rows)
    # This cross-check proves the candidate text came from PDF glyphs and that
    # exactly one printed number/code belongs to each question; it is not OCR.
    glyph_pages=[]
    for i,page in enumerate(doc,1):
        glyph=''.join(''.join(ch['c'] for ch in span['chars']) for block in page.get_text('rawdict')['blocks']
                      if block['type']==0 for line in block['lines'] for span in line['spans'])
        text=page.get_text()
        assert compact(glyph)==compact(text),(i,'rawdict/text mismatch')
        assert re.findall(r'\bMH\d{4}\b',text)==[c for r in rows if r['pdf_page']==i for c in r['publisher_codes']],(i,'code order')
        glyph_pages.append({'pdf_page':i,'glyph_sha256':sha(glyph.encode()),'text_sha256':sha(text.encode())})
    (DEST/'data').mkdir(parents=True,exist_ok=True)
    (DEST/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
    images={};banks=[];reviews=[]
    for (ex,n),(page,x0,y0,x1,y1) in TABLES.items():
        row=next(r for r in rows if r['exercise']==f'ex{ex}' and r['printed_number']==n)
        assert row['pdf_page']==page
        path=DEST/f'images/pdf-figures/biology-microbes-ex{ex}-q{n:03}-table.png'
        doc[page-1].get_pixmap(matrix=pymupdf.Matrix(4.2,4.2),clip=pymupdf.Rect(x0,y0,x1,y1),alpha=False).save(path)
        images[(ex,n)]={'ref':'pdf-figures/'+path.name,'sha256':sha(path.read_bytes()),
                        'pdf_page':page,'clip_points':[x0,y0,x1,y1]}
    for ex,section in enumerate(source['sections'],1):
        entries=[]
        for row in [r for r in rows if r['exercise']==f'ex{ex}']:
            n=row['printed_number'];code=row['publisher_codes'][0];assert row['choices_draft'] or (ex,n) in OVERRIDES
            stem,choices=OVERRIDES.get((ex,n),(row['stem_draft'],row['choices_draft']))
            if (ex,n) in STEMS and (ex,n) not in OVERRIDES:stem=STEMS[(ex,n)]
            assert stem and len(choices)==4 and all(choices),(ex,n)
            assert not any(x in stem+' '.join(choices) for x in ('$//','www.allen','ANSWER KEY'))
            a=int(keys[ex-1][n-1]);identifier=f'biology-microbes-in-human-welfare-pdf-mh-ex{ex}-q{n:03}'
            img=[images[(ex,n)]['ref']] if (ex,n) in images else []
            entry={'id':identifier,'qKey':identifier,'no':n,'q':stem,'o':choices,
                   'a':a,'acceptedCorrect':[a-1],'c':'Microbes in Human Welfare',
                   'source':'allen-pdf-microbes-in-human-welfare','section':f'ex{ex}',
                   'sourcePdf':FILENAME,'sourcePage':row['pdf_page'],'lockOrder':True,
                   'img':img,'optionImages':[[],[],[],[]],
                   'note':f'Exercise {ex} · Q{n} · PDF p.{row["pdf_page"]} · {code}',
                   'pdfReviewComplete':False}
            entries.append(entry)
            reviews.append({'id':identifier,'code':code,'pdf_page':row['pdf_page'],'exercise':f'ex{ex}',
                            'printed_number':n,'key_from_rendered_grid':a,
                            'source_text_layer_sha256':sha(row['raw_text_layer_candidate'].encode()),
                            'stem_sha256':sha(stem.encode()),
                            'ordered_choices_sha256':[sha(c.encode()) for c in choices],
                            'table_crop':images.get((ex,n)),
                            'review_scope':'PDF glyph order and source-page render inspected; matching-table layout repaired' if (ex,n) in TABLES else 'PDF glyph order and source-page render inspected; not separately retyped'})
        assert len(entries)==section['printed_question_count']
        file=f'biology-microbes-in-human-welfare-allen-pdf-mh-ex{ex}.json'
        bank={'sourceId':'allen-pdf-microbes-in-human-welfare',
              'sourceLabel':'ALLEN PDF · Microbes in Human Welfare','exercise':f'ex{ex}',
              'exerciseLabel':f'Exercise {ex}','chapter':'Microbes in Human Welfare',
              'subject':'Biology','sourcePdf':FILENAME,'questions':entries}
        (DEST/'data'/file).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
        banks.append(file)
    audit={'status':'SOURCE-PAGE AND PRINTED-KEY AUDIT; UNPUBLISHED PREVIEW',
           'source_pdf':FILENAME,'source_sha256':source['source_sha256'],
           'question_count':102,'section_counts':[46,34,22],
           'printed_key_transcription':keys,'independently_read_printed_key_cells':102,
           'page_rendered_review_scope':'PDF pp.2–13 visually inspected for question boundaries, page furniture and matching/choice layout. This is not 102 separately retyped rows.',
           'page_glyphs':glyph_pages,'banks':banks,'questions':reviews,
           'diagrams':list(images.values()),'all_math_proofread':False,
           'all_crops_visually_reviewed':False,'production_verified':False}
    (DEST/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    index=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    assert index['chapterCounts']['Biology|Microbes in Human Welfare']==0
    index['files']=sorted(index['files']+banks)
    index['chapterCounts']['Biology|Microbes in Human Welfare']=102
    (DEST/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
    print(f'UNPUBLISHED Microbes preview: {len(reviews)} rows, {sum(len(x["o"]) for x in [q for f in banks for q in json.loads((DEST/"data"/f).read_text())["questions"]])} choices, {len(images)} table crops; three independently read printed grids match text layer')

if __name__=='__main__': main()
