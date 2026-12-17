#!/usr/bin/env python3
"""Regenerate/check 98 reviewed Biomolecules transcriptions and source crops.

Requires the ignored original PDF and ignored parser draft. This is a source
ledger, not a publication command. Every question has an explicit source page,
key and four printed slots; repaired entries override known parser failures.
"""
import argparse
import hashlib
import io
import json
from pathlib import Path
import pymupdf
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/EXERCISE- BIOMOLECULES (2).pdf'
SHA='d9b70c944fe54d9a345bd680f047882b3173f08f73dbe7c1ee2e5bfa14ec451a'
DRAFT=ROOT/'.cache/pdf-drafts/chemistry-biomolecules/data'
CROPS=ROOT/'.cache/pdf-reviews/chemistry-biomolecules'
DEST=ROOT/'data/pdf-biomolecules-source-review.json'
COUNTS=(45,20,33)
KEYS=(('123122131443144','231444343211133','222121144221111'),
      ('432411314324112','12324'),
      ('411434431322343','121132144412332','444'))
# Coordinates are PDF points, individually compared with rendered print.
# Do not trust the seven raw candidate crops: two were misassigned and Q5's
# complete four peptide diagrams were missing entirely.
PANELS={
 (1,5):{'options':{'A':(90,516,285,572),'B':(90,572,285,626),
                   'C':(90,626,285,681),'D':(90,681,285,734)}},
 (1,13):{'stem':(367.5,641,478,682)},
 (2,1):{'options':{'A':(90,157,174,265),'B':(201,157,290,265),
                   'C':(90,267,175,370),'D':(202,267,290,370)}},
 (3,20):{'stem':(330,663,543,702)},
}
# Source-page verified corrections; publisher spelling/keys are preserved.
REPAIRS={
 (1,5):('Which of the following structures represents the peptide chain ?',
        ['','','',''], 'Four full bond diagrams recovered as distinct option panels.'),
 (1,11):(None,{'B':'racemisation'},'Removed text-layer slash not present in print.'),
 (1,13):('Lysine; the displayed structure is :-',None,
         'Replaced scrambled chemical formula and wrong option-A crop with a complete stem panel.'),
 (1,19):('Sucrose in presence of invertase on hydrolysis gave –',
          ['Glucose','Fructose','Ethyl alcohol','1 & 2 both'],
          'Parser lost all four choices because printed (3 lacked closing parenthesis.'),
 (1,20):(None,['Vitamin $\\mathrm{B}_1$','Vitamin $\\mathrm{B}_2$',
               'Vitamin $\\mathrm{B}_6$','Vitamin $\\mathrm{B}_{12}$'],
         'Restored all printed vitamin B subscripts.'),
 (1,27):('Which of the following is not essential amino acid ?',None,
          'Removed OCR slash not present in print.'),
 (2,1):('D (+) glucose reacts with hydroxylamine and yields an oxime. The structure of the oxime would be :',
        ['','','',''],'Replaced merged Fischer-projection fragments with four complete independent choices.'),
 (2,8):(None,{'A':'Amylopectin have 1 $\\rightarrow$ 4 α-linkage and 1 $\\rightarrow$ 6 α-linkage'},
        'Removed stray OCR slash after alpha linkage.'),
 (2,11):('Which structure(s) of proteins remains(s) intact during denaturation process ?',None,
         'Removed spurious year-heading markers.'),
 (2,12):('Sucrose on hydrolysis gives :',None,'Removed spurious year-heading marker.'),
 (2,13):('Which of the following is a basic amino acid ?',None,'Removed spurious year-heading marker.'),
 (2,16):('The RBC deficiency is deficiency disease of:',
         ['Vitamin $\\mathrm{B}_{12}$','Vitamin $\\mathrm{B}_6$',
          'Vitamin $\\mathrm{B}_1$','Vitamin $\\mathrm{B}_2$'],
         'Removed spurious year-heading marker and restored printed vitamin B subscripts.'),
 (2,17):('The incorrect statement regarding enzymes is:',None,'Removed spurious year-heading marker.'),
 (2,18):('The incorrect statement about denaturation of proteins is',None,'Removed spurious year-heading marker.'),
 (2,19):("Given below are two statements:\nStatement I : A unit formed by the attachment of a base to 1' position of sugar is known as nucleoside\nStatement II : When nucleoside is linked to phosphorous acid at 5'-position of sugar moiety, we get nucleotide.\nIn the light of the above statements, choose the correct answer from the options given below:",None,
         "Removed stray year marker and corrected misread 1' (not lowercase l) from print."),
 (3,2):('When glucose was crystallized from a concentrated solution at 30°C & 98°C. It gave α & β form of glucose respectively what are the angle of rotation $[\\alpha]_D$ for both forms ?',None,
         'Restored optical rotation alpha-D subscript from print.'),
 (3,20):('During the process of digestion, the proteins present in food materials are hydrolysed to amino acids. The two enzymes involved in the process –',None,
         'Whole printed two-step enzyme sequence restored as a stem panel.'),
 (3,31):('Which of the following statements about "Denaturation" given below are correct ?\nStatements\n(a) Denaturation of proteins causes loss of secondary and tertiary structures of the protein\n(b) Denaturation leads to the conversion of double strand of DNA into single strand.\n(c) Denaturation affects primary structure which gets distorted\nOptions :',None,
         'Removed stray OCR slash before printed Statements heading.'),
 (3,32):('Deficiency of vitamin $\\mathrm{B}_1$ causes the disease',None,
         'Restored printed vitamin B subscript.'),
}


def crop(doc,page,ex,n,slot,rect):
    name=f'ex{ex}-q{n}-{slot}.png';rect=pymupdf.Rect(rect)
    image=Image.open(io.BytesIO(doc[page-1].get_pixmap(
        matrix=pymupdf.Matrix(300/72,300/72),clip=rect,alpha=False).tobytes('png'))).convert('RGB')
    # Erase only light lavender publisher watermark ink, not dark black/gray
    # chemical strokes. Its pixels are distinctly blue-tinted in this source.
    pixels=image.load()
    for y in range(image.height):
        for x in range(image.width):
            r,g,b=pixels[x,y]
            if r>160 and g>160 and b-r>8 and b-g>8:
                pixels[x,y]=(255,255,255)
    buf=io.BytesIO();image.save(buf,format='PNG',optimize=True,dpi=(300,300));raw=buf.getvalue()
    CROPS.mkdir(parents=True,exist_ok=True);(CROPS/name).write_bytes(raw)
    return {'file':name,'pdf_rect':list(rect),'sha256':hashlib.sha256(raw).hexdigest(),
            'compared_with_print':True}


def main():
    p=argparse.ArgumentParser();mode=p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--write',action='store_true');mode.add_argument('--check',action='store_true');args=p.parse_args()
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SHA
    doc=pymupdf.open(SOURCE);assert len(doc)==11
    records=[];figures=0
    for ex,(count,rows) in enumerate(zip(COUNTS,KEYS),1):
        keys=''.join(rows);assert len(keys)==count
        source=json.loads((DRAFT/f'chemistry-biomolecules-ex{ex}.json').read_text())
        assert len(source['questions'])==count
        for n,(q,digit) in enumerate(zip(source['questions'],keys),1):
            assert q['question_number']==n and q['correct_answer']=='ABCD'[int(digit)-1],(ex,n)
            assert q['page'] in ({1:range(2,6),2:range(6,8),3:range(8,12)}[ex])
            repair=REPAIRS.get((ex,n));stem=q['question_text'];options=q['options'];notes=''
            if repair:
                if repair[0] is not None:stem=repair[0]
                if repair[1] is not None:
                    if isinstance(repair[1],dict):options={**options,**repair[1]}
                    else:options=dict(zip('ABCD',repair[1]))
                notes=repair[2]
            assert stem.strip() and set(options)==set('ABCD') and len(options)==4,(ex,n)
            definition=PANELS.get((ex,n),{});stems=[];choices={}
            if 'stem' in definition:stems=[crop(doc,q['page'],ex,n,'stem',definition['stem'])]
            for label,rect in definition.get('options',{}).items():
                choices[label]=[crop(doc,q['page'],ex,n,'option-'+label,rect)]
            assert all(options[label].strip() or choices.get(label) for label in 'ABCD'),(ex,n)
            figures+=len(stems)+sum(map(len,choices.values()))
            records.append({'id':f'chemistry-biomolecules-ex{ex}-q{n}',
                'source_pdf':SOURCE.name,'source_sha256':SHA,'pdf_page':q['page'],
                'printed_page':q['page']+179,'printed_key':'ABCD'[int(digit)-1],
                'question_text':stem,'options':options,'source_transcription':q['source_transcription'],
                'fields_reviewed_against_rendered_page':['stem','options','key'],
                'stem_panels':stems,'option_panels':choices,'notes':notes})
    assert len(records)==98 and len({r['id'] for r in records})==98 and figures==10
    report={'status':'SOURCE REVIEW ONLY — PUBLICATION REQUIRES INDEPENDENT PREVIEW',
        'source_pdf':SOURCE.name,'source_sha256':SHA,
        'expected_questions':{'ex1':45,'ex2':20,'ex3':33},
        'independently_checked_printed_key_cells':98,
        'printed_key_fixture':'scripts/test-biomolecules-source-keys.py',
        'unreviewed_question_count':0,'source_reviewed_ids':[r['id'] for r in records],
        'reviewed_panels':figures,'questions':records}
    text=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
    if args.write:DEST.write_text(text)
    else:assert DEST.read_text()==text,'review ledger stale; rerun --write'
    print(f'PASS {len(records)}/98 Biomolecules source records; {figures} reviewed panels; local review only')

if __name__=='__main__':main()
