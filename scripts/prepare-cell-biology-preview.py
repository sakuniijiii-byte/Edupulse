#!/usr/bin/env python3
"""Build an isolated, UNPUBLISHED candidate Practice overlay from two Biology PDFs.

This is an extraction/proofing aid, NOT a release script. The text layer and
answer-grid parsing are machine candidates; a printed-page review of all 344
rows and six answer grids is required before copying any bank to public data.
"""
import hashlib
import json
import re
from pathlib import Path
import pymupdf
import importlib.util
_spec=importlib.util.spec_from_file_location('biology_inventory',Path(__file__).with_name('inventory-cell-biology-exercises.py'))
inventory=importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(inventory)

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'.cache/cell-biology-preview'
SOURCE=ROOT/'source-pdfs'
CANDIDATES=ROOT/'.cache/cell-biology-intake/text-layer-candidates.json'
# PDF page, clip in PDF point coordinates, and the exact publisher codes using
# that illustration. A diagram printed before a run of related questions is
# shared by those questions, not blindly attached to the nearest code.
FIGURES={
 'cycle-p10-33':(10,(383,560,473,685),('CD0191',)),
 'cycle-p15-6':(15,(387,420,466,493),('CD0117',)),
 'cycle-p15-7':(15,(398,611,460,685),('CD0168',)),
 'cycle-p16-8':(16,(89,103,268,214),('CD0119',)),
 'cycle-p18-31':(18,(375,107,466,203),('CD0081',)),
 'cycle-p18-33':(18,(374,594,476,673),('CD0088',)),
 'cycle-p19-35':(19,(130,283,193,379),('CD0091',)),
 'unit-p6-56':(6,(94,127,252,225),('CL0083',)),
 'unit-p15-1':(15,(91,173,282,314),('CL0182',)),
 'unit-p15-3to7':(15,(92,601,251,698),('CL0184','CL0185','CL0186','CL0187','CL0188')),
 'unit-p21-58':(21,(367,124,480,300),('CL0128',)),
 'unit-p22-61':(22,(85,148,249,250),('CL0134',)),
 'unit-p22-65':(22,(378,311,474,441),('CL0143',)),
}
# Layout corrections checked against the rendered source. Leave a review note
# in the audit when extending these; never silently change publisher choices.
DIAGRAM_TEXT_LAYER_LABELS={
 'CD0119':(' (ii) (iv) (iii) (i)', ''),
 'CD0081':(' A C B D Mitosis Inter- phase', ''),
 'CL0083':(' B A', ''),
 'CL0182':(' A B C E D', ''),
 'CL0128':(' C A B D Components :', ' Components:'),
 'CL0134':(' (D) (B) (A) (C)', ''),
}
# These publisher tables wrap labels across columns; plain reading-order text
# interleaves cells. Values below are read from the rendered source pages.
TABLE_CORRECTIONS={
 'CL0285':('Match List-I with List-II. Choose the correct answer from the options given below:',
   ['List-I','List-II'],[
   ['(a) Metacentric chromosome','(i) Centromere situated close to the end forming one extremely short and one very long arms'],
   ['(b) Acrocentric chromosome','(ii) Centromere at the terminal end'],
   ['(c) Sub-metacentric chromosome','(iii) Centromere in the middle forming two equal arms of chromosomes'],
   ['(d) Telocentric chromosome','(iv) Centromere slightly away from the middle forming one shorter arm and one longer arm']]),
 'CL0273':('Match the following — Options :-', ['Column-I','Column-II'],[
   ['(A) Robert Brown','(I) Ribonucleo proteins'],
   ['(B) Flemming','(II) Nucleus as cell organelle'],
   ['(C) Palade','(III) Packaging of materials'],
   ['(D) Camillo Golgi','(IV) Staining of nucleus material']]),
 'CL0236':('Match the following columns and select the correct option:', ['Column-I','Column-II'],[
   ['(a) Smooth endoplasmic reticulum','(i) Protein synthesis'],
   ['(b) Rough endoplasmic reticulum','(ii) Lipid synthesis'],
   ['(c) Golgi complex','(iii) Glycosylation'],
   ['(d) Centriole','(iv) Spindle formation']]),
 'CD0161':('Match the following events that occur in their respective phases of cell cycle and select the correct option:',
   ['Phase','Event'],[
   ['(a) G1 phase','(i) Cell grows and organelle duplication'],
   ['(b) S phase','(ii) DNA replication and chromosome duplication'],
   ['(c) G2 phase','(iii) Cytoplasmic growth'],
   ['(d) Metaphase in M-phase','(iv) Alignment of chromosomes']]),
}
OPTION_CORRECTIONS={
 'CD0111':[
  'Second gap phase — Period of cytoplasmic growth',
  'First gap phase — Most of the organelle duplication',
  'Interphase — Phase of preparation for cell division',
  'DNA synthesis phase — Doubling of number of chromosomes in cell',
 ],
}

def compact(text):return re.sub(r'\s+',' ',text).strip()

def parse(row):
    text=row['raw_text_layer_candidate']
    hits=list(re.finditer(r'\(([1-4])\)',text))
    assert [m[1] for m in hits[:4]]==list('1234'),row['code']
    # Later references to (1)/(3) inside option 4 are part of that option.
    stem=compact(text[:hits[0].start()])
    if row['code'] in DIAGRAM_TEXT_LAYER_LABELS:
        before,after=DIAGRAM_TEXT_LAYER_LABELS[row['code']]
        assert stem.count(before)==1,(row['code'],stem)
        stem=stem.replace(before,after)
    if row['code']=='CL0128':
        assert stem.endswith('The correct components are : A B C D')
        stem=stem.removesuffix(' A B C D')
    choices=[compact(text[hits[i].end():hits[i+1].start() if i<3 else len(text)]) for i in range(4)]
    if row['code'] in OPTION_CORRECTIONS:choices=OPTION_CORRECTIONS[row['code']]
    assert stem and all(choices) and max(map(len,choices))<550,(row['code'],choices)
    return stem,choices

def make():
    assert CANDIDATES.exists(),'Run scripts/inventory-cell-biology-exercises.py first'
    intake=json.loads((ROOT/'data/pdf-cell-biology-intake.json').read_text())
    assert intake['independently_source_reviewed']==intake['published']==0
    public=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    for r in intake['source_files']:assert public['chapterCounts'][r['chapter']]==0
    rows=json.loads(CANDIDATES.read_text());assert len(rows)==344
    (DEST/'data').mkdir(parents=True,exist_ok=True)
    asset_dir=DEST/'images/pdf-figures';asset_dir.mkdir(parents=True,exist_ok=True)
    documents={};by_code={r['code']:r for r in rows};by_image={}
    assert len(by_code)==344
    for spec in inventory.SPEC:
        label,filename,sha,*_=spec
        assert hashlib.sha256((SOURCE/filename).read_bytes()).hexdigest()==sha
        documents[label]=pymupdf.open(SOURCE/filename)
    image_ledger=[]
    for name,(page_no,coords,codes) in FIGURES.items():
        label=name.split('-')[0];page=documents[label][page_no-1]
        assert all(code in by_code and by_code[code]['pdf_page']==page_no for code in codes)
        pix=page.get_pixmap(matrix=pymupdf.Matrix(2,2),clip=pymupdf.Rect(*coords),alpha=False)
        out=asset_dir/f'biology-cell-{name}.png';pix.save(out)
        sha=hashlib.sha256(out.read_bytes()).hexdigest()
        ref='pdf-figures/'+out.name
        for code in codes:by_image.setdefault(code,[]).append(ref)
        image_ledger.append({'file':ref,'sha256':sha,'pdf_page':page_no,
                             'clip_points':coords,'question_codes':codes})
    banks=[];index=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    manifest=json.loads((ROOT/'data/pdf-site-manifest.json').read_text())
    audit=[]
    for label,filename,sha,code_prefix,chapter,pages in inventory.SPEC:
        slug={'cycle':'cell-cycle-and-cell-division','unit':'cell-the-unit-of-life'}[label]
        files=[]
        for ex,(first,last,count) in enumerate(pages,1):
            section_rows=[r for r in rows if r['pdf_source']==filename and r['exercise']==ex]
            assert len(section_rows)==count
            entries=[]
            for n,r in enumerate(section_rows,1):
                assert r['printed_question_number_candidate']==n and r['answer_key_text_layer_candidate'] in 'ABCD',r['code']
                q,choices=parse(r);answer='ABCD'.index(r['answer_key_text_layer_candidate'])+1
                structured=None
                if r['code'] in TABLE_CORRECTIONS:
                    q,headers,table_rows=TABLE_CORRECTIONS[r['code']]
                    structured={'headers':headers,'rows':table_rows}
                identifier=f'biology-{slug}-pdf-{code_prefix.lower()}-{r["code"].lower()}'
                entry={'id':identifier,'qKey':identifier,'no':n,'q':q,'o':choices,
                       'a':answer,'acceptedCorrect':[answer-1],
                       'c':chapter,'source':f'allen-pdf-{slug}',
                       'section':f'ex{ex}','sourcePdf':filename,'sourcePage':r['pdf_page'],
                       'lockOrder':True,'img':by_image.get(r['code'],[]),
                       'optionImages':[[],[],[],[]],
                       'note':f'Exercise {ex} · Q{n} · PDF p.{r["pdf_page"]} · {r["code"]}',
                       'pdfReviewComplete':False}
                if structured:entry['table']=structured
                entries.append(entry)
                audit.append({'code':r['code'],'exercise':ex,'printed_no':n,
                  'pdf_page':r['pdf_page'],'printed_key_text_layer_candidate':r['answer_key_text_layer_candidate'],
                  'figure_refs':entry['img'],'source_text_reviewed':False,
                  'four_choices_reviewed':False,'answer_grid_cell_reviewed':False,
                  'figure_assignment_reviewed':False})
            file=f'biology-{slug}-allen-pdf-{code_prefix.lower()}-ex{ex}.json'
            bank={'sourceId':f'allen-pdf-{slug}','sourceLabel':f'ALLEN PDF · {chapter}',
                  'exercise':f'ex{ex}','exerciseLabel':f'Exercise {ex}',
                  'chapter':chapter,'subject':'Biology','sourcePdf':filename,
                  'questions':entries}
            (DEST/'data'/file).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
            files.append(file);banks.append(bank)
            index['files'].append(file)
            manifest['chapters'].setdefault('biology-'+slug,[]).append(
                {'file':file,'source':bank['sourceId'],'ex':f'ex{ex}','count':count,'pdf':filename,
                 'figures':len({ref for q in entries for ref in q['img']})})
        index['chapterCounts']['Biology|'+chapter]=sum(len(b['questions']) for b in banks if b['chapter']==chapter)
        assert len(files)==3
    index['files'].sort()
    assert [index['chapterCounts']['Biology|'+ch] for ch in ('Cell Cycle and Cell Division','Cell: The Unit of Life')]==[152,192]
    assert len(audit)==344 and len(image_ledger)==13 and len(by_image)==17
    (DEST/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
    (DEST/'data/pdf-site-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    (DEST/'candidate-audit.json').write_text(json.dumps({'status':'UNREVIEWED CANDIDATE PREVIEW — NOT PUBLISHED',
      'source_reviews_complete':0,'total_candidates':344,'image_ledger':image_ledger,
      'manual_option_layout_corrections':list(OPTION_CORRECTIONS),'questions':audit},indent=2)+'\n')
    print('Unpublished Biology overlay: 344 candidate cards, 13 cropped diagrams, 17 figure assignments; public chapter counts remain 0 and 0.')

if __name__=='__main__':make()
