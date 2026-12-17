#!/usr/bin/env python3
"""UNPUBLISHED mixed Ecology Practice overlay: three content chapters; held rows excluded.

A routing worksheet and raw glyph alignment do not prove every stem/choice. This
script is NOT a publisher. Printed keys checked against a separate grid reading.
"""
from collections import Counter
from pathlib import Path
import hashlib,json,re,os
import pymupdf
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/five-biology-review/ecology-preview'
SOURCE='EXERCISE - ECOLOGY  (2).pdf'
# Single-question source figures. Coordinates in PDF points, not preview pixels.
FIGURES={
 (1,13):(3,47,189,292,343),
 (2,5):(9,322,105,549,392),
 (2,14):(10,350,317,504,430),
 (2,65):(16,47,287,295,505),
 (2,74):(17,47,541,296,754),
 (2,84):(18,47,583,295,699),
 (2,85):(18,303,135,551,316),
 (2,106):(21,303,92,564,367),
 (2,113):(22,303,493,551,750),
 (2,118):(23,303,390,551,740),
 (2,119):(24,47,90,295,494),
 (3,52):(30,330,380,515,486),
 (3,58):(31,49,541,293,669),
 (3,59):(31,320,222,528,531),
 (3,60):(32,90,108,270,176),
 (3,61):(32,47,314,297,454),
 (3,103):(36,303,469,550,560),
 (3,106):(37,47,454,294,683),
}
STEMS={
 (1,13):'Identify the correct match in the printed Column I and Column II.',
 (2,5):'Given the printed pie chart of global invertebrate diversity, which groups do portions A–D represent respectively? Use the printed alternatives.',
 (2,65):'Match the trophic levels with their species examples in the printed table.',
 (2,74):'Match the interactions in Column I with their names in Column II.',
 (2,85):'Match the ecosystems in Column I with their descriptions in Column II.',
 (2,106):'Match List I with List II in the printed table.',
 (2,113):'Match the interactions with their species signs in the printed lists.',
 (2,118):'Match interacting species with the name of the interaction in the printed lists.',
 (2,119):'Match logistic/exponential growth and age pyramids with their descriptions in the printed lists.',
 (3,23):'In which biome may a newly introduced plant adapt soon?',
 (3,52):'The printed map indicates the former and present distributions of an animal. Which animal could it be?',
 (3,58):'The printed ecological pyramid represents which type of pyramid?',
 (3,59):'The two printed age-sex pyramids A and B are twenty years apart. Select the correct interpretation.',
 (3,60):'What type of population is represented by the printed age pyramid?',
 (3,61):'Which equation in the printed alternatives represents logistic population growth?',
 (3,103):'The printed pyramid of numbers shows PP, PC, SC and TC. Which possibility matches those levels?',
 (3,106):'Identify organisms (a), (b), (c) and (d) using the printed food web and options table.',
}
REPAIRS={
 (2,5):['A Insects; B Crustaceans; C Other animal groups; D Molluscs',
         'A Crustaceans; B Insects; C Molluscs; D Other animal groups',
         'A Molluscs; B Other animal groups; C Crustaceans; D Insects',
         'A Insects; B Molluscs; C Crustaceans; D Other animal groups'],
 (3,23):['Tropical rain forest','Desert','Mangrove','Sea island'],
 (3,61):['dN/dt = rN × (N−K)/N','dt/dN = Nr × (K−N)/K',
          'dN/dt = rN × (K−N)/K','dN/dt = rN'],
 (3,103):['Level PP is Peepal trees and level SC is sheep',
           'Level PC is rats and level SC is cats',
           'Level PC is insects and level SC is small insectivorous birds',
           'Level PP is phytoplankton in the sea and level TC is whale'],
 (3,106):['(a) rat; (b) dog; (c) tortoise; (d) crow',
           '(a) squirrel; (b) cat; (c) rat; (d) pigeon',
           '(a) deer; (b) rabbit; (c) frog; (d) rat',
           '(a) dog; (b) squirrel; (c) bat; (d) deer'],
}
def sha(b):return hashlib.sha256(b).hexdigest()
def compact(s):return ''.join(s.split())
def main():
    intake=json.loads((ROOT/'data/pdf-five-biology-intake.json').read_text())
    source=next(s for s in intake['sources'] if s['source_pdf']==SOURCE)
    review=json.loads((ROOT/'.cache/five-biology-review/ecology-review/key-checkpoint.json').read_text())
    routing=json.loads((ROOT/'.cache/five-biology-review/ecology-review/topic-routing-worksheet.json').read_text())
    raw=(ROOT/'source-pdfs'/SOURCE).read_bytes()
    assert sha(raw)==source['source_sha256']==review['source_sha256']==routing['source_sha256']
    doc=pymupdf.open(stream=raw,filetype='pdf');assert len(doc)==38
    rows=[r for r in json.loads((ROOT/'.cache/five-biology-review/candidates.json').read_text()) if r['source_pdf']==SOURCE]
    assert len(rows)==len(routing['questions'])==318
    route_by_id={r['source_id']:r for r in routing['questions']}
    assert {r['id'] for r in rows}==set(route_by_id)
    keys=review['keys_in_question_order'];assert list(map(len,keys))==[78,125,115]
    assert keys==[s['text_layer_key_candidate'] for s in source['sections']]
    glyphs=[]
    for i,page in enumerate(doc,1):
        text=page.get_text();rawchars=''.join(c['c'] for b in page.get_text('rawdict')['blocks'] if b['type']==0 for line in b['lines'] for span in line['spans'] for c in span['chars'])
        assert compact(text)==compact(rawchars),(i,'glyph mismatch')
        assert re.findall(r'\b(?:OP|DG|ES|BC|EC|EI)\d+\b',text)==[c for r in rows if r['pdf_page']==i for c in r['publisher_codes']],(i,'code order mismatch')
        glyphs.append({'pdf_page':i,'glyph_sha256':sha(rawchars.encode()),'text_sha256':sha(text.encode())})
    (DEST/'data').mkdir(parents=True,exist_ok=True);(DEST/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
    figures={}
    for (ex,n),(page,*rect) in FIGURES.items():
        row=next(r for r in rows if r['exercise']==f'ex{ex}' and r['printed_number']==n)
        assert row['pdf_page']==page and 'HOLD' not in route_by_id[row['id']]['draft_topic_route']
        path=DEST/f'images/pdf-figures/biology-ecology-ex{ex}-q{n:03}-fig.png'
        doc[page-1].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*rect),alpha=False).save(path)
        figures[(ex,n)]={'ref':'pdf-figures/'+path.name,'sha256':sha(path.read_bytes()),'pdf_page':page,'clip_points':rect}
    chapter_slug={'Organisms and Populations':'op','Ecosystem':'es','Biodiversity and Conservation':'bc'}
    names=[];audit=[];published_count=Counter();holds=[]
    for ex,sec in enumerate(source['sections'],1):
        by_chapter={name:[] for name in chapter_slug}
        for row in [r for r in rows if r['exercise']==f'ex{ex}']:
            n=row['printed_number'];route=route_by_id[row['id']]['draft_topic_route'];code=row['publisher_codes'][0]
            assert row['answer_key_text_layer_candidate']==keys[ex-1][n-1],(ex,n)
            if route not in chapter_slug:
                holds.append({'source_id':row['id'],'exercise':f'ex{ex}','printed_number':n,'code':code,'pdf_page':row['pdf_page'],'printed_answer':int(keys[ex-1][n-1]),'routing':route})
                continue
            choices=REPAIRS.get((ex,n),row['choices_draft']);stem=STEMS.get((ex,n),row['stem_draft'])
            assert stem and choices and len(choices)==4 and all(choices),(ex,n)
            assert not any(x in stem+' '.join(choices) for x in ('ANSWER KEY','www.allen')),(ex,n)
            image=figures.get((ex,n));refs=[image['ref']] if image else []
            a=int(keys[ex-1][n-1]);id=f'biology-ecology-pdf-eco-ex{ex}-q{n:03}'
            by_chapter[route].append({'id':id,'qKey':id,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],
                     'c':route,'source':'allen-pdf-ecology','section':f'ex{ex}',
                     'sourcePdf':SOURCE,'sourcePage':row['pdf_page'],'lockOrder':True,
                     'img':refs,'optionImages':[[],[],[],[]],
                     'note':f'Exercise {ex} · Q{n} · PDF p.{row["pdf_page"]} · {code}',
                     'pdfReviewComplete':False})
            audit.append({'id':id,'code':code,'exercise':f'ex{ex}','printed_number':n,
                          'pdf_page':row['pdf_page'],'draft_topic_route':route,'key_from_rendered_grid':a,
                          'source_text_layer_sha256':sha(row['raw_text_layer_candidate'].encode()),
                          'stem_sha256':sha(stem.encode()),'ordered_choices_sha256':[sha(o.encode()) for o in choices],
                          'figure':image,'layout_repaired':(ex,n) in REPAIRS})
        assert sum(map(len,by_chapter.values()))+sum(x['exercise']==f'ex{ex}' for x in holds)==sec['printed_question_count']
        for chapter,questions in by_chapter.items():
            slug=chapter.lower().replace(' ','-');name=f'biology-{slug}-allen-pdf-eco-ex{ex}.json'
            bank={'sourceId':'allen-pdf-ecology','sourceLabel':'ALLEN PDF · Ecology',
                  'exercise':f'ex{ex}','exerciseLabel':f'Exercise {ex}',
                  'chapter':chapter,'subject':'Biology','sourcePdf':SOURCE,'questions':questions}
            (DEST/'data'/name).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n');names.append(name)
            published_count[chapter]+=len(questions)
    assert len(audit)+len(holds)==318
    assert set(figures)=={(int(x['exercise'][-1]),x['printed_number']) for x in audit if x['figure']}
    audit_doc={'status':'UNPUBLISHED SOURCE-KEY, GLYPH AND DRAFT ROUTING CHECKPOINT',
               'source_pdf':SOURCE,'source_sha256':sha(raw),'question_count':318,
               'section_counts':[78,125,115],'independently_read_printed_key_cells':318,
               'printed_key_transcription':keys,'page_glyphs':glyphs,'banks':names,'questions':audit,
               'held':holds,'diagrams':list(figures.values()),
               'source_review_scope':'All 38 rendered pages initially viewed; printed grids independently read. Figures and choices still need comparison; routing is a draft.',
               'routing_approved':False,'all_crops_visually_reviewed':False,'production_verified':False}
    (DEST/'source-audit.json').write_text(json.dumps(audit_doc,ensure_ascii=False,indent=2)+'\n')
    index=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    if not all(index['chapterCounts']['Biology|'+x]==0 for x in chapter_slug):
        # A previously published local checkpoint may be revised only by the
        # explicit, separately guarded content-route reconciliation script.
        assert os.environ.get('ECOLOGY_REVIEW_REVISION')=='1'
        existing=json.loads((ROOT/'data/pdf-ecology-biology-chapter-manifest.json').read_text())
        assert set(existing['bank_files'])==set(names) and existing['total_questions']==293
        index['files']=[x for x in index['files'] if x not in names]
        for chapter in chapter_slug:index['chapterCounts']['Biology|'+chapter]=0
    index['files']=sorted(index['files']+names)
    for chapter,count in published_count.items():index['chapterCounts']['Biology|'+chapter]=count
    (DEST/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
    print(f'UNPUBLISHED Ecology overlay: {dict(published_count)}; {len(holds)} held; {len(figures)} crops; 318 printed keys')
if __name__=='__main__':main()
