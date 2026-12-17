#!/usr/bin/env python3
"""Inventory attached Physics exercise grids; creates NO live Practice banks.

The source files are ignored in source-pdfs/. Text-layer key candidates are NOT
an independent reading of the printed page or evidence of a usable question.
"""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'source-pdfs'
# Exercise page spans include the printed answer grid. Some PDFs contain several
# chapters, so never infer their scope from the filename alone.
SPECS = [
 ('EXERCISE - KINEMATICS (1).pdf', 'Motion in a Straight Line / Motion in a Plane', ((2,22),(23,27),(28,30))),
 ('Circular Motion - Exercise (1).pdf', 'Motion in a Plane (Circular Motion)', ((2,9),(10,12),(13,13))),
 ('Work_ Energy and Power - Exercise (1).pdf', 'Work, Energy and Power', ((2,9),(10,12),(13,14))),
 ('Rotational Motion - Exercise (1).pdf', 'Rotational Motion', ((2,11),(12,16),(17,18))),
 ('Gravitation - Exercise (1).pdf', 'Gravitation', ((2,13),(14,17),(18,19))),
 ('Properties of Matter and Fluid Mechanics - Exercise (1).pdf', 'Mechanical Properties of Solids / Fluids', ((2,11),(12,16),(17,19))),
 ('EXERCISE- THERMAL PHYSICS (1).pdf', 'Thermal Properties / Thermodynamics / Kinetic Theory', ((2,25),(26,33),(34,36))),
 ('EXERCISE - SHM  (1).pdf', 'Oscillations', ((2,10),(11,14),(15,17))),
 ('EXERCISE - WAVE MOTION (1).pdf', 'Waves', ((2,11),(12,14),(15,17))),
 ('EXERCISE- ELECTROSTATICS  (1).pdf', 'Electric Charges and Fields / Electrostatic Potential and Capacitance', ((2,10),(11,15),(16,19))),
 ('EXERCISE- CURRENT ELECTRICITY (1).pdf', 'Current Electricity', ((2,14),(15,21),(22,26))),
 ('EXERCISE- MAGNETIC EFFECT OF CURRENT AND MAGNETISM (1).pdf', 'Moving Charges and Magnetism / Magnetism and Matter', ((2,13),(14,20),(21,28))),
 ('Electromagnetic Induction and EM Waves - Exercise (1).pdf', 'Electromagnetic Induction (already in Practice)', ((2,11),(12,14),(15,18))),
 ('RAY OPTICS PDF (1).pdf', 'Ray Optics and Optical Instruments', ((2,9),(10,14),(15,17))),
 ('EXERCISE- WAVE OPTICS (1).pdf', 'Wave Optics', ((2,11),(12,15),(16,17))),
 ('EXERCISE- MODERN PHYSICS-1 (1).pdf', 'Dual Nature of Radiation and Matter (review each question)', ((2,9),(10,13),(14,17))),
 ('MODERN PHYSICS 2 EX (1).pdf', 'Nuclei (review each question)', ((2,5),(6,7),(8,9))),
 ('EXERCISE- MODERN PHYSICS- 3 (1).pdf', 'Atoms', ((2,3),(4,6),(7,7))),
 ('Semiconductor and Digital Electronics and POC - Exercise (1).pdf', 'Semiconductor Electronics', ((2,9),(10,15),(16,19))),
]
NUMBER = re.compile(r'(?m)^\s*(\d{1,3})\.[ \t]*(?=\n|[A-Z])')
CODE = re.compile(r'(?m)^\s*([A-Z]{2,4}\d{3,5})\s*$')


def key_candidate(text):
    # Some sheets omit the literal heading ANSWER KEY (e.g. Modern Physics III/I).
    text = text.rsplit('ANSWER KEY', 1)[-1].split('$//')[0].split('Hint :')[0]
    tokens = re.findall(r'Que\.|Ans\.|Bonus|\d+(?:,\d+)?|[A-Za-z]+', text)
    start = next((i for i,t in enumerate(tokens) if t == 'Que.'), None)
    if start is None: raise ValueError('no Que./Ans. grid')
    tokens = tokens[start:]
    out = {}
    i = 0
    while i < len(tokens) and tokens[i] == 'Que.':
        i += 1
        nums = []
        while i < len(tokens) and tokens[i] != 'Ans.':
            if not tokens[i].isdigit(): raise ValueError(f'unexpected question-grid token {tokens[i]}')
            nums.append(int(tokens[i])); i += 1
        if i == len(tokens): raise ValueError('missing Ans. label')
        i += 1
        answers = []
        while i < len(tokens) and tokens[i] != 'Que.':
            token = tokens[i]
            if token == 'Bonus': answers.append('Bonus')
            elif re.fullmatch(r'[1-4](?:,[1-4])?',token):
                values = [int(x) for x in token.split(',')]
                answers.append(values[0] if len(values)==1 else values)
            else: break  # Figure labels / footer after the grid, not answer cells.
            i += 1
        if len(nums) != len(answers):
            raise ValueError(f'grid row has {len(nums)} numbers and {len(answers)} answers')
        for n,a in zip(nums,answers):
            if n in out: raise ValueError(f'duplicate grid cell {n}')
            out[n] = a
    if sorted(out) != list(range(1,len(out)+1)):
        raise ValueError('grid numbering has gaps or is noncontiguous')
    return [out[n] for n in range(1,len(out)+1)]


def main():
    records = []
    for name, target, spans in SPECS:
        raw = (SOURCE / name).read_bytes()
        doc = pymupdf.open(stream=raw, filetype='pdf')
        sections = []
        for exercise,(start,end) in enumerate(spans,1):
            rows = []
            codes = []
            for page_no in range(start,end+1):
                text = doc[page_no-1].get_text().split('ANSWER KEY')[0]
                rows += [(page_no,int(n)) for n in NUMBER.findall(text)]
                codes += CODE.findall(text)
            key = None; error = None
            try: key = key_candidate(doc[end-1].get_text())
            except ValueError as exc: error = str(exc)
            numbers = [n for _,n in rows]
            sections.append({'exercise': f'ex{exercise}', 'question_pages': list(range(start,end+1)),
                             'printed_key_pdf_page': end, 'question_number_markers': len(rows),
                             'text_layer_numbers_contiguous': numbers == list(range(1,len(numbers)+1)),
                             'number_marker_anomalies': {'missing':sorted(set(range(1,max(numbers,default=0)+1))-set(numbers)),
                               'duplicate': sorted(n for n,c in Counter(numbers).items() if c>1)},
                             'text_layer_key_candidate': key, 'text_layer_key_error': error,
                             'candidate_key_cells': len(key) if key else 0,
                             'irregular_key_cells': {str(n): a for n,a in enumerate(key or [],1) if not isinstance(a,int)},
                             'publisher_codes': len(codes),
                             'publisher_code_count_matches_key': len(codes) == len(key or []),
                             'publisher_code_prefixes': dict(sorted(Counter(c[:2] for c in codes).items())),
                             'print_reviewed': False, 'published': 0})
        records.append({'source_pdf':name,'sha256':hashlib.sha256(raw).hexdigest(),
                        'pdf_pages':len(doc),'chapter_intent_not_final':target,'sections':sections})
    result = {'status':'INTAKE ONLY; no new Practice banks', 'sources':records,
              'duplicate_exclusions':['Reproductive Health attachment is byte-for-byte identical to the published Biology source.',
                 'The standalone EMI exercises reproduce PDF pages 68–84 of the 128-page Magnetism/EMI/AC attachment; EMI already has 143 Practice questions.',
                 'The 128-page attachment also contains an Alternating Current exercise section (PDF pages 113–128); the existing Alternating Current bank has 127 questions.'],
              'key_candidates_are_not_print_review':True,'source_reviewed_questions':0,'published_questions':0}
    out=ROOT/'data/pdf-new-physics-intake.json'
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    for source in records:
        print(f"{source['source_pdf']}: {source['pdf_pages']}p → {source['chapter_intent_not_final']}")
        for s in source['sections']:
            print(f"  {s['exercise']}: {s['question_number_markers']} markers, contiguous={s['text_layer_numbers_contiguous']}; "
                  f"key={s['candidate_key_cells'] or s['text_layer_key_error']}; codes={s['publisher_codes']}")
    print('ZERO reviewed or published; duplicate bundled sections excluded from counts')


if __name__=='__main__': main()
