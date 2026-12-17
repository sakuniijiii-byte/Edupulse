#!/usr/bin/env python3
"""UNPUBLISHED Evolution Practice overlay; keyed to source PDF review checkpoint.

One-pass PDF page review and PDF raw-glyph alignment are not a separate human
retyping of 255 stems/choices. Do not treat this script as a publisher.
"""
import hashlib,json,re
from pathlib import Path
import pymupdf
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/five-biology-review/evolution-preview'
FILENAME='EXERCISE - ORIGIN AND EVOLUTION OF LIFE  (1).pdf'
# (exercise, question): (page, PDF-point rectangle). Preserve table axes.
TABLES={
    (1,66):(7,73,449,289,571),
    (2,21):(13,74,575,291,746),
    (2,33):(14,302,361,550,609),
    (3,100):(26,310,122,548,408),
}
STEMS={
    (1,66):'Match the following columns and find the correct combination using the printed columns below.',
    (2,21):'Match the hominids with their correct brain sizes. Select the correct option using the printed columns and combinations below.',
    (2,33):'Match List-I with List-II and choose the correct answer using the printed table below.',
    (3,100):'Which numbered row in the printed table gives one correct example each of convergent evolution and divergent evolution?',
}
OVERRIDES={
    (1,77):('The chance of elimination of genes from a small population is an example of:',
            ['selection pressure','speciation','adaptation','genetic drift']),
    (1,97):('Which of the following ancestors of man was fond of painting and weapons making?',
            ['Neanderthal man','Cromagnon man','Java man','Peking man']),
    (3,2):('Who completely dismissed the theory of spontaneous generation?',
           ['Louis Pasteur','Van Helmont','Lazzaro Spallanzani','Fransisco Redi']),
    (3,23):('In the experiment of Stanley Miller the temperature of water vapour was:',
            ['1200°C','1000°C','800°C','1500°C']),
    (3,86):('Man who first believed in immortality of soul was:',
            ['Neanderthal man','Cromagnon','Java man','Peking man']),
    (3,36):('(p+q)² = p² + 2pq + q² = 1 represents an equation used in:',
            ['Population genetics','Mendelian genetics','Biometrics','Molecular genetics']),
    (3,100):('Which numbered row in the printed table gives one correct example each of convergent evolution and divergent evolution?',
              ['Row (1)','Row (2)','Row (3)','Row (4)']),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def compact(s):return ''.join(s.split())
def main():
    intake=json.loads((ROOT/'data/pdf-five-biology-intake.json').read_text())
    source=next(s for s in intake['sources'] if s['source_pdf']==FILENAME)
    keycheck=json.loads((ROOT/'.cache/five-biology-review/evolution-review/key-checkpoint.json').read_text())
    raw=(ROOT/'source-pdfs'/FILENAME).read_bytes();assert sha(raw)==source['source_sha256']==keycheck['source_sha256']
    doc=pymupdf.open(stream=raw,filetype='pdf');assert len(doc)==28
    rows=[r for r in json.loads((ROOT/'.cache/five-biology-review/candidates.json').read_text()) if r['source_pdf']==FILENAME]
    assert len(rows)==255
    keys=[''.join(''.join(group.split()) for group in keycheck['printed_key_rows'][i]) for i in range(3)]
    assert list(map(len,keys))==[100,42,113]
    assert keys==[s['text_layer_key_candidate'] for s in source['sections']]
    glyphs=[]
    for i,p in enumerate(doc,1):
        text=p.get_text();rawchars=''.join(c['c'] for b in p.get_text('rawdict')['blocks'] if b['type']==0 for line in b['lines'] for span in line['spans'] for c in span['chars'])
        assert compact(text)==compact(rawchars),(i,'glyph/text mismatch')
        assert re.findall(r'\bEV\d{4}\b',text)==[c for r in rows if r['pdf_page']==i for c in r['publisher_codes']],(i,'printed code order')
        glyphs.append({'pdf_page':i,'glyph_sha256':sha(rawchars.encode()),'text_sha256':sha(text.encode())})
    (DEST/'data').mkdir(parents=True,exist_ok=True)
    (DEST/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
    figures={}
    for (ex,n),(page,*rect) in TABLES.items():
        row=next(r for r in rows if r['exercise']==f'ex{ex}' and r['printed_number']==n)
        assert row['pdf_page']==page
        path=DEST/f'images/pdf-figures/biology-evolution-ex{ex}-q{n:03}-table.png'
        doc[page-1].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(*rect),alpha=False).save(path)
        figures[(ex,n)]={'ref':'pdf-figures/'+path.name,'sha256':sha(path.read_bytes()),'pdf_page':page,'clip_points':rect}
    auditrows=[];names=[]
    for ex,sec in enumerate(source['sections'],1):
        qs=[]
        for row in [r for r in rows if r['exercise']==f'ex{ex}']:
            n=row['printed_number'];stem,choices=OVERRIDES.get((ex,n),(row['stem_draft'],row['choices_draft']))
            stem=STEMS.get((ex,n),stem)
            assert stem and choices and len(choices)==4 and all(choices),(ex,n)
            assert row['answer_key_text_layer_candidate']==keys[ex-1][n-1]
            assert not any(x in stem+' '.join(choices) for x in ('ANSWER KEY','www.allen')),(ex,n)
            a=int(keys[ex-1][n-1]);code=row['publisher_codes'][0]
            id=f'biology-evolution-pdf-ev-ex{ex}-q{n:03}'
            image=figures.get((ex,n));ref=[image['ref']] if image else []
            qs.append({'id':id,'qKey':id,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],
                       'c':'Evolution','source':'allen-pdf-evolution','section':f'ex{ex}',
                       'sourcePdf':FILENAME,'sourcePage':row['pdf_page'],'lockOrder':True,
                       'img':ref,'optionImages':[[],[],[],[]],
                       'note':f'Exercise {ex} · Q{n} · PDF p.{row["pdf_page"]} · {code}',
                       'pdfReviewComplete':False})
            auditrows.append({'id':id,'code':code,'exercise':f'ex{ex}','printed_number':n,'pdf_page':row['pdf_page'],
                              'key_from_rendered_grid':a,'source_text_layer_sha256':sha(row['raw_text_layer_candidate'].encode()),
                              'stem_sha256':sha(stem.encode()),'ordered_choices_sha256':[sha(o.encode()) for o in choices],
                              'figure':image,'layout_repaired':(ex,n) in OVERRIDES})
        assert len(qs)==sec['printed_question_count']
        name=f'biology-evolution-allen-pdf-ev-ex{ex}.json'
        bank={'sourceId':'allen-pdf-evolution','sourceLabel':'ALLEN PDF · Origin and Evolution of Life',
              'exercise':f'ex{ex}','exerciseLabel':f'Exercise {ex}',
              'chapter':'Evolution','subject':'Biology','sourcePdf':FILENAME,'questions':qs}
        (DEST/'data'/name).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n');names.append(name)
    audit={'status':'UNPUBLISHED SOURCE-KEY AND GLYPH CHECKPOINT','source_pdf':FILENAME,
           'source_sha256':sha(raw),'question_count':255,'section_counts':[100,42,113],
           'independently_read_printed_key_cells':255,'printed_key_transcription':keys,
           'page_glyphs':glyphs,'banks':names,'questions':auditrows,'diagrams':list(figures.values()),
           'source_review_scope':'All 28 rendered pages initially inspected; printed-grid cells checked; not all stems and choices separately retyped',
           'all_crops_visually_reviewed':False,'production_verified':False}
    (DEST/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    index=json.loads((ROOT/'data/practice-bank-index.json').read_text());assert index['chapterCounts']['Biology|Evolution']==0
    index['files']=sorted(index['files']+names);index['chapterCounts']['Biology|Evolution']=255
    (DEST/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
    print('UNPUBLISHED Evolution preview: 255 rows, 1020 choices, four table crops, printed keys aligned')
if __name__=='__main__':main()
