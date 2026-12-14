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
OPTION = re.compile(r'(?<!\w)\(([1-4])\)\s*')
CODE = re.compile(r'\b[A-Z]{2}\d{4,5}\b')
ARTIFACT = re.compile(r'\$//\s*\(\s*1\s*[®+]?|/\(\s*1\s*[®+]?|[\uf020-\uf0ff]|[\uf8e0-\uf8ff]')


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
    text = ARTIFACT.sub('', text)
    # Dollar signs in these publisher PDFs are residues of the diagonal
    # watermark, not authored LaTeX delimiters.
    text = text.replace('$', '')
    text = CODE.sub('', text)
    text = re.sub(r"(?m)^\s*(?:Pre Medical|Pre-Medical|EXERCISE-[IVX]+.*|ANSWER(?:'S)? KEY|Build Up Your Understanding)\s*$", '', text, flags=re.I)
    # trim meaningless layout whitespace while keeping the publisher's wording
    text = '\n'.join(re.sub(r'\s{2,}', ' ', s).strip() for s in text.splitlines())
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


def split_options(text):
    matches = list(OPTION.finditer(text))
    # Single or repeated (1) in prose does not necessarily introduce choices.
    first = next((i for i, v in enumerate(matches) if v.group(1) == '1' and any(t.group(1) == '2' for t in matches[i+1:])), None)
    if first is None:
        return text, None
    matches = matches[first:]
    stem = text[:matches[0].start()].strip()
    options = {}
    for j, match in enumerate(matches):
        label = 'ABCD'[int(match.group(1))-1]
        if label not in options:
            end = matches[j+1].start() if j+1 < len(matches) else len(text)
            options[label] = text[match.end():end].strip()
    return stem, options if len(options) >= 2 else None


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
                if fragments and pi != section_starts[sec] and entries:
                    lead = clean(page.get_text('text', clip=pymupdf.Rect(left, 72, right, entries[0][0]-1.2), sort=True))
                    if lead and len(lead) > 12 and 'EXERCISE-' not in lead:
                        number0, page0, col0, old, box0 = fragments[-1]
                        fragments[-1] = (number0, page0, col0, old+'\n'+lead, box0)
                for k, (y, number) in enumerate(entries):
                    end = entries[k+1][0] if k+1 < len(entries) else (key_top if key_top else 757)
                    if end <= y: continue
                    box = pymupdf.Rect(left, y-0.9, right, end-0.9)
                    raw = clean(page.get_text('text', clip=box, sort=True))
                    raw = re.sub(r'^\s*'+str(number)+r'\s*\.?\s*', '', raw, count=1)
                    fragments.append((number, pi, col, raw, box))
        for i, (num, pi, col, raw, box) in enumerate(fragments):
            stem, opts = split_options(raw)
            figure_names = []
            for r in figure_rects(doc[pi], box):
                name = f'Q{num}_fig{len(figure_names)+1}.png'
                # Multiple exercises reset numbering; the ZIP is per exercise.
                # Rasterize the tight source-region at 300 DPI, without text padding.
                padded = pymupdf.Rect(r.x0-1.2, r.y0-1.2, r.x1+1.2, r.y1+1.2) & box
                figures[(sec, name)] = render_clean_figure(doc[pi], padded)
                figure_names.append(name)
            q = {'question_number': num, 'section': SECTIONS[sec], 'page': pi+1,
                 'question_text': stem, 'source_transcription': raw,
                 'has_figure': bool(figure_names),
                 'figures': figure_names or None, 'options': opts,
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
