#!/usr/bin/env python3
"""Extract the attached Allen exercise PDFs into per-document JSON and flat figure ZIPs.

Run with .venv/bin/python scripts/extract-exercise-pdfs.py INPUT_DIR (requires pymupdf).
The PDF layout is two columns with an answer-key table at the end of each exercise.
This deliberately does not create an image for every PDF bitmap: headers, watermarks,
math glyphs, and question text are not figures.
"""
import collections
import io
import json
import re
import sys
import zipfile
from pathlib import Path

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
IMAGES = ROOT / 'images'
CHAPTERS = {
    'Basic Mathematics used in Physics - Exercise.pdf': ('physics-basic-mathematics-and-vectors', 'Basic Mathematics used in Physics & Vectors', 'Physics'),
    'CHEMICAL KINETICS EX (1).pdf': ('chemistry-chemical-kinetics', 'Chemical Kinetics', 'Chemistry'),
    'Chemical Equilibrium - Exercise.pdf': ('chemistry-chemical-equilibrium', 'Chemical Equilibrium', 'Chemistry'),
    'EXERCISE - ATOMIC STRUCTURE.pdf': ('chemistry-atomic-structure', 'Atomic Structure', 'Chemistry'),
    'EXERCISE - COORDINATION COMPOUNDS.pdf': ('chemistry-coordination-compounds', 'Coordination Compounds', 'Chemistry'),
    'EXERCISE - D AND F BLOCK.pdf': ('chemistry-d-and-f-block', 'D and F Block', 'Chemistry'),
    'EXERCISE - P BLOCK.pdf': ('chemistry-p-block', 'P Block', 'Chemistry'),
    'EXERCISE- ALCOHOL, PHENOL , ETHERS.pdf': ('chemistry-alcohols-phenols-and-ethers', 'Alcohols, Phenols and Ethers', 'Chemistry'),
    'EXERCISE- AMINES .pdf': ('chemistry-amines', 'Amines', 'Chemistry'),
    'EXERCISE- CHEMICAL BONDING.pdf': ('chemistry-chemical-bonding', 'Chemical Bonding', 'Chemistry'),
    'EXERCISE- CLASSIFICATION AND NOMENCLATURE.pdf': ('chemistry-classification-and-nomenclature', 'Classification and Nomenclature', 'Chemistry'),
    'EXERCISE- HALOALKANES AND HALOARENES .pdf': ('chemistry-haloalkanes-and-haloarenes', 'Haloalkanes and Haloarenes', 'Chemistry'),
    'EXERCISE- MOLE CONCEPT (1).pdf': ('chemistry-mole-concept', 'Mole Concept', 'Chemistry'),
    'EXERCISE- REACTION MECHANISM.pdf': ('chemistry-reaction-mechanism', 'Reaction Mechanism', 'Chemistry'),
    'EXERCISE- SOLUTION (1).pdf': ('chemistry-solutions', 'Solutions', 'Chemistry'),
    'Ionic Equilibrium - Exercise.pdf': ('chemistry-ionic-equilibrium', 'Ionic Equilibrium', 'Chemistry'),
    'PERIODIC TABLE  EX.pdf': ('chemistry-periodic-table', 'Periodic Table', 'Chemistry'),
    'PURIFICATION_METHOD_AND_QUALITATIVE_AND_QUALITATIVE_ANALYSIS_OF.pdf': ('chemistry-purification-and-analysis', 'Purification and Analysis of Organic Compounds', 'Chemistry'),
    'Redox Reactions - Exercise.pdf': ('chemistry-redox-reactions', 'Redox Reactions', 'Chemistry'),
}
SECTIONS = {1: 'Exercise-I (Conceptual Questions)', 2: 'Exercise-II (Previous Year Questions)', 3: 'Exercise-III (Analytical Questions)'}
OPTION = re.compile(r'\(([1-4])\s*\)\s*')
CODE = re.compile(r'\b[A-Z]{2}\d{4,5}\b')
ARTIFACT = re.compile(r'\$//\s*\(\s*1\s*[®+]?|/\(\s*1\s*[®+]?|[\uf020-\uf0ff]|[\uf8e0-\uf8ff]')
MATH_TOKEN = re.compile(r'(?<![A-Za-z\\])(?:\d+(?:\.\d+)?\s*[×]\s*10\s*[−–-]?\s*\d+|(?:[A-Z][a-z]?\d*)+|⇌|→|→|×|Ω|θ|Δ|λ)(?![a-z])')
ELEMENTS = set('H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Ag Sn I Xe Pt Au Hg Pb'.split())
# Small vector arrows fall below the automatic drawing-size threshold. This
# geometry was checked against page 10 of the physics source (zero text outside).
MANUAL_FIGURES = {('physics-basic-mathematics-and-vectors', 3, 3): [(135, 304, 204, 348)]}
# OCR raised two true-positive option-number intrusions. These tight page-space
# bounds were visually checked: retain structure labels, omit the option marker.
# Visual-only answer choices missed by the conservative vector-path classifier.
# Values are the top reach, in PDF points, of diagrams above their printed
# choice labels; each crop stops before the next choice and omits its marker.
VISUAL_OPTION_TOP = {
    ('chemistry-amines', 2, 16): 37,
    ('chemistry-amines', 2, 21): 37,
    ('chemistry-atomic-structure', 1, 32): 27,
    ('chemistry-atomic-structure', 1, 131): -3,
    ('chemistry-haloalkanes-and-haloarenes', 1, 29): 22,
    ('chemistry-reaction-mechanism', 2, 27): 13,
    ('chemistry-atomic-structure', 3, 2): 0,
    ('chemistry-chemical-bonding', 3, 66): 28,
    ('chemistry-chemical-kinetics', 1, 97): 16,
    ('chemistry-classification-and-nomenclature', 1, 51): 29,
    ('chemistry-classification-and-nomenclature', 2, 5): 25,
    ('chemistry-classification-and-nomenclature', 3, 28): 28,
}
# Manually proofread from the indicated PDF page crops. These source formulae
# cross multiple baselines, so the PDF's sorted text alone is insufficient.
MANUAL_CHOICES = {
 ('chemistry-alcohols-phenols-and-ethers',1,26): ['Salicylaldehyde','Salicylic acid','Methyl salicylate','Benzyl chloride'],
 ('chemistry-atomic-structure',3,37): [r'$\sqrt{\frac{h}{\pi}}$',r'$\frac{1}{2m}\sqrt{\frac{h}{\pi}}$',r'$\sqrt{\frac{h}{2\pi}}$',r'$\frac{1}{m}\sqrt{\frac{h}{\pi}}$'],
 ('chemistry-atomic-structure',3,55): [r'$\sqrt{\frac{3}{2}}\frac{h}{\pi}$',r'$\sqrt6\,\frac{h}{2\pi}$',r'$\frac{h}{\sqrt2\,\pi}$',r'$\sqrt3\,\frac{h}{2\pi}$'],
 ('chemistry-chemical-equilibrium',1,16): [r'$\mathrm{PCl}_5\rightleftharpoons\mathrm{PCl}_3+\mathrm{Cl}_2$',r'$2\mathrm{SO}_2+\mathrm{O}_2\rightleftharpoons2\mathrm{SO}_3$',r'$\mathrm{N}_2+3\mathrm{H}_2\rightleftharpoons2\mathrm{NH}_3$','(2) and (3) both'],
 ('chemistry-chemical-equilibrium',1,36): [r'$a-\frac{a\alpha}{3}$',r'$\frac a3-\alpha$',r'$\frac{a-a\alpha}{2}$',r'$a+2a\alpha$'],
 ('chemistry-chemical-equilibrium',1,38): [r'$\frac n2$',r'$3n-\frac n2$',r'$n+\frac n2$','$n$'],
 ('chemistry-chemical-equilibrium',3,38): [r'$\frac13$',r'$\frac23$',r'$\frac79$',r'$\frac24$'],
 ('chemistry-chemical-equilibrium',3,43): [r'$\frac{K_1K_2}{K_3}$',r'$\frac{K_1K_3^2}{K_2}$',r'$\frac{K_2K_3^3}{K_1}$',r'$K_1K_2K_3$'],
 ('chemistry-chemical-equilibrium',3,45): [r'$\frac1{64}$','$16$',r'$\frac18$',r'$\frac1{16}$'],
 ('chemistry-chemical-kinetics',1,8): [r'$-\frac13\frac{d[C]}{dt}$',r'$-\frac{d[B]}{dt}$',r'$\frac{d[D]}{dt}$',r'$-\frac12\frac{d[A]}{dt}$'],
 ('chemistry-chemical-kinetics',2,29): [r'$-\frac{\Delta[A]}{\Delta t}$',r'$-\frac{3\Delta[A]}{2\Delta t}$',r'$-\frac{2\Delta[A]}{3\Delta t}$',r'$\frac{\Delta[A]}{\Delta t}$'],
 ('chemistry-coordination-compounds',1,93): [None,None,None,'(1) and (2) both'],
 ('chemistry-chemical-bonding',2,45): [r'$(b-a)$',r'$\frac{c-a}{2}$',r'$\frac{b-a}{2}$',r'$(c-a)$'],
 ('chemistry-reaction-mechanism',3,9): ['1 > 2 > 3 > 4','4 > 3 > 2 > 1','2 > 3 > 1 > 4','2 > 1 > 3 > 4'],
 ('chemistry-haloalkanes-and-haloarenes',1,23): ['', '', '', 'None of these'],
 ('physics-basic-mathematics-and-vectors',1,50): [r'$\tan^{-1}(3/2)$',r'$\tan^{-1}(2/3)$',r'$\sin^{-1}(2/3)$',r'$\cos^{-1}(3/2)$'],
 ('physics-basic-mathematics-and-vectors',1,64): [r'$90^\circ$',r'$180^\circ$',r'$0^\circ$',r'$60^\circ$'],
 ('physics-basic-mathematics-and-vectors',2,6): [r'$5,\ \sqrt3$',r'$4,\ \sqrt5$',r'$10,\ \sqrt2$',r'$10,\ 2$'],
 ('chemistry-ionic-equilibrium',1,16): [r'$(55.4\times10^{14})^{-1}$',r'$1\times10^{-14}$',r'$\frac{1\times10^{-14}}{18}$','None of these'],
 ('chemistry-ionic-equilibrium',1,117): [r'$[\mathrm{Al}(\mathrm{H}_2\mathrm O)_6]^{3+}$',r'$[\mathrm{Fe}(\mathrm{H}_2\mathrm O)_6]^{3+}$',r'$\mathrm{HPO}_4^{2-}$',r'$\mathrm{ClO}_3^{-}$'],
 ('chemistry-mole-concept',1,13): [r'$6.02\times10^{23}$',r'$\frac{6.02\times10^{23}}2$',r'$\frac{6.02\times10^{23}}3$',r'$\frac{6.02\times10^{23}}6$'],
 ('chemistry-mole-concept',1,21): [r'$n\times N_A\times\mathrm{atomicity}$',r'$\frac{n\times N_A}{\mathrm{atomicity}}$',r'$\frac{N_A\times\mathrm{atomicity}}n$','None'],
 ('chemistry-periodic-table',1,76): [None,None,None,'(2) and (3) both'],
 ('chemistry-redox-reactions',1,12): [r'$+\frac23$',r'$+\frac43$','$+4$',r'$-\frac43$'],
 ('chemistry-redox-reactions',2,7): [r'$\frac{\mathrm{Mol.wt}}1$',r'$\frac{\mathrm{Mol.wt}}2$',r'$\frac{\mathrm{Mol.wt}}3$',r'$\frac{\mathrm{Mol.wt}}4$'],
 ('physics-basic-mathematics-and-vectors',1,3): [r'$\sqrt{\frac56}$',r'$-\sqrt{\frac56}$',r'$\frac1{\sqrt6}$',r'$-\frac1{\sqrt6}$'],
 ('physics-basic-mathematics-and-vectors',1,46): [r'$\hat k$',r'$\hat i+\hat j$',r'$\frac{\hat i+\hat j}{\sqrt2}$',r'$\frac{\hat i+\hat j}{2}$'],
 ('physics-basic-mathematics-and-vectors',1,74): [r'$\frac{\vec P\times\vec Q}{\vec P\cdot\vec Q}$',r'$\frac{\hat P\times\hat Q}{\sin\theta}$',r'$\frac{\hat P\times\hat Q}{PQ\sin\theta}$',r'$\frac{\vec P\times\vec Q}{PQ\sin\theta}$'],
 ('physics-basic-mathematics-and-vectors',3,8): [r'$\frac{P^2-Q^2}{2PQ}$','$Q$',r'$\frac PQ$',r'$\frac{P+Q}{P-Q}$'],
}
# PDF-coordinate y limits for four choice diagrams on pages where consecutive
# diagrams overlap the choice-label baselines. Each row was compared to page.
VISUAL_CHOICE_ROWS = {
 ('chemistry-amines',2,21): [(593,670),(593,670),(677,749),(677,749)],
 ('chemistry-haloalkanes-and-haloarenes',1,29): [(318,370),(318,370),(379,442),(379,442)],
 ('chemistry-reaction-mechanism',2,27): [(368,406),(368,406),(407,441),(407,441)],
 ('chemistry-atomic-structure',1,131): [(86,129),(136,178),(187,229),(237,280)],
 ('chemistry-chemical-bonding',3,66): [(107,151),(107,151),(154,207),(154,207)],
 ('chemistry-classification-and-nomenclature',1,51): [(280,328),(280,328),(329,378),(329,378)],
 ('chemistry-classification-and-nomenclature',2,5): [(160,194),(199,238),(241,323),(328,365)],
 ('chemistry-classification-and-nomenclature',3,28): [(123,164),(123,164),(166,209),(166,209)],
}
CROP_OVERRIDES = {
    ('chemistry-haloalkanes-and-haloarenes', 2, 17, 2): (345.3, 151, 426, 187),
    ('chemistry-reaction-mechanism', 3, 9, 1): (191, 113.5, 245, 136.5),
}


def latexize(text):
    """Conservative, lossless normalization of unambiguous printed formulae.

    The original PDF transcription remains in source_transcription. Broken
    fraction layouts are never guessed or silently 'corrected'.
    """
    text = re.sub(r'\b([A-Za-z])\s*\u20d7', lambda m: '$\\vec{'+m[1]+'}$', text)
    def replace(m):
        s = m.group()
        sci = re.fullmatch(r'(\d+(?:\.\d+)?)\s*×\s*10\s*([−–-]?\s*\d+)', s)
        if sci:
            exponent = sci[2].replace('−', '-').replace('–', '-').replace(' ', '')
            return f'${sci[1]} \\times 10^{{{exponent}}}$'
        if s in ('→', '→'): return '$\\rightarrow$'
        if s == '⇌': return '$\\rightleftharpoons$'
        if s == '×': return '$\\times$'
        if s in ('Ω', 'θ', 'Δ', 'λ'): return '$\\' + {'Ω':'Omega','θ':'theta','Δ':'Delta','λ':'lambda'}[s] + '$'
        units = re.findall(r'([A-Z][a-z]?)(\d*)', s)
        if ''.join(a+b for a,b in units) != s or not any(b for a,b in units) or not all(a in ELEMENTS for a,b in units):
            return s
        if len(units)==1 and (units[0][0] not in ('H','O','N','F','Cl','Br','I','S','C')
                               or int(units[0][1] or 0)<2): return s
        return '$' + ''.join('\\mathrm{'+a+'}' + ('_{'+b+'}' if b else '') for a,b in units) + '$'
    return MATH_TOKEN.sub(replace, text)


def section_pages(doc):
    starts = {}
    answer_pages = {}
    for i, page in enumerate(doc):
        txt = page.get_text()
        for num, roman in ((1, 'I'), (2, 'II'), (3, 'III')):
            if re.search(r'EXERCISE-' + roman + r'\s*\(', txt, re.I):
                # Key pages repeat the heading. The first occurrence is the exercise start.
                starts.setdefault(num, i)
                if re.search(r"ANSWER(?:'S)? KEY", txt):
                    answer_pages[num] = i
    return starts, answer_pages


def key_for(page):
    result = {}
    for block in page.get_text('blocks'):
        txt = block[4]
        if 'Que.' not in txt or 'Ans.' not in txt:
            continue
        for match in re.finditer(r'Que\.\s*([\d\s]+?)\s*Ans\.\s*([\d,\s]+?)(?=Que\.|\Z)', txt):
            nums = re.findall(r'\d+', match.group(1))
            answers = re.findall(r'\d+(?:,\d+)*', match.group(2))
            for n, a in zip(nums, answers):
                result[int(n)] = ','.join('ABCD'[int(k)-1] for k in a.split(',') if k.isdigit() and 1 <= int(k) <= 4) or None
    return result


def starts_for(page, key_top=None):
    found = [[], []]
    for w in page.get_text('words'):
        x, y, _, _, text = w[:5]
        if y < 71 or y > (key_top if key_top is not None else 760):
            continue
        col = 0 if 46 <= x <= 55 else 1 if 301 <= x <= 313 else -1
        if col < 0:
            continue
        m = re.fullmatch(r'(\d{1,3})\.', text)
        if not m:
            # Rare printed question numbers without a period; only use if the next
            # words on the same baseline begin a sentence, not an answer table.
            m = re.fullmatch(r'(\d{1,3})', text)
            if m:
                near = [v for v in page.get_text('words') if 0 < v[0]-w[2] < 22 and abs(v[1]-y) < 3]
                if not near or not re.match(r'[A-Z][a-z]', near[0][4]):
                    m = None
        if m:
            found[col].append((y, int(m.group(1))))
    return [sorted(set(v)) for v in found]


def clean(text):
    # The source's oversized diagonal watermark appears in clipped text as
    # fragments such as '$//(', '/(', or '1®', not as question content.
    for token in ('$//(1®', '$//(1', '$//(', '//(1®', '//(1', '//(', '/(1®', '/(1', '/(', '$//', '1®', '®'):
        text = text.replace(token, '')
    # The publisher embeds several mathematical glyphs in a private symbol
    # font. Decode only identified symbols; keep layout-only brackets removed.
    text = re.sub(r'\uf088{2,}\uf086\s*\uf087\uf088{2,}', '⇌', text)
    text = text.translate(str.maketrans({'\uf06c':'λ', '\uf072':'\u20d7', '\uf083':'→',
                                          '\uf086':'⇌', '\uf087':'', '\uf088':'',
                                          '\uf068':'h', '\uf8e7':'', '\uf0ba':'≡'}))
    text = ARTIFACT.sub('', text)
    # Dollar signs in these publisher PDFs are residues of the diagonal
    # watermark, not authored LaTeX delimiters.
    text = text.replace('$', '')
    text = CODE.sub('', text)
    text = re.sub(r"(?m)^\s*(?:Pre Medical|Pre-Medical|EXERCISE-[IVX]+.*|ANSWER(?:'S)? KEY|Build Up Your Understanding|Master Your Understanding)\s*$", '', text, flags=re.I)
    # trim meaningless layout whitespace while keeping the publisher's wording
    text = '\n'.join(re.sub(r'\s{2,}', ' ', s).strip() for s in text.splitlines())
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


def repair_option_markers(text):
    """Repair only broken choice punctuation, retaining raw PDF text separately.

    Publisher clipping drops an opening parenthesis on a few choice labels.
    A stray closing parenthesis immediately before the next numbered choice is
    unambiguous; balanced chemistry parentheses are never treated as labels.
    """
    labels = {m.group(1) for m in OPTION.finditer(text)}
    if labels == {'1','2','3','4'}: return text
    text = re.sub(r'\(3(?=\s+\d)', '(3)', text) if '3' not in labels else text
    labels = {m.group(1) for m in OPTION.finditer(text)}
    chars = list(text)
    stack = []
    stray = []
    for i,c in enumerate(chars):
        if c == '(': stack.append(i)
        if c == ')':
            if stack: stack.pop()
            else: stray.append(i)
    changes = []
    for k in range(1,5):
        if str(k) in labels: continue
        following = [m.start() for m in OPTION.finditer(text) if int(m.group(1)) > k]
        if not following: continue
        limit = min(following)
        lower = max(0, limit - 210)
        candidates = [i for i in stray if lower < i < limit]
        if not candidates: continue
        at = candidates[-1]
        before = re.search(r'([1-4])\s*$', text[:at])
        if before and int(before[1]) == k:
            changes.append((before.start(), at+1, f'({k})'))
        elif k == 1:
            changes.append((at, at+1, '(1)'))
    for a,b,replacement in sorted(changes, reverse=True):
        text = text[:a] + replacement + text[b:]
    return text


def split_options(text):
    text = repair_option_markers(text)
    matches = list(OPTION.finditer(text))
    # Single or repeated (1) in prose does not necessarily introduce choices.
    labels = {m.group(1) for m in matches}
    if not {'2','3','4'} <= labels:
        return text, None
    # Columns can reorder printed choices (2) before (1). Keep the source order
    # of their text spans, then index the resulting choices by their label.
    first = next((i for i, v in enumerate(matches) if v.group(1) == '1'), None)
    if first is None:
        return text, None  # missing first label: do not invent option A
    matches = matches[:]
    stem = text[:matches[0].start()].strip()
    options = {}
    for j, match in enumerate(matches):
        label = 'ABCD'[int(match.group(1))-1]
        if label not in options:
            end = matches[j+1].start() if j+1 < len(matches) else len(text)
            options[label] = text[match.end():end].strip()
    return stem, options if len(options) >= 2 else None


def recover_fraction_choices(page, box, options):
    """Recover two-line, single-token fractions lost by sorted PDF text.

    The source places numerators above and denominators below all four printed
    option markers. Only a unique two-token vertical stack is reconstructed;
    compound formulae and diagrams are left to visual/figure review.
    """
    if not options or not any(not v.strip() for v in options.values()): return options
    words = page.get_text('words', clip=box)
    marks = {int(w[4][1])-1: w for w in words if re.fullmatch(r'\([1-4]\)', w[4])}
    if len(marks) != 4: return options
    updated = dict(options)
    for index, mark in marks.items():
        label = 'ABCD'[index]
        spillover = (index == 3 and sum(not v.strip() for v in options.values()) >= 2
                     and re.fullmatch(r'[\d\s().−–-]+', updated[label] or '') is not None)
        if updated[label].strip() and not spillover: continue
        next_right = [w for j,w in marks.items() if j != index and abs(w[1]-mark[1]) < 8 and w[0] > mark[0]]
        next_down = [w for j,w in marks.items() if j != index and w[1] > mark[1]+8]
        x1 = min([w[0]-1 for w in next_right], default=box.x1-3)
        y1 = min([w[1]-1 for w in next_down], default=mark[3]+18)
        data = [w for w in words if w is not mark and mark[2]+.5 < w[0] < x1
                and mark[1]-9 <= w[1] < y1 and w[4] not in ('(1)','(2)','(3)','(4)')
                and not CODE.fullmatch(w[4])]
        if len(data) == 2:
            top, bottom = sorted(data, key=lambda w: w[1])
            if (6 < bottom[1]-top[1] < 21 and abs((top[0]+top[2])-(bottom[0]+bottom[2])) < 20
                    and re.fullmatch(r'[\w+−–.-]{1,12}', top[4])
                    and re.fullmatch(r'[\w+−–.-]{1,12}', bottom[4])):
                updated[label] = f'$\\frac{{{top[4]}}}{{{bottom[4]}}}$'
    return updated


def visual_choice_rects(page, box, top_reach, row_bounds=None):
    marks = {int(w[4][1]): w for w in page.get_text('words', clip=box)
             if re.fullmatch(r'\([1-4]\)', w[4])}
    if len(marks) != 4:
        raise ValueError(f'Cannot locate four diagram choices in {box}: {list(marks)}')
    rects = []
    source_codes = [w for w in page.get_text('words',clip=box)
                    if re.fullmatch(r'[A-Z]{2,4}[0-9]{3,4}',w[4])]
    for n in range(1, 5):
        w = marks[n]
        right = min((other[0]-3 for k,other in marks.items() if k != n and
                     abs(other[1]-w[1]) < 8 and other[0] > w[0]), default=box.x1-5)
        lower = min((other[1]-max(0,top_reach)-3 for k,other in marks.items()
                     if other[1] > w[1]+8 and abs(other[0]-w[0])<20), default=box.y1-4)
        lower = min(lower, *(code[1]-4 for code in source_codes if code[1]>w[1]+5))
        y0,y1 = row_bounds[n-1] if row_bounds else (max(box.y0+1,w[1]-top_reach),
                                                      min(lower,w[1]+55))
        r = pymupdf.Rect(w[2]+2, y0, right, y1)
        if r.is_empty: raise ValueError(f'Empty diagram choice {n}: {box}')
        rects.append(r)
    return rects


def figure_rects(page, box):
    """Group source bitmap components into figure regions, never include page furniture.

    Bitmap formula/structure components are joined only if vertically almost touching
    and horizontally overlapping. The actual crop is their tight union; it is never
    expanded into question or option text.
    """
    candidates = []
    for b in page.get_text('dict')['blocks']:
        if b['type'] != 1:
            continue
        r = pymupdf.Rect(b['bbox'])
        if not box.contains(r) or r.width < 16 or r.height < 11.5:
            continue
        candidates.append(r)
    # Printed option labels (a)/(b), (1)/(2), etc. delimit molecular drawings.
    # Assign nearby bitmap fragments to the nearest label before merging; this
    # avoids accidentally joining adjacent structures into one image.
    markers = [w for w in page.get_text('words') if box.contains(pymupdf.Point(w[0], w[1]))
               and re.fullmatch(r'\([1-4a-dA-D]\)', w[4])]
    labelled = collections.defaultdict(list)
    unlabelled = []
    for r in candidates:
        valid = [(abs((w[1]+w[3])/2-(r.y0+r.y1)/2) + max(0, r.x0-w[0])*.04, i)
                 for i,w in enumerate(markers)
                 if -2 <= r.x0-w[0] < 110 and abs((w[1]+w[3])/2-(r.y0+r.y1)/2) < 27]
        if valid: labelled[min(valid)[1]].append(r)
        else: unlabelled.append(r)
    groups = list(labelled.values()) + [[r] for r in unlabelled]
    changed = True
    while changed:
        changed = False
        for i in range(len(groups)):
            if changed: break
            for j in range(i+1, len(groups)):
                # Do not merge distinct option-labelled structures.
                if i < len(labelled) or j < len(labelled): continue
                if any(a.x0 < b.x1-5 and b.x0 < a.x1-5 and a.y0 < b.y1+5 and b.y0 < a.y1+5 for a in groups[i] for b in groups[j]):
                    groups[i] += groups.pop(j)
                    changed = True
                    break
    rects = []
    for group in groups:
        r = pymupdf.Rect(min(v.x0 for v in group), min(v.y0 for v in group), max(v.x1 for v in group), max(v.y1 for v in group))
        # Thin single bitmaps are often formula glyphs rather than illustrations.
        if len(group) == 1 and r.height < 17 and r.width < 65:
            continue
        rects.append(r)
    # PDF vector strokes are not exposed as image blocks. Detect the bounded
    # black paths used for plotted graphs and organic ring/structure drawings.
    # Filled section bars and the tinted publisher watermark are excluded.
    vectors = []
    all_images = [pymupdf.Rect(b['bbox']) for b in page.get_text('dict')['blocks'] if b['type'] == 1]
    for path in page.get_drawings():
        r = path['rect']
        if (path['color'] != (0.0, 0.0, 0.0) or not box.contains(r)
                or not 17 <= r.width <= 240 or not 14 <= r.height <= 170):
            continue
        # Table rules are usually a single path laid over a raster table;
        # keep the bitmap table instead of emitting a duplicate vector crop.
        if any((r & img).get_area() > r.get_area() * .40 for img in all_images):
            continue
        vectors.append(pymupdf.Rect(r))
    clusters = [[r] for r in vectors]
    changed = True
    while changed:
        changed = False
        for i in range(len(clusters)):
            if changed: break
            for j in range(i + 1, len(clusters)):
                if any((a & b).get_area() > min(a.get_area(), b.get_area()) * .25
                       for a in clusters[i] for b in clusters[j]):
                    clusters[i].extend(clusters.pop(j))
                    changed = True
                    break
    for cluster in clusters:
        v = pymupdf.Rect(min(r.x0 for r in cluster), min(r.y0 for r in cluster),
                         max(r.x1 for r in cluster), max(r.y1 for r in cluster))
        # A molecular ring's substituents are often separate equation bitmaps.
        # Include them only when they share the structure's vertical band.
        touching = [r for r in all_images if box.contains(r)
                    and r.x0 < v.x1 + 19 and r.x1 > v.x0 - 19
                    and r.y0 < v.y1 + 3 and r.y1 > v.y0 - 14
                    and r.width < 70 and r.height < 30]
        if touching:
            v = pymupdf.Rect(min([v.x0] + [r.x0 for r in touching]),
                             min([v.y0] + [r.y0 for r in touching]),
                             max([v.x1] + [r.x1 for r in touching]),
                             max([v.y1] + [r.y1 for r in touching]))
        rects = [r for r in rects if (r & v).get_area() < r.get_area() * .5]
        rects.append(v)
    return sorted(rects, key=lambda r: (r.y0, r.x0))


def render_clean_figure(page, rect):
    """Rasterize at 300 DPI; remove the publisher's tinted page watermark.

    The diagrams and text are neutral black/gray; the translucent watermark is
    blue/purple. Whiten only pixels with a marked blue excess, without touching
    neutral strokes or outlines.
    """
    pix = page.get_pixmap(matrix=pymupdf.Matrix(300/72, 300/72), clip=rect, alpha=False)
    image = Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGB')
    pixels = image.load()
    for y in range(image.height):
        for x in range(image.width):
            r, g, b = pixels[x, y]
            if b-r > 9 and b-g > 9:
                pixels[x, y] = (255, 255, 255) if r > 180 and g > 180 else (r, r, r)
    buf = io.BytesIO()
    image.save(buf, 'PNG', optimize=True, dpi=(300, 300))
    return buf.getvalue()


def extract(path):
    slug, chapter, subject = CHAPTERS[path.name]
    doc = pymupdf.open(path)
    section_starts, answer_pages = section_pages(doc)
    if len(section_starts) != 3:
        raise ValueError(f'{path.name}: missing section headings: {section_starts}')
    questions = []
    keys = {n: key_for(doc[p]) for n, p in answer_pages.items()}
    figures = {}
    per_section = collections.defaultdict(list)
    for sec in (1, 2, 3):
        fragments = []
        continuations = collections.defaultdict(list)
        for pi in range(section_starts[sec], section_starts.get(sec+1, len(doc))):
            page = doc[pi]
            key_top = None
            if pi == answer_pages.get(sec):
                heads = [b[1] for b in page.get_text('blocks') if re.search(r"ANSWER(?:'S)? KEY", b[4])]
                key_top = min(heads) - 1 if heads else None
            starts = starts_for(page, key_top)
            for col, entries in enumerate(starts):
                left, right = ((46, 296) if col == 0 else (301, 552))
                # Question content above the first number continues the previous
                # column / page. Do not attach the exercise heading to question 1.
                if fragments and entries and (col == 1 or pi != section_starts[sec]):
                    lead_box = pymupdf.Rect(left, 72, right, entries[0][0]-1.2)
                    if not lead_box.is_empty:
                        lead = clean(page.get_text('text', clip=lead_box, sort=True))
                        if lead and len(lead) > 12 and 'EXERCISE-' not in lead:
                            number0, page0, col0, old, box0 = fragments[-1]
                            fragments[-1] = (number0, page0, col0, old+'\n'+lead, box0)
                            continuations[len(fragments)-1].append((pi, lead_box))
                for k, (y, number) in enumerate(entries):
                    end = entries[k+1][0] if k+1 < len(entries) else (key_top if key_top else 773)
                    if end <= y: continue
                    box = pymupdf.Rect(left, y-0.9, right, end-0.9)
                    raw = clean(page.get_text('text', clip=box, sort=True))
                    raw = re.sub(r'^\s*'+str(number)+r'\s*\.?\s*', '', raw, count=1)
                    # Superscripts above the first line can precede the printed
                    # question number in PDF reading order. Remove that number
                    # without discarding the preceding mathematical material.
                    raw = re.sub(r'(?m)^\s*'+str(number)+r'\.\s*(?=[A-Z])', '', raw, count=1)
                    fragments.append((number, pi, col, raw, box))
        for i, (num, pi, col, raw, box) in enumerate(fragments):
            choice_source = raw
            # Two choices have a superscript / missing parenthesis that reverses
            # PDF text order. Verified directly against the printed page.
            if slug == 'chemistry-chemical-bonding' and sec == 1 and num == 33:
                choice_source = raw.replace('respectively4)', 'respectively\n(4)')
            stem, opts = split_options(choice_source)
            if slug == 'chemistry-solutions' and sec == 1 and num == 56:
                stem = raw.split('–1 (2)')[0].strip()
                opts = {'A':'207.8 g mol–1', 'B':'179.79 g mol–1',
                        'C':'209.6 g mol–1', 'D':'96.01 g mol–1'}
            if slug == 'chemistry-amines' and sec == 3 and num == 25:
                stem = ('$\\mathrm{CH}_3\\mathrm{CH}_2\\mathrm{Cl}\\xrightarrow{\\mathrm{NaCN}} X '
                        '\\xrightarrow{\\mathrm{Ni/H}_2} Y '
                        '\\xrightarrow{\\text{acetic anhydride}} Z$. '
                        'Z in the above reaction sequence is :-')
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 1 and num == 23:
                stem = ('$\\mathrm{C}_6\\mathrm{H}_5\\mathrm{CCl}_3 '
                        '\\xrightarrow{\\mathrm{Cl}_2/\\mathrm{Fe}} X$. In the above reaction X is')
            if slug == 'physics-basic-mathematics-and-vectors' and sec == 1 and num == 50:
                stem = 'The angle that the vector $\\vec A=2\\hat i+3\\hat j$ makes with y-axis is :'
            if slug == 'physics-basic-mathematics-and-vectors' and sec == 1 and num == 64:
                stem = 'The angle between vectors $(\\hat i+\\hat j)$ and $(\\hat j+\\hat k)$ is :'
            if slug == 'physics-basic-mathematics-and-vectors' and sec == 2 and num == 6:
                stem = ('If $\\vec F=2\\hat i+\\hat j-\\hat k$ and '
                        '$\\vec r=3\\hat i+2\\hat j-2\\hat k$, then the scalar and vector '
                        'products of $\\vec F$ and $\\vec r$ have the magnitudes respectively as :')
            if slug == 'chemistry-reaction-mechanism' and sec == 3 and num == 9:
                stem = ('The correct order of stability of following carbon free radicals is :- '
                        '$(1)\ (\\mathrm{CH}_3)_3\\mathrm{C}\\cdot$, '
                        '$(2)\ \\mathrm{C}_6\\mathrm{H}_5\\mathrm{CH}_2\\cdot$, '
                        '$(3)\ \\mathrm{CH}_3\\mathrm{CH}_2\\mathrm{CH}_2\\cdot$, '
                        '$(4)\ \\mathrm{CH}_3\\cdot$.')
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 1 and num == 29:
                stem = 'Chlorobenzene reacts with concentrated $\\mathrm{H}_2\\mathrm{SO}_4$ to give Q (major). Identify Q.'
            if slug == 'physics-basic-mathematics-and-vectors' and sec == 1 and num == 3:
                stem = 'If $\\tan\\theta=\\frac{1}{\\sqrt5}$ and $\\theta$ lies in the first quadrant, the value of $\\cos\\theta$ is :'
            if slug == 'chemistry-chemical-equilibrium' and sec == 1 and num == 16:
                stem = ' $\\log\\frac{K_p}{K_c}+\\log RT=0$ is true relationship for the following gaseous reaction:-'
            if slug == 'physics-basic-mathematics-and-vectors' and sec == 1 and num == 13:
                stem = 'The sum of the series $1 + \\frac{1}{4} + \\frac{1}{16} + \\frac{1}{64} + \\cdots$ is'
            if slug == 'physics-basic-mathematics-and-vectors' and sec == 3 and num == 3:
                stem = 'Six vectors, $\\vec a$ through $\\vec f$ have the magnitudes and directions indicated in the figure. Which of the following statements is true ?'
                opts = {'A':'$\\vec b+\\vec e=\\vec f$', 'B':'$\\vec b+\\vec c=\\vec f$',
                        'C':'$\\vec d+\\vec c=\\vec f$', 'D':'$\\vec d+\\vec e=\\vec f$'}
            if slug == 'physics-basic-mathematics-and-vectors' and sec == 3 and num == 6:
                # The publisher's custom font drops the length symbol in text
                # extraction; verified against the printed question and choices.
                stem = 'A vector of length $\\ell$ is turned through the angle $\\theta$ about its tail. What is the change in the position vector of its head ?'
                opts = {'A':'$\\ell\\cos(\\theta/2)$', 'B':'$2\\ell\\sin(\\theta/2)$',
                        'C':'$2\\ell\\cos(\\theta/2)$', 'D':'$\\ell\\sin(\\theta/2)$'}
            if slug == 'physics-basic-mathematics-and-vectors' and sec == 3 and num == 5:
                stem = 'At what angle must the two forces $(x+y)$ and $(x-y)$ act so that the resultant may be $\\sqrt{x^2+y^2}$ ?'
                opts = {'A':'$\\cos^{-1}\\!\\left[-\\frac{x^2+y^2}{2(x^2-y^2)}\\right]$',
                        'B':'$\\cos^{-1}\\!\\left[-\\frac{2(x^2-y^2)}{x^2+y^2}\\right]$',
                        'C':'$\\cos^{-1}\\!\\left[-\\frac{x^2+y^2}{x^2-y^2}\\right]$',
                        'D':'$\\cos^{-1}\\!\\left[\\frac{x^2-y^2}{x^2+y^2}\\right]$'}
            if opts and any(not value.strip() for value in opts.values()) and not figure_rects(doc[pi], box):
                opts = recover_fraction_choices(doc[pi], box, opts)
            manual = MANUAL_CHOICES.get((slug, sec, num))
            if manual:
                opts = {label: (manual[index] if manual[index] is not None else opts[label])
                        for index,label in enumerate('ABCD')}
            if '$' not in stem: stem = latexize(stem)
            if opts: opts = {label: latexize(value) for label, value in opts.items()}
            figure_names = []
            figure_locations = []
            regions = figure_rects(doc[pi], box)
            # This source bitmap is solely a written reagent list, not a diagram.
            # The actual visual answer choices are cropped separately below.
            if slug == 'chemistry-amines' and sec == 2 and num == 21:
                regions = []
            regions += [pymupdf.Rect(r) for r in MANUAL_FIGURES.get((slug, sec, num), [])]
            if (slug, sec, num) in VISUAL_OPTION_TOP:
                regions = visual_choice_rects(doc[pi], box, VISUAL_OPTION_TOP[slug, sec, num],
                                              VISUAL_CHOICE_ROWS.get((slug, sec, num)))
            else:
                regions.sort(key=lambda r: (r.y0, r.x0))
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 2 and num == 17:
                # The reagent label is a separate bitmap laid over the reaction
                # arrow; combine them into a single reaction diagram.
                regions = [regions[0] | regions[1]] + regions[2:]
            # The kinetics source stores table headers and cells as separate
            # bitmaps. Join only wide, adjacent fragments whose union does not
            # engulf a printed answer-choice marker.
            if (slug == 'chemistry-chemical-kinetics' and 2 <= len(regions) <= 4
                    and all(r.width >= 50 for r in regions)):
                union = pymupdf.Rect(min(r.x0 for r in regions), min(r.y0 for r in regions),
                                     max(r.x1 for r in regions), max(r.y1 for r in regions))
                markers = [w for w in doc[pi].get_text('words', clip=union)
                           if re.fullmatch(r'\([1-4]\)', w[4])]
                if union.height < 150 and not markers:
                    regions = [union]
            parts = [(pi, box, regions)] + [
                (other_pi, other_box, figure_rects(doc[other_pi], other_box))
                for other_pi, other_box in continuations[i]
            ]
            for figure_pi, figure_box, part_regions in parts:
                for r in part_regions:
                    name = f'Q{num}_fig{len(figure_names)+1}.png'
                    # Exercises reset numbering; their ZIPs are separate.
                    r = pymupdf.Rect(CROP_OVERRIDES.get((slug, sec, num, len(figure_names)+1), r))
                    padded = pymupdf.Rect(r.x0-1.2, r.y0-1.2, r.x1+1.2, r.y1+1.2) & figure_box
                    figures[(sec, name)] = render_clean_figure(doc[figure_pi], padded)
                    figure_names.append(name)
                    figure_locations.append((name, r, figure_pi, figure_box))
            option_figures = {}
            if opts and figure_locations:
                for name, rect, figure_pi, figure_box in figure_locations:
                    words = doc[figure_pi].get_text('words', clip=figure_box)
                    marks = [w for w in words if re.fullmatch(r'\([1-4]\)', w[4])]
                    cx, cy = (rect.x0+rect.x1)/2, (rect.y0+rect.y1)/2
                    candidates = []
                    for w in marks:
                        right = min((v[0] for v in marks if abs(v[1]-w[1])<8 and v[0]>w[0]), default=figure_box.x1)
                        if w[0] < cx < right and abs(cy-(w[1]+w[3])/2)<43:
                            candidates.append((abs(cy-(w[1]+w[3])/2), 'ABCD'[int(w[4][1])-1]))
                    if candidates:
                        label = min(candidates)[1]
                        option_figures.setdefault(label, []).append(name)
            q = {'question_number': num, 'section': SECTIONS[sec], 'page': pi+1,
                 'question_text': stem, 'source_transcription': raw,
                 'has_figure': bool(figure_names),
                 'figures': figure_names or None, 'options': opts,
                 'option_figures': option_figures or None,
                 'correct_answer': keys.get(sec, {}).get(num)}
            questions.append(q)
            per_section[sec].append(num)
    audits = {}
    for sec in (1, 2, 3):
        seq = per_section[sec]
        expected = set(range(1, max(seq or [0])+1)) | set(keys.get(sec, {}))
        audits[SECTIONS[sec]] = {
            'questions': len(seq), 'answer_key_entries': len(keys.get(sec, {})),
            'missing_questions': sorted(expected - set(seq)),
            'duplicate_numbers': sorted(n for n, count in collections.Counter(seq).items() if count > 1),
            'questions_without_key': sorted(set(seq)-set(keys.get(sec, {}))),
        }
    # One ZIP per exercise because question numbering restarts at 1 in each.
    for sec in (1, 2, 3):
        names = sorted((n for s, n in figures if s == sec), key=lambda n:(int(re.search(r'Q(\d+)',n)[1]), n))
        archive = IMAGES / f'{slug}-ex{sec}-figures.zip'
        if names:
            with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
                for name in names:
                    entry = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
                    entry.compress_type = zipfile.ZIP_DEFLATED
                    z.writestr(entry, figures[(sec, name)])
        else:
            archive.unlink(missing_ok=True)  # no empty archive or dummy image
    for sec in (1, 2, 3):
        subset = [q for q in questions if q['section'] == SECTIONS[sec]]
        refs = [name for q in subset for name in q['figures'] or []]
        available = {n for s,n in figures if s == sec}
        payload = {
            'document_metadata': {'source_file': path.name, 'chapter': chapter, 'subject': subject,
                                  'exercise': SECTIONS[sec], 'total_pages': len(doc),
                                  'total_questions_extracted': len(subset), 'total_figures_cropped': len(available),
                                  'figure_archive': f'{slug}-ex{sec}-figures.zip' if available else None},
            'questions': subset,
            'qa_audit_report': {**audits[SECTIONS[sec]],
                'broken_image_links': len(set(refs)-available),
                'orphaned_images': len(available-set(refs)),
                'cropped_images_verified_text_free': False,
                'math_latex_verified': False,
                'notes': 'Automated bitmap-region screening and link/sequence audit only. Manual OCR/visual review and LaTeX proofreading remain required; vector-only artwork or adjacent labels may be missed.'},
        }
        (DATA / f'{slug}-ex{sec}.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n')
    return slug, audits, len(figures)


def main():
    folder = Path(sys.argv[1] if len(sys.argv)>1 else '/tmp/arena-coding-uploads')
    DATA.mkdir(exist_ok=True)
    IMAGES.mkdir(exist_ok=True)
    report = {}
    for filename in CHAPTERS:
        path = folder / filename
        if not path.exists(): raise FileNotFoundError(path)
        slug, audit, figs = extract(path)
        report[filename] = {'output_prefix': slug, 'sections': audit, 'figure_count': figs}
        print(filename, sum(a['questions'] for a in audit.values()), 'questions,', figs, 'figures, missing', [a['missing_questions'] for a in audit.values()], flush=True)
    (DATA / 'pdf-extraction-qa-report.json').write_text(json.dumps(report, indent=2) + '\n')

if __name__ == '__main__': main()
