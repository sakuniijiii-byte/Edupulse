#!/usr/bin/env python3
"""OCR and structural QA for the per-exercise question JSON/figure ZIP outputs.

Requires Pillow, RapidOCR (rapidocr-onnxruntime), and opencv-python-headless.
Run after extract-exercise-pdfs.py. Records every image's OCR and writes audit
results alongside the data; known chart labels are reviewed explicitly.
"""
import hashlib
import io
import json
import re
import zipfile
from pathlib import Path

from PIL import Image
from rapidocr_onnxruntime import RapidOCR

ROOT = Path(__file__).resolve().parents[1]
DATA, IMAGES = ROOT / 'data', ROOT / 'images'
# OCR sees '(A)' / '(B)' here. They are concentration column labels *inside*
# the printed table, not answer choices. This specific image was inspected.
REVIEWED = {
    **{('chemistry-reaction-mechanism-ex1', f'Q26_fig{i}.png'):
       'Printed p.4 Q26: (a)–(d) label the four separately cropped carbocations in the question stem, not answer choices; source-compared.'
       for i in range(1,5)},
    ('chemistry-reaction-mechanism-ex1', 'Q31_fig1.png'):
        'Printed p.4 Q31: four complete numbered stability comparisons are the question material; the choices refer to their row numbers. Source-compared.',
    ('chemistry-reaction-mechanism-ex1', 'Q36_fig1.png'):
        'Printed p.5 Q36: (I)–(III) label the three complete carbanions in the question stem, not answer options; visually source-compared.',
    **{('chemistry-reaction-mechanism-ex1', f'Q41_fig{i}.png'):
       'Printed p.5 Q41: complete aniline choice including its original printed option number; ring and all NH/methyl bonds were visually checked. No adjacent question text.'
       for i in range(1,4)},
    ('chemistry-reaction-mechanism-ex1', 'Q37_fig4.png'):
        'Printed p.5 Q37: complete cyclopentadienyl anion with original (4) choice label; intact negative charge and both double bonds were source-compared.',
    **{('chemistry-reaction-mechanism-ex1', f'Q45_fig{i}.png'):
       'Printed p.6 Q45: source-compared complete phenol with its (A)–(D) compound label; the separate acidity-order answers are text-only.'
       for i in range(1,5)},
    **{('chemistry-reaction-mechanism-ex1', f'Q49_fig{i}.png'):
       'Printed p.6 Q49: complete source-compared basicity ranking is this choice, including its internal printed answer number and three distinct amino-aromatic structures.'
       for i in range(1,5)},
    **{('chemistry-reaction-mechanism-ex1', f'Q51_fig{i}.png'):
       'Printed p.6 Q51: source-compared intact aromatic/antiaromatic cyclic choice, including printed answer number and the charge where present.'
       for i in range(1,5)},
    **{('chemistry-reaction-mechanism-ex1', f'Q{q}_fig{i}.png'):
       'Printed p.7: one complete source-reviewed alkene or carbonyl answer with its internal printed answer number; not adjacent question text.'
       for q in (55,56) for i in range(1,4)},
    **{('chemistry-reaction-mechanism-ex2', f'Q{q}_fig{i}.png'):
       'Printed Exercise II pp.8–9: complete molecular answer with original (1)–(4) label; compared against printed order.'
       for q in (1,12) for i in range(1,5)},
    **{('chemistry-reaction-mechanism-ex2', f'Q{q}_fig1.png'):
       'Printed Exercise II pp.8–9: complete labelled (I)–(III)/(i)–(iv) source diagram belongs to stem, not choices.'
       for q in (2,3,4,6,9,10,13)},
    **{('chemistry-reaction-mechanism-ex2', f'Q{q}_fig{i}.png'):
       'Printed Exercise II pp.10–11: a complete, separately assigned source choice, including its original (1)–(4) label.'
       for q in (20,23,24,26) for i in range(1,5)},
    ('chemistry-reaction-mechanism-ex2','Q28_fig1.png'):
       'Printed p.11 Q28: all seven (i)–(vii) aromaticity structures and charges form one stem panel, not individual answer choices.',
    **{('chemistry-reaction-mechanism-ex3', f'Q{q}_fig{i}.png'):
       'Printed Exercise III pp.13–15: intact source numbered chemical answer choice (1)–(4); bonds, charges and original label were visually compared.'
       for q in (4,5,6,13,17,22) for i in range(1,5)},
    **{('chemistry-reaction-mechanism-ex3', f'Q{q}_fig1.png'):
       'Printed Exercise III pp.13–16: one complete source-labelled (a)–(d)/(I)–(IV) stem diagram, not separate answer alternatives.'
       for q in (1,2,8,9,12,20,29)},
    ('physics-basic-mathematics-and-vectors-ex1', 'Q14_fig1.png'):
        'Physics PDF p.3 Q14: inspected complete input→double/add three→square-root→output function-machine diagram. The OCR words are the printed box labels, not leaked choice text.',
    ('chemistry-amines-ex3', 'Q3_fig1.png'):
        'PDF p.11 Q3: source-checked two-row reaction; A, B and C label chemical intermediates identified by the question, not answer options.',
    ('chemistry-classification-and-nomenclature-ex3', 'Q3_fig1.png'):
        'PDF p.10 Q3: (a)–(d) are printed labels for naphthalene, biphenyl, toluene and diphenylmethane in the stem. The answer options are text-only codes below the diagram.',
    ('chemistry-classification-and-nomenclature-ex3', 'Q20_fig1.png'):
        'PDF p.12 Q20: source-checked complete Column-I A–D structures and Column-II X–W names. The labels and names belong to the matching question, not answer-choice cards; printed A–D code rows are outside this crop.',
    ('chemistry-haloalkanes-and-haloarenes-ex1', 'Q13_fig1.png'):
        'PDF p.2 Q13: (a)–(d) label four complete tertiary, secondary, primary and methyl halide stem compounds; the separate (1)–(4) ordering answers are outside the crop.',
    ('chemistry-coordination-compounds-ex1', 'Q69_fig1.png'):
        'PDF p.6 Q69: complete source-cropped octahedral A/B/M ligand-placement diagram. A and B are ligand labels within the stem, not answer choices.',
    ('chemistry-p-block-ex3', 'Q15_fig1.png'):
        'PDF p.12 Q15: source-compared phosphorus transformations at 803 K and 573 K. Red P, white P, X/Y and arrow conditions are diagram labels, not answers.',
    ('chemistry-p-block-ex2', 'Q24_fig1.png'):
        'PDF p.9 Q24: source-compared full matching table. (a)–(d) are compound labels, (i)–(iv) are formula labels; four separate code answers are below the crop.',
    ('chemistry-p-block-ex2', 'Q28_fig1.png'):
        'PDF p.9 Q28: source-compared carbon allotrope/properties table. A–D and I–IV are matching labels inside the stem, not answer-card markers.',
    ('chemistry-p-block-ex2', 'Q31_fig1.png'):
        'PDF p.10 Q31: source-compared complete sulphur oxoacid/bond-count matching columns; A–D and I–IV are printed table labels, not answer markers.',
    ('chemistry-haloalkanes-and-haloarenes-ex2', 'Q15_fig1.png'):
        'Printed p.8 Q15: (A)–(D) are the four reactant/reagent cases named in the question stem; their answer choices are separate numbered combinations below the crop.',
    ('chemistry-haloalkanes-and-haloarenes-ex2', 'Q6_fig1.png'):
        'Printed p.6 Q6: (a) elimination, (b) substitution and (c) addition are three labelled reaction schemes in the question stem, not printed answer markers; all reactants and products were inspected.',
    ('chemistry-haloalkanes-and-haloarenes-ex1', 'Q28_fig3.png'):
        'Printed p.4 Q28 choice (3) complete 2,4-dinitrochlorobenzene to dinitrophenol reaction with (i) NaOH 358 K and (ii) H+; OCR confuses the second Roman numeral, not an answer marker.',
    ('chemistry-haloalkanes-and-haloarenes-ex1', 'Q14_fig1.png'):
        'PDF p.3 Q14: full printed two-arrow CH≡CH/CH3MgBr and CH3–I reaction, with A (gas), B and C labels. These are question intermediates, not answer-choice text.',
    ('chemistry-amines-ex3', 'Q20_fig1.png'):
        'PDF p.13 Q20: complete printed reaction sequence; A through E are intermediate/product labels inside the stem, not answer-choice markers. Room temperature, NaNO2/Cu/heat and Fe/HCl were visually checked.',
    ('chemistry-amines-ex2', 'Q21_fig1.png'):
        'PDF p.9 Q21: source-checked nitrobenzene reaction, printed steps (i)–(iv) and product label (P); none are answer-choice markers.',
    ('chemistry-amines-ex2', 'Q15_fig1.png'):
        'PDF p.8 Q15: source-checked continuous tribromoaniline -> diazonium chloride -> tribromobenzene reaction. OCR reads reagent R and chemical Br labels; they are integral to the question, not choices.',
    ('chemistry-amines-ex2', 'Q1_fig1.png'):
        'PDF p.6 Q1: complete phenyl diazonium salt + aniline reaction and yellow dye A. The two (A) labels name the reactant/product in the stem, not answer-card markers; source-compared.',
    ('chemistry-amines-ex1', 'Q26_fig1.png'):
        'PDF p.4 Q26: complete two-row aniline → A → B → C → D reaction. OCR recognizes A/B/C/D as internal intermediate labels, not answer-choice markers; inspected against the printed source.',
    **{(stem, f'Q{q}_fig{i}.png'):
       'PDF-checked whole reaction/option row; chemical text belongs in this choice image, not leaked from another question.'
       for stem, q, count in [
           ('chemistry-haloalkanes-and-haloarenes-ex1', 20, 4),
           ('chemistry-amines-ex2', 23, 5),
           ('chemistry-amines-ex3', 30, 5),
           ('chemistry-alcohols-phenols-and-ethers-ex2', 15, 5),
           ('chemistry-haloalkanes-and-haloarenes-ex3', 12, 4),
           ('chemistry-reaction-mechanism-ex1', 21, 4),
           ('chemistry-alcohols-phenols-and-ethers-ex1', 32, 4),
           ('chemistry-amines-ex3', 26, 5),
           ('chemistry-amines-ex3', 12, 4),
           ('chemistry-reaction-mechanism-ex1', 29, 4),
           ('chemistry-reaction-mechanism-ex1', 54, 4),
           ('chemistry-amines-ex3', 14, 4),
       ] for i in range(1, count + 1)},
    # These are complete, PDF-compared stem panels. Their (a)–(f) labels
    # identify structures referenced by the text-only answer rankings.
    ('chemistry-alcohols-phenols-and-ethers-ex3', 'Q15_fig1.png'):
        'Source-PDF stem reaction: (a) and (b) label the reaction steps, not answer choices.',
    **{(stem, image): 'Source-PDF stem panel: lettered structures are not numbered answer choices.'
       for stem, image in [
           ('chemistry-classification-and-nomenclature-ex1', 'Q17_fig1.png'),
           ('chemistry-classification-and-nomenclature-ex1', 'Q20_fig1.png'),
           ('chemistry-classification-and-nomenclature-ex1', 'Q49_fig1.png'),
           ('chemistry-haloalkanes-and-haloarenes-ex3', 'Q5_fig1.png'),
           ('chemistry-haloalkanes-and-haloarenes-ex3', 'Q5_fig2.png'),
           ('chemistry-reaction-mechanism-ex1', 'Q44_fig1.png'),
           ('chemistry-reaction-mechanism-ex1', 'Q52_fig1.png'),
       ]},
    ('chemistry-atomic-structure-ex2', 'Q13_fig1.png'):
        'PDF p.13 Q13 choice C: five orbital-box labels 1s², 2s², 2pₓ¹, 2pᵧ¹, 2p𝓏¹ and arrows are inherent to the complete diagram; no answer marker or adjacent question text.',
    ('chemistry-chemical-kinetics-ex3', 'Q6_fig1.png'):
        'Printed concentration labels (A) and (B) belong to the data table.',
    ('chemistry-haloalkanes-and-haloarenes-ex3', 'Q19_fig1.png'):
        'The printed (a) through (e) labels identify parts of the SN2 mechanism, not answer choices.',
    ('chemistry-periodic-table-ex1', 'Q71_fig1.png'):
        'The printed (I.P.) axis label is misread by OCR as a parenthesised answer marker.',
    ('chemistry-reaction-mechanism-ex2', 'Q22_fig1.png'):
        'The long OCR output is the legitimate P and Q molecular diagrams and their substituent labels.',
    ('chemistry-redox-reactions-ex1', 'Q22_fig1.png'):
        'PDF p.3: both complete aligned compound/oxidation-state lists, fifth state and A–D code heading are stem content; the four printed answer rows are separate text choices.',
    ('chemistry-solutions-ex3', 'Q54_fig1.png'):
        'PDF p.17: the 14 OCR words are solely the two graph-axis labels (partial pressure of HCl and mole fraction of HCl in cyclohexane); no question or answer text is cropped.',
    ('chemistry-alcohols-phenols-and-ethers-ex1', 'Q34_fig1.png'):
        'PDF p.5 Q34: both complete, labelled (I)/(II) ether-preparation reactions are a single checked stem panel, not answer prose.',
    # Earlier page-by-page reviews and crop-byte regressions confirm these
    # matching-list/numbered-atom stem panels. OCR's long-text/letter-label
    # heuristic flags their integral labels, not leaked answer cards.
    **{(stem, f'Q{number}_fig1.png'):
       'Previously PDF-checked stem diagram or matching columns: the OCR labels and codes are integral to the printed panel, not adjacent answer text.'
       for stem, number in [
           ('chemistry-chemical-bonding-ex1', 14),
           ('chemistry-chemical-bonding-ex2', 14),
           ('chemistry-chemical-bonding-ex2', 21),
           ('chemistry-chemical-bonding-ex2', 34),
           ('chemistry-chemical-bonding-ex2', 42),
           ('chemistry-chemical-bonding-ex2', 43),
           ('chemistry-chemical-bonding-ex2', 47),
           ('chemistry-chemical-bonding-ex2', 50),
           ('chemistry-chemical-bonding-ex2', 59),
           ('chemistry-chemical-bonding-ex3', 35),
           ('chemistry-chemical-kinetics-ex3', 31),
           ('chemistry-mole-concept-ex2', 22),
       ]},
}


def suspicious(text):
    return bool(re.search(r'(?<!\d)\([1-4A-D]\)(?!\d)|\b(?:Q\.?\s*\d+|question\s+\d+)\b', text, re.I)
                or (len(text.split()) >= 12 and not re.search(r'Exp|Rate|Reaction|Conc|formation', text, re.I)))


def main():
    ocr = RapidOCR()
    prior_path = DATA / 'pdf-figure-ocr-audit.json'
    prior = json.loads(prior_path.read_text()) if prior_path.exists() else {}
    cached = {(item['archive'], item['image'], item['sha256']): item['ocr_text']
              for item in prior.get('images', []) if item.get('sha256')}
    reused = 0
    entries, unresolved = [], []
    docs = sorted(DATA.glob('*.json'))
    for path in docs:
        doc = json.loads(path.read_text())
        if 'document_metadata' not in doc: continue
        meta = doc['document_metadata']
        questions = doc['questions']
        numbers = [q['question_number'] for q in questions]
        if numbers != list(range(1, len(questions)+1)):
            raise ValueError(f'Question sequence not consecutive: {path}')
        if any(set(q['options'] or {}) != set('ABCD') or not q['correct_answer'] for q in questions):
            raise ValueError(f'Incomplete options / answer key: {path}')
        for q in questions:
            if any(re.search(r'(?:^|\n)\s*(?:AIPMT/NEET|(?:Re[- ]?)?NEET\s*'
                             r'(?:\(\s*UG\s*\)|[- ](?:UG|I|II)\b)|EXERCISE[- ](?:I|II|III)\b)',
                             value, re.I) or re.search(r'\n\s*\(\s*[1-4]?\s*$', value)
                   for value in q['options'].values()):
                raise ValueError(f'Exam-page footer leaked into an option: {path} Q{q["question_number"]}')
        unmatched = sum(t.count('$') % 2 for q in questions
                        for t in [q['question_text']] + list(q['options'].values()))
        if unmatched: raise ValueError(f'Unclosed LaTeX delimiter: {path}')
        doc['qa_audit_report']['latex_delimiter_issues'] = 0
        refs = [n for q in questions for n in q['figures'] or []]
        for q in questions:
            mapped = q.get('option_figures') or {}
            if any(label not in 'ABCD' or any(name not in (q['figures'] or []) for name in names)
                   for label, names in mapped.items()):
                raise ValueError(f'Invalid choice/figure mapping: {path} Q{q["question_number"]}')
            if any(not value.strip() and not mapped.get(label)
                   for label, value in q['options'].items()):
                raise ValueError(f'Blank choice without a mapped figure: {path} Q{q["question_number"]}')
        if len(refs) != len(set(refs)):
            raise ValueError(f'Duplicate figure filenames: {path}')
        archive = meta['figure_archive']
        if not archive:
            if refs: raise ValueError(f'Missing ZIP for referenced figures: {path}')
            doc['qa_audit_report']['cropped_images_verified_text_free'] = True
            doc['qa_audit_report']['ocr_images_checked'] = 0
            doc['qa_audit_report']['ocr_images_requiring_review'] = 0
            path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + '\n')
            continue
        with zipfile.ZipFile(IMAGES / archive) as z:
            if set(z.namelist()) != set(refs) or z.testzip():
                raise ValueError(f'Broken image link / corrupt ZIP: {path}')
            this_doc = []
            for name in sorted(z.namelist()):
                raw = z.read(name)
                image = Image.open(io.BytesIO(raw)).convert('RGB')
                if image.width < 10 or image.height < 10:
                    raise ValueError(f'Empty / tiny figure: {archive}/{name}')
                digest = hashlib.sha256(raw).hexdigest()
                cache_key = (archive, name, digest)
                if cache_key in cached:
                    text = cached[cache_key]
                    reused += 1
                else:
                    output, _ = ocr(image)
                    text = ' '.join(item[1] for item in output) if output else ''
                reason = REVIEWED.get((path.stem, name))
                alert = suspicious(text) and not reason
                record = {'archive': archive, 'image': name, 'sha256': digest, 'ocr_text': text,
                          'automated_flag': suspicious(text),
                          'reviewed_exception': reason,
                          'requires_review': alert}
                this_doc.append(record)
                if alert: unresolved.append(record)
            entries.extend(this_doc)
            # OCR screening is not a human verification of image text purity.
            doc['qa_audit_report']['cropped_images_verified_text_free'] = False
            doc['qa_audit_report']['cropped_images_ocr_screened_without_unresolved_flags'] = not any(r['requires_review'] for r in this_doc)
            doc['qa_audit_report']['ocr_images_checked'] = len(this_doc)
            doc['qa_audit_report']['ocr_images_requiring_review'] = sum(r['requires_review'] for r in this_doc)
            doc['qa_audit_report']['notes'] = ('All cropped figures OCR-screened for question prose/answer markers; flagged chart labels reviewed. '
                'Sequence, answer-key and archive links checked. Manual visual comparison of every crop and complex LaTeX transcription remain outstanding.')
            path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + '\n')
        print(path.name, len(this_doc), 'figures OCR checked', flush=True)
    audit = {'figures_checked':len(entries),'ocr_results_reused_for_identical_sha256':reused,
             'unresolved_flags':len(unresolved),
             'flagged_images':unresolved,'images':entries,
             'method': 'RapidOCR + sentence/question-number/option-marker screening; structural ZIP/reference audit.',
             'limitations': 'OCR can miss text; all crops have not been manually compared against PDF pages. Complex mathematical notation remains unverified.'}
    (DATA / 'pdf-figure-ocr-audit.json').write_text(json.dumps(audit, indent=2, ensure_ascii=False) + '\n')
    qa_path = DATA / 'pdf-extraction-qa-report.json'
    qa = json.loads(qa_path.read_text())
    qa['_summary'] = {
        'source_pdfs':len([k for k in qa if k.endswith('.pdf')]),
        'exercise_json_files':len([p for p in DATA.glob('*.json') if 'document_metadata' in json.loads(p.read_text())]),
        'total_questions':sum(len(json.loads(p.read_text())['questions']) for p in DATA.glob('*.json')
                              if 'document_metadata' in json.loads(p.read_text())),
        'figures_ocr_checked':len(entries),
        'unresolved_image_purity_flags':len(unresolved),
        'latex_delimiter_issues':0,
        'complex_math_latex_proofread':False,
        'visual_comparison_of_every_crop_completed':False,
    }
    qa_path.write_text(json.dumps(qa, indent=2, ensure_ascii=False) + '\n')
    print('TOTAL',len(entries),'OCR-checked figures;',len(unresolved),'unresolved flags')
    if unresolved: raise SystemExit(1)

if __name__ == '__main__': main()
