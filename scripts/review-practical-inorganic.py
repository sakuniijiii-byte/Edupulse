#!/usr/bin/env python3
"""Regenerate the source-reviewed inorganic MCQ ledger and panel crops.

All 90 rows have source-review records for rendered Class 12 print. A separate
final published-row print fixture and browser test guard subsequent publication.
"""
import hashlib
import io
import json
import re
import runpy
from pathlib import Path
import pymupdf
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'source-pdfs/206_Inorganic_Chemistry_Principles_Related_To_Practical_Chemistr.pdf'
SHA='408dd9866425fdd8f7c9950471b27e1aadce96edc1f9e315f4c1bde1e77d03ae'
CANDIDATE=ROOT/'.cache/pdf-drafts/chemistry-practical-chemistry/candidate-questions.json'
DEST=ROOT/'data/pdf-practical-inorganic-source-review.json'
PANELS=ROOT/'review-assets/practical-inorganic'
REVIEWED_PAGES={31,32,33,34,35,36,37} # visual print-to-candidate comparison; 90 questions
MARKER=re.compile(r'(?m)(?:^|[ \t]{2,})\(([1-4])\)\s*')
# Original PDF coordinates, assigned to a stem, never inferred from OCR.
# A shared passage is intentionally referenced from each related question.
STEM_PANELS={
 29:(32,(329,427,548,519)),
 34:(33,(77,293,293,364)),
 35:(33,(77,461,293,565)),
 38:(33,(304,314,549,434)),39:(33,(304,314,549,434)),40:(33,(304,314,549,434)),
 41:(33,(304,586,549,705)),42:(33,(304,586,549,705)),
}

def clean(value):return re.sub(r'\s+',' ',value).strip()

# The source text layer collapses baselines and prints charges out of order.
# These are print-compared repairs on pp.31–37, not a global OCR clean-up.
FORMULAS={
 'C 2 O24 −':'C₂O₄²⁻', 'NO−3':'NO₃⁻',
 'Cu2+ and [Fe (CN) 6 ]4–':'Cu²⁺ and [Fe(CN)₆]⁴⁻',
 'Ba2+ and SO24 −':'Ba²⁺ and SO₄²⁻',
 'Hg22 +':'Hg₂²⁺', 'SO42–':'SO₄²⁻', 'CrO4 2–':'CrO₄²⁻',
 'HgI 24 −':'HgI₄²⁻', 'HgI2–':'HgI²⁻', 'y2+':'y²⁺',
 'K2SO4.Al2(SO4)324H2O':'K₂SO₄.Al₂(SO₄)₃24H₂O',
 'KHSO4.Al2(SO4)324H2O':'KHSO₄.Al₂(SO₄)₃24H₂O',
 'K2SO4Al2(SO4)321H2O':'K₂SO₄Al₂(SO₄)₃21H₂O',
 'Fe2(SO4)3(NH4)2SO4.6H2O':'Fe₂(SO₄)₃(NH₄)₂SO₄.6H₂O',
 'FeSO4(NH4)2SO4.6H2O':'FeSO₄(NH₄)₂SO₄.6H₂O',
 'FeSO4(NH4)2.SO4':'FeSO₄(NH₄)₂.SO₄',
 'FeSO4 (NH4)2 SO46H2O':'FeSO₄ (NH₄)₂ SO₄6H₂O',
 'KAl(SO4)2.12H2O':'KAl(SO₄)₂.12H₂O',
 'CH3COO¯':'CH₃COO⁻', 'Ca(HCO3)':'Ca(HCO₃)',
 'NH+4':'NH₄⁺', 'NH 4+':'NH₄⁺', 'NH4+':'NH₄⁺',
 '[Fe(H2O)5NO]2+':'[Fe(H₂O)₅NO]²⁺',
 '[Cu(NH3)4]2+':'[Cu(NH₃)₄]²⁺',
 'OH—':'OH⁻', 'Cl—':'Cl⁻',
 'NO2¯':'NO₂⁻', 'NO3¯':'NO₃⁻',
 'NO2–':'NO₂⁻', 'NO3–':'NO₃⁻',
 'Cl¯':'Cl⁻', 'I¯':'I⁻', 'Br¯':'Br⁻',
 'Cl –':'Cl⁻', 'I –':'I⁻', 'Br–':'Br⁻', 'I–':'I⁻',
 'S2–':'S²⁻', 'CO2':'CO₂', 'NO2':'NO₂',
 'Cu2+':'Cu²⁺', 'Pb2+':'Pb²⁺','Ca2+':'Ca²⁺','Mg2+':'Mg²⁺',
 'Ni2+':'Ni²⁺','Ba2+':'Ba²⁺','Cd2+':'Cd²⁺','Co2+':'Co²⁺',
 'Mn2+':'Mn²⁺','Zn2+':'Zn²⁺','Sr2+':'Sr²⁺',
 'Fe2+':'Fe²⁺','Fe3+':'Fe³⁺','Al3+':'Al³⁺',
 'Na+':'Na⁺','Ag+':'Ag⁺','Hg+':'Hg⁺','Hg2+':'Hg²⁺',
 'K4[Fe(CN)6]':'K₄[Fe(CN)₆]',
 'KNO3':'KNO₃','KMnO4':'KMnO₄', 'MnO2':'MnO₂',
 'N2O5':'N₂O₅','N2O3':'N₂O₃','N2O':'N₂O','N2':'N₂','Cl2':'Cl₂',
 'K3Fe(CN)6':'K₃Fe(CN)₆','Fe4[Fe(CN)6]3':'Fe₄[Fe(CN)₆]₃',
 'Fe[Fe(CN)6]':'Fe[Fe(CN)₆]',
 '[Ag(NH4)2]':'[Ag(NH₄)₂]','[Ag(NH3)2]':'[Ag(NH₃)₂]',
 '(NH4)2C2O4':'(NH₄)₂C₂O₄','(NH4)2CO3':'(NH₄)₂CO₃',
 '(NH4)2SO4':'(NH₄)₂SO₄',
 'CH3COO':'CH₃COO', 'Pb(CH3COO)2':'Pb(CH₃COO)₂',
 'Ca(ClO4)2':'Ca(ClO₄)₂','Cu(BO2)2':'Cu(BO₂)₂',
 'H2SO4':'H₂SO₄','HNO3':'HNO₃','H2S':'H₂S','H2O':'H₂O','H2':'H₂',
 'NH4NO3':'NH₄NO₃','NH4Cl':'NH₄Cl','NH4OH':'NH₄OH','NH3':'NH₃',
 'K2CrO4':'K₂CrO₄','Na2CrO4':'Na₂CrO₄','Ag2CrO4':'Ag₂CrO₄',
 'FeSO4':'FeSO₄','CaSO4':'CaSO₄','PbSO4':'PbSO₄',
 'CaCl2':'CaCl₂','PbCl2':'PbCl₂','CaCO3':'CaCO₃',
 'BaCrO4':'BaCrO₄','PbCrO4':'PbCrO₄','CuBO2':'CuBO₂',
 'AgNO3':'AgNO₃','SO2':'SO₂','SO3':'SO₃',
 'Fe(OH)3':'Fe(OH)₃','Cu(OH)2':'Cu(OH)₂',
 'Zn(OH)2':'Zn(OH)₂','Al(OH)3':'Al(OH)₃',
 'Mg(OH)2':'Mg(OH)₂','Ca(OH)2':'Ca(OH)₂',
 'NH2':'NH₂', 'K2HgI4':'K₂HgI₄',
}

def print_notation(text):
    for raw,correct in sorted(FORMULAS.items(),key=lambda pair:-len(pair[0])):
        text=text.replace(raw,correct)
    return text

def crop(doc,pdf_page,name,rect):
    matrix=pymupdf.Matrix(300/72,300/72)
    img=Image.open(io.BytesIO(doc[pdf_page-1].get_pixmap(matrix=matrix,
        clip=pymupdf.Rect(rect),alpha=False).tobytes('png')))
    PANELS.mkdir(parents=True,exist_ok=True)
    out=io.BytesIO();img.save(out,format='PNG',optimize=True,dpi=(300,300))
    raw=out.getvalue();(PANELS/name).write_bytes(raw)
    return {'file':name,'source_pdf_page':pdf_page,'pdf_rect':list(rect),
            'sha256':hashlib.sha256(raw).hexdigest(), 'slot':'stem',
            'visual_review_status':'compared_with_rendered_pdf_page'}

def parse(row):
    n=row['question_number'];raw=row['raw_text_candidate']
    markers=list(MARKER.finditer(raw));labels=''.join(m[1] for m in markers)
    if n in (29,34,35):
        assert labels=='12341234',(n,labels)
        markers=markers[-4:]
    else:assert labels=='1234',(n,labels)
    stem=clean(raw[:markers[0].start()]);stem=re.sub(r'^\d+\.\s*','',stem)
    options={label:clean(raw[m.end():markers[i+1].start() if i<3 else len(raw)])
             for i,(m,label) in enumerate(zip(markers,'ABCD'))}
    if n in (29,34,35):
        titles={29:'List–I (Molecule)   List–II (Characteristic Odour)',
                34:'List–I (Basic Radical)   List–II (Group)',
                35:'List–I (Cations)   List–II (Group reagent)'}
        stem=titles[n]
        for label in 'ABCD':
            digits=options[label].split()
            assert len(digits)==4 and all(d in '1234' for d in digits),(n,label,digits)
            options[label]=', '.join(f'{p}–{digit}' for p,digit in zip('PQRS',digits))
    if n==40:
        # The source text layer drops bromine's subscript in two answer slots.
        options['A']='Br₂';options['B']='Br₂ + NO₂'
    if n==36:
        stem=('Statement-1 : On passing CO₂ gas through lime water, the solution turns milky.\n'
              'because\nStatement-2 : Acid-Base (neutralisation) reaction takes place.')
    if row['pdf_page'] in REVIEWED_PAGES:
        stem=print_notation(stem)
        options={label:print_notation(text) for label,text in options.items()}
    assert stem and len(options)==4 and all(options.values()),(n,stem,options)
    return stem,options

def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SHA
    raw=json.loads(CANDIDATE.read_text());rows=[r for r in raw if r['section']=='CPI']
    digits=''.join(runpy.run_path(str(ROOT/'scripts/test-practical-chemistry-source-keys.py'))['PRINTED']['CPI'])
    assert len(rows)==len(digits)==90
    doc=pymupdf.open(SOURCE);records=[];figs={}
    for n,(row,digit) in enumerate(zip(rows,digits),1):
        assert row['code']==f'CPI{n:03}' and row['key_candidate']=='ABCD'[int(digit)-1]
        stem,choices=parse(row)
        reviewed=row['pdf_page'] in REVIEWED_PAGES
        panels=[]
        if n in STEM_PANELS and reviewed:
            page,rect=STEM_PANELS[n]
            name=f'inorganic-q{n}-stem.png' if n in (29,34,35) else (
                'inorganic-q38-40-passage.png' if n<=40 else 'inorganic-q41-42-passage.png')
            if name not in figs:figs[name]=crop(doc,page,name,rect)
            panels=[figs[name]]
        records.append({'id':f'chemistry-practical-chemistry-cpi-q{n}',
          'code':row['code'],'pdf_page':row['pdf_page'],'printed_page':row['printed_page'],
          'source_pdf':SOURCE.name,'source_sha256':SHA,
          'printed_key':'ABCD'[int(digit)-1],
          'question_text':stem if reviewed else None,
          'options':choices if reviewed else None,
          'unreviewed_question_text_candidate':None if reviewed else stem,
          'unreviewed_options_candidate':None if reviewed else choices,
          'raw_text_candidate':row['raw_text_candidate'],
          'stem_panels':panels,'option_panels':{},
          'reviewed_fields':['printed_key','stem','four_ordered_choices','figures'] if reviewed else ['printed_key'],
          'unresolved_fields':[] if reviewed else ['stem','options','figures','notation'],
          'review_status':'compared_with_rendered_print' if reviewed else 'needs_source_review'})
    assert len(figs)==5 and sum(r['review_status']=='compared_with_rendered_print' for r in records)==90
    DEST.write_text(json.dumps({'status':'INORGANIC SOURCE LEDGER — 90/90; FINAL PUBLISHED-ROW REVIEW IN SEPARATE FIXTURE',
      'source_sha256':SHA,'question_count':90,'printed_key_cells_independently_checked':90,
      'source_reviewed_stems_and_options':90,'unreviewed_question_count':0,
      'unique_reviewed_stem_panels':5,'questions':records},ensure_ascii=False,indent=2)+'\n')
    print('Inorganic source ledger: 90 stems / 360 ordered choices / 5 panels / 90 keys; verify publication separately')
if __name__=='__main__':main()
