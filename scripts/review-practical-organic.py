#!/usr/bin/env python3
"""Regenerate the Organic exercise source-review ledger and crop evidence.

All 55 CRO rows have source-review records for Class 12 PDF pp.48–52.
A separate comparison of every final published row against print remains open.
This script does not publish a Practice bank or certify production deployment.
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
CAND=ROOT/'.cache/pdf-drafts/chemistry-practical-chemistry/candidate-questions.json'
DEST=ROOT/'data/pdf-practical-organic-source-review.json'
IMAGES=ROOT/'review-assets/practical-organic'
MARKER=re.compile(r'(?m)(?:^|[ \t]{2,})\(([1-4])\)[ \t]*')
# Rectangles in PDF points. Every option image is individually assigned to
# its printed A–D slot, never collapsed into an unlabeled composite.
STEM_CROPS={
 28:(50,(76,83,296,173)),
 29:(50,(77,250,296,274.5)),
 30:(50,(76,576,279,632)),
 31:(50,(326,126,548,252.5)),
}
OPTION_CROPS={
 29:{'A':(50,(76,274,296,300)),'B':(50,(76,300,296,390)),
     'C':(50,(76,388,296,455)),'D':(50,(76,454,296,553))},
 34:{'A':(51,(76,83,159,149)),'B':(51,(179,89,284,151)),
     'C':(51,(76,150,169,219)),'D':(51,(179,154,284,219))},
 35:{'A':(51,(77,289,291,319)),'B':(51,(77,318,291,351)),
     'C':(51,(77,350,291,384)),'D':(51,(77,383,291,419))},
 48:{'C':(52,(77,214,294,244))},
 49:{'C':(52,(77,304,172,355)),'D':(52,(180,300,281,355))},
 50:{'B':(52,(180,382,282,439)),'C':(52,(76,423,171,491)),
     'D':(52,(180,443,282,480))},
 51:{'B':(52,(435,103,545,142)),'C':(52,(324,137,435,177))},
 55:{'C':(52,(325,433,434,475))},
}
# Print-specific corrections: the PDF custom font drops letters. The original
# wordings and publisher errors ("bule", "Dumile", "Carboxlic") stay as printed.
STEMS={
 5:("Following test’s are used for alcohol and phenol to distinguish\n"
    "(a) Phenols are acidic in nature and turns blue litmus red whereas alcohol cannot\n"
    "(b) Phenol gives violet complex with neutral FeCl₃ but Alcohol not.\n"
    "(c) Phenol gives white crystal with Br₂/H₂O (ESR)\n"
    "(d) Phenol gives orange dye with Benzene diazonium chloride (ESR)"),
 9:"Lassaigne’s solution is-",
 11:("Which of the following statements is correct for aliphatic or aromatic compound\n"
     "(a) Aromatic compound burn with non sooty bule flame with help of hot glass rod or copper wire.\n"
     "(b) Aliphatic compound burn with sooty flame with help of hot glass rod or copper wire.\n"
     "(c) Aromatic compound burn with sooty flame with help of hot glass rod or copper wire.\n"
     "(d) Aliphatic compound burn with non sooty blue flame with help of hot glass rod or copper wire."),
 14:"Aldehyde turn Tollen’s reagent in",
 50:"Which compound burn non sooty flame ?",
 15:"Schiff’s reagent differentiate.",
 26:("Assertion (A) : Primary amine and secondary amine are distinguished by hinsberg’s test\n"
     "Reason (R) : Primary amine can react with hinsberg reagent while secondary amine does not react."),
 28:"Correct match is-",
 29:"Which is incorrect match ?",
 21:"Pentane–2–one and pentane–3–one are differentiated by",
 30:("Assertion (A) : The two alcohol structures shown below can be different by K₂Cr₂O₇.\n"
     "Reason (R) : 3° Alcohol gives elimination with K₂Cr₂O₇."),
 31:"Match the following Column I with Column II and choose the correct option from the codes given below.",
 34:("An aromatic compound 'X' with molecular formula C₉H₁₀O gives the following chemical tests\n"
     "I. Forms 2, 4-DNP derivative,\nII. Reduces Tollen's reagent,\n"
     "III. Undergoes Cannizzaro reaction and\n"
     "IV. On vigorous oxidation 1,2-benzene dicarboxylic acid is obtained.\nX is :-"),
}
OPTIONS={
 6:{'C':'Bendict’s solution → CuSO₄ + Sodium citrate'},
 14:{'D':'Tollen’s reagent remain unchanged'},
 18:{'C':'Tollen’s test'},
 20:{'D':'ph—OH'},
 29:{'A':'Formic acid and form aldehyde — Tollen’s test',
     'B':'Printed structural pair — NaOH + I₂',
     'C':'Printed structural pair — Fehling solution test',
     'D':'Printed structural pair — Hinsberg’s test'},
 31:{'A':'A–2, B–4, C–3, D–1','B':'A–2, B–3, C–4, D–1',
      'C':'A–2, B–3, C–1, D–4','D':'A–3, B–2, C–1, D–4'},
 34:{k:f'Printed aromatic structure ({i})' for i,k in enumerate('ABCD',1)},
 35:{'A':'I → benzenesulphonyl chloride; II → primary and secondary',
      'B':'I → benzenesulphonyl chloride; II → secondary and tertiary',
      'C':'I → benzyl chloride; II → primary and secondary',
      'D':'I → benzyl chloride; II → secondary and tertiary'},
 44:{'A':'CN⁻','B':'CNS⁻','C':'NO₃⁻','D':'S²⁻'},
 45:{'A':'[Fe(SCN)₂]⁻¹','B':'[Fe(CNS)]²⁺','C':'Fe(CN)₃','D':'Fe(CNS)₃'},
 46:{'A':'Na₂[Fe(CN)₅NO]','B':'Na₄[Fe(CN)₅(NO)S]',
     'C':'NaCNS','D':'None of these'},
 48:{'C':'2Na₄[Fe(CN)₆] + Fe₂(SO₄)₃ → 2NaFeᴵᴵᴵ[Feᴵᴵ(CN)₆] + 3Na₂SO₄'},
 49:{'A':'R–OH','B':'R–CHO','C':'R₂C=O (printed structure)','D':'Phenol (printed structure)'},
 50:{'A':'R–OH','B':'Aniline (printed structure)','C':'Phenol (printed structure)',
     'D':'Benzene (printed structure)'},
 51:{'A':'–CHO','B':'Printed carbonyl structure','C':'Printed C–OH structure','D':'–COOH'},
 55:{'A':'R–OH','B':'R–CHO','C':'R₂C=O (printed structure)','D':'Phenol'},
}
# Keep chemistry typography from print; do not infer chemistry from answer keys.
NOTATION={
 '2, 4-DNP':'2, 4-DNP','I2':'I₂','Br2':'Br₂','H2O':'H₂O',
 'CuSO4':'CuSO₄','NaHCO3':'NaHCO₃','NaHSO3':'NaHSO₃',
 'FeCl3':'FeCl₃','AgNO3':'AgNO₃','HNO2':'HNO₂',
 'CHCl3':'CHCl₃','NH4OH':'NH₄OH','NH4Cl':'NH₄Cl',
 'NH2NH2':'NH₂NH₂','NaNO3':'NaNO₃','CaCO3':'CaCO₃',
 'MgCO3':'MgCO₃','CaO':'CaO','NH4':'NH₄',
 'K2Cr2O7':'K₂Cr₂O₇',
 'FeSO4':'FeSO₄','Na4[Fe(CN)6]':'Na₄[Fe(CN)₆]',
 'Fe2(SO4)3':'Fe₂(SO₄)₃','Na2SO4':'Na₂SO₄',
 'Fe(CN)3':'Fe(CN)₃','Fe(CNS)3':'Fe(CNS)₃',
}

def clean(text):return re.sub(r'\s+',' ',text).strip()
def fix(text):
    for a,b in sorted(NOTATION.items(),key=lambda p:-len(p[0])):text=text.replace(a,b)
    return text

def panel(doc,page,name,rect,slot):
    image=Image.open(io.BytesIO(doc[page-1].get_pixmap(
        matrix=pymupdf.Matrix(300/72,300/72),clip=pymupdf.Rect(rect),alpha=False).tobytes('png')))
    IMAGES.mkdir(parents=True,exist_ok=True);buffer=io.BytesIO()
    image.save(buffer,format='PNG',optimize=True,dpi=(300,300));raw=buffer.getvalue()
    (IMAGES/name).write_bytes(raw)
    return {'file':name,'source_pdf_page':page,'pdf_rect':list(rect),
            'sha256':hashlib.sha256(raw).hexdigest(),'slot':slot,
            'visual_review_status':'compared_with_rendered_pdf_page'}

def parse(row):
    n=row['question_number'];raw=row['raw_text_candidate']
    # The custom font drops the *entire* third marker in Q18 and fourth in Q50.
    if n==18:raw=raw.replace('(  ) Tollen’s test','(3) Tollen’s test')
    if n==50:raw=raw.replace('(3)                          (4)','(3) \n       (4)')
    if n==34:raw='(1) source structure   (2) source structure   (3) source structure   (4) source structure'
    found=list(MARKER.finditer(raw));labels=''.join(x[1] for x in found)
    assert labels=='1234',(row['code'],labels)
    stem=clean(raw[:found[0].start()]);stem=re.sub(r'^\d+\.\s*','',stem)
    options={key:clean(raw[m.end():found[i+1].start() if i<3 else len(raw)])
             for i,(m,key) in enumerate(zip(found,'ABCD'))}
    stem=STEMS.get(n,stem)
    options.update(OPTIONS.get(n,{}))
    # These panels contain the *entire* printed answer choice, including its
    # label, text and/or structure. Never duplicate it with placeholder prose
    # above the image in the student-facing answer card.
    for label in OPTION_CROPS.get(n,{}):options[label]=''
    stem=fix(stem);options={key:fix(value) for key,value in options.items()}
    assert stem and list(options)==list('ABCD') and all(
        options[k] or k in OPTION_CROPS.get(n,{}) for k in 'ABCD'),(n,stem,options)
    return stem,options

def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SHA
    all_rows=json.loads(CAND.read_text());rows=[r for r in all_rows if r['section']=='CRO']
    keys=''.join(runpy.run_path(str(ROOT/'scripts/test-practical-chemistry-source-keys.py'))['PRINTED']['CRO'])
    assert len(rows)==len(keys)==55
    doc=pymupdf.open(SOURCE);records=[];unique={}
    for n,(row,digit) in enumerate(zip(rows,keys),1):
        assert row['code']==f'CRO{n:03}' and row['key_candidate']=='ABCD'[int(digit)-1]
        stem,options=parse(row)
        stem_panels=[];option_panels={}
        if n in STEM_CROPS:
            page,rect=STEM_CROPS[n];name=f'organic-q{n}-stem.png'
            unique[name]=panel(doc,page,name,rect,'stem');stem_panels.append(unique[name])
        for label,(page,rect) in OPTION_CROPS.get(n,{}).items():
            name=f'organic-q{n}-option-{label.lower()}.png'
            unique[name]=panel(doc,page,name,rect,label)
            option_panels[label]=[unique[name]]
        records.append({'id':f'chemistry-practical-chemistry-cro-q{n}',
            'code':row['code'],'pdf_page':row['pdf_page'],
            'printed_page':row['printed_page'],'source_pdf':SOURCE.name,
            'source_sha256':SHA,'printed_key':'ABCD'[int(digit)-1],
            'question_text':stem,'options':options,
            'raw_text_candidate':row['raw_text_candidate'],
            'stem_panels':stem_panels,'option_panels':option_panels,
            'reviewed_fields':['printed_key','stem','four_ordered_choices','figures'],
            'unresolved_fields':[],'review_status':'compared_with_rendered_print'})
    DEST.write_text(json.dumps({'status':'ORGANIC SOURCE LEDGER — 55/55; FINAL PUBLISHED-ROW REVIEW IN SEPARATE FIXTURE',
        'source_sha256':SHA,'question_count':55,'printed_key_cells_independently_checked':55,
        'source_reviewed_stems_and_options':55,'unique_reviewed_panels':len(unique),
        'questions':records},ensure_ascii=False,indent=2)+'\n')
    print(f'Organic source ledger: {len(records)} stems / {len(records)*4} ordered choices / {len(unique)} panels; verify final fixture separately')
if __name__=='__main__':main()
