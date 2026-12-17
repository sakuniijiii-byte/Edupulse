#!/usr/bin/env python3
"""UNPUBLISHED Biology (not Chemistry) Biomolecules PDF overlay.

The independently read printed key is in review-biology-biomolecules-keys.py.
PDF page inspection and raw glyph comparisons do not represent independently
retyping every one of the 179 stems or testing the scientific correctness of
printed keys. Never run this script as a publisher.
"""
import hashlib,json,re
from pathlib import Path
import pymupdf
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/five-biology-review/biology-biomolecules-preview'
FILENAME='BIOMOLECULES.pdf'
FIGS={
 (2,5,1):(5,98,586,290,743), (2,5,2):(5,307,120,543,335),
 (2,7,1):(5,302,591,545,686), (2,8,1):(6,133,133,203,189),
 (2,11,1):(6,77,599,286,736), (2,24,1):(7,77,590,280,761),
 (2,35,1):(8,77,557,292,662), (2,41,1):(8,305,546,546,650),
 (3,9,1):(11,77,678,129,727), (3,20,1):(12,77,372,218,660),
 (3,30,1):(13,76,399,269,473), (3,30,2):(13,72,513,293,645),
 (3,40,1):(14,127,676,208,757), (3,41,1):(14,335,271,550,418),
 (3,44,1):(15,80,261,227,394), (3,45,1):(15,81,478,230,609),
 (3,59,1):(16,135,573,216,631), (3,60,1):(16,73,686,289,759),
 (3,65,1):(16,331,541,548,654), (3,66,1):(17,75,86,205,219),
}
STEMS={
 (2,5):'The figure below shows an enzyme-catalysed conversion. Which numbered row in the printed table correctly identifies A, B, C and D?',
 (2,7):'Which of the following structural formulae is correctly identified with its related function? See structures A and B below.',
 (2,8):'The curve below shows enzymatic activity under one of the conditions pH, temperature or substrate concentration. What are the x- and y-axes, respectively?',
 (2,11):'Which of A–D in the printed structural formula table represents a basic amino acid?',
 (2,24):'Which of the following describes the printed reaction-energy graph correctly?',
 (2,35):'Match the four items using the printed columns below.',
 (2,41):'Match List-I with List-II using the printed table below.',
 (3,9):'This amino acid structure is shown below. Which amino acid is it?',
 (3,20):'Which of the four numbered structures in the source image represents ribose?',
 (3,30):'The diagram depicts enzyme inhibition. Which numbered row correctly matches the type of inhibition, substrate and inhibitor? See both source panels.',
 (3,40):'Which conclusion is supported by the printed graph of enzyme activity versus pH?',
 (3,41):'Match the example with the type of cofactor using the printed table below.',
 (3,44):'Which of the following statements about the labelled reaction-energy graph is correct?',
 (3,45):'If the product energy P becomes higher than the substrate energy S in the printed graph, which statement would not apply?',
 (3,59):'Which amino acid does the printed structure represent?',
 (3,60):'Which carbohydrate does the printed structure represent?',
 (3,65):'In the printed phosphofructokinase diagram, identify A and B, respectively.',
 (3,66):'The graph shows substrate concentration versus enzyme activity. If Kₘ shifts from Kₘ to Kₘ′, which conclusion follows?',
}
OVERRIDES={
 (1,10):('All lipids are –',['Composed of fatty acids','Triglycerides','Insoluble in water','All the above']),
 (2,5):(STEMS[(2,5)],['Row (1)','Row (2)','Row (3)','Row (4)']),
 (2,8):(STEMS[(2,8)],['Enzymatic activity; pH','Temperature; enzyme activity','Substrate concentration; enzyme activity','Enzymatic activity; temperature']),
 (3,20):(STEMS[(3,20)],['Structure (1)','Structure (2)','Structure (3)','Structure (4)']),
 (3,29):('Catalytic activity is lost when the cofactor is removed from an enzyme. Which statements explain this? (a) Cofactors form one or more coordination bonds with enzymes. (b) Cofactors play a crucial role in catalytic activity. (c) Cofactors are not made up of proteins. (d) Cofactors show permanent association with enzymes.',
          ['(a) and (d)','Only (b)','(b) and (c)','(a), (b) and (c)']),
 (3,30):(STEMS[(3,30)],['Row (1)','Row (2)','Row (3)','Row (4)']),
}
# When the extractor flattened the next exam's header into the previous option,
# strip only the suffix, not scientific text. Extra page-footer glyphs are next.
SUFFIXES=(r'\s+TG: @Chalnaayaaar(?:\s+TG: @Chalnaayaaar)*$',
          r'\s+(?:Re-)?AIPMT(?:-Mains)?(?: \(Pre\.\))?(?: \d{4})?$',
          r'\s+NEET(?:-I|-II|-UG| \(UG\))?(?: \(UG\))?(?: \d{4})?(?: \(Odisha\)| \(COVID-19\))?$',
          r'\s+RE-NEET \(UG\) \d{4}$',
          r'\s+(?i:Exercise - (?:I|III))(?: Master Your Understanding)?$')
def sha(b):return hashlib.sha256(b).hexdigest()
def compact(s):return ''.join(s.split())
def main():
    intake=json.loads((ROOT/'data/pdf-five-biology-intake.json').read_text());source=next(s for s in intake['sources'] if s['source_pdf']==FILENAME)
    printed=json.loads((ROOT/'.cache/five-biology-review/biology-biomolecules-review/key-checkpoint.json').read_text())
    raw=(ROOT/'source-pdfs'/FILENAME).read_bytes();assert sha(raw)==source['source_sha256']==printed['source_sha256']
    doc=pymupdf.open(stream=raw,filetype='pdf');assert len(doc)==18
    rows=[r for r in json.loads((ROOT/'.cache/five-biology-review/candidates.json').read_text()) if r['source_pdf']==FILENAME]
    assert len(rows)==179 and list(map(len,printed['keys_in_question_order']))==[62,50,67]
    glyphs=[]
    for i,page in enumerate(doc,1):
        text=page.get_text();chars=''.join(c['c'] for b in page.get_text('rawdict')['blocks'] if b['type']==0 for l in b['lines'] for s in l['spans'] for c in s['chars'])
        assert compact(chars)==compact(text),(i,'raw glyph mismatch')
        glyphs.append({'pdf_page':i,'glyph_sha256':sha(chars.encode()),'text_sha256':sha(text.encode())})
    (DEST/'data').mkdir(parents=True,exist_ok=True);(DEST/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
    figs={};byquestion={}
    for (ex,n,part),(p,*rect) in FIGS.items():
        r=next(r for r in rows if r['exercise']==f'ex{ex}' and r['printed_number']==n)
        assert r['pdf_page']==p
        path=DEST/f'images/pdf-figures/biology-biomolecules-ex{ex}-q{n:03}-fig{part}.png'
        doc[p-1].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(*rect),alpha=False).save(path)
        item={'ref':'pdf-figures/'+path.name,'pdf_page':p,'clip_points':rect,'sha256':sha(path.read_bytes())}
        figs[(ex,n,part)]=item;byquestion.setdefault((ex,n),[]).append(item)
    names=[];audits=[];cleaned=[]
    for ex,section in enumerate(source['sections'],1):
        questions=[]
        for r in [r for r in rows if r['exercise']==f'ex{ex}']:
            n=r['printed_number'];stem,choices=OVERRIDES.get((ex,n),(r['stem_draft'],r['choices_draft']))
            stem=STEMS.get((ex,n),stem)
            assert stem and choices and len(choices)==4 and all(choices),(ex,n)
            # Repair PDF's private-use glyph mapping to Greek letters.
            replace=lambda s:s.replace('\uf061','α').replace('\uf062','β').replace('\uf067','γ').replace('','α')
            stem=replace(stem);choices=[replace(c) for c in choices]
            for i,c in enumerate(choices):
                original=c
                for pat in SUFFIXES:c=re.sub(pat,'',c).strip()
                choices[i]=c
                if c!=original:cleaned.append((ex,n,i+1,original,c))
            # Specific cross-column bleed-through from the next graphic/header.
            if (ex,n)==(2,18):choices[3]=choices[3].split(' x-axis y-axis')[0]
            if (ex,n)==(3,42):choices[3]=choices[3].split(' Enzyme activity pH')[0]
            if (ex,n)==(3,65):choices[3]=choices[3].split(' COOH H—C—NH2')[0]
            if (ex,n)==(1,20):choices[3]='ER'
            if (ex,n)==(3,16):choices[3]='Vinblastin'
            assert all(choices) and all(z not in stem+' '.join(choices) for z in ('TG:','allen','AIPMT 20','NEET (UG) 20')),(ex,n,choices)
            a=int(printed['keys_in_question_order'][ex-1][n-1]);assert r['answer_key_text_layer_candidate']==str(a)
            qid=f'biology-biomolecules-pdf-bbm-ex{ex}-q{n:03}'
            imgs=byquestion.get((ex,n),[])
            questions.append({'id':qid,'qKey':qid,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],
                              'c':'Biomolecules','source':'allen-pdf-biology-biomolecules','section':f'ex{ex}',
                              'sourcePdf':FILENAME,'sourcePage':r['pdf_page'],'lockOrder':True,'img':[x['ref'] for x in imgs],
                              'optionImages':[[],[],[],[]],'note':f'Exercise {ex} · Q{n} · PDF p.{r["pdf_page"]}',
                              'pdfReviewComplete':False})
            audits.append({'id':qid,'exercise':f'ex{ex}','printed_number':n,'pdf_page':r['pdf_page'],
                           'key_from_rendered_grid':a,'source_text_layer_sha256':sha(r['raw_text_layer_candidate'].encode()),
                           'stem_sha256':sha(stem.encode()),'ordered_choices_sha256':[sha(c.encode()) for c in choices],
                           'figures':imgs,'layout_repaired':(ex,n) in OVERRIDES})
        assert len(questions)==section['printed_question_count']
        name=f'biology-biomolecules-allen-pdf-bbm-ex{ex}.json'
        bank={'sourceId':'allen-pdf-biology-biomolecules','sourceLabel':'ALLEN PDF · Biology Biomolecules',
              'exercise':f'ex{ex}','exerciseLabel':f'Exercise {ex}','chapter':'Biomolecules','subject':'Biology',
              'sourcePdf':FILENAME,'questions':questions}
        (DEST/'data'/name).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n');names.append(name)
    audit={'status':'UNPUBLISHED SOURCE-KEY/GLYPH CHECKPOINT','source_pdf':FILENAME,'source_sha256':sha(raw),
           'question_count':179,'section_counts':[62,50,67],'printed_key_transcription':printed['keys_in_question_order'],
           'independently_read_printed_key_cells':179,'page_glyphs':glyphs,'banks':names,
           'questions':audits,'diagrams':list(figs.values()),'cleaned_choice_suffixes':cleaned,
           'source_review_scope':'All 18 pages initially viewed; not 179 separate human re-transcriptions. Diagram crops require visual audit.',
           'all_crops_visually_reviewed':False,'production_verified':False}
    (DEST/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    index=json.loads((ROOT/'data/practice-bank-index.json').read_text());assert index['chapterCounts']['Biology|Biomolecules']==0
    index['files']=sorted(index['files']+names);index['chapterCounts']['Biology|Biomolecules']=179
    (DEST/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
    print(f'UNPUBLISHED Biology Biomolecules preview: 179 rows, 716 choice slots, {len(figs)} crops, {len(cleaned)} suffixes cleaned')
if __name__=='__main__':main()
