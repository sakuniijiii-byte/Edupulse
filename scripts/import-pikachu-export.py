#!/usr/bin/env python3
"""Import Pikachu Books export (pikachu-export.json) into Edupulse Practice banks.

Source questions are image-stem MCQs: the stem (and printed options) live in a
PW CDN image; options[] carry letter labels and correctOptionIds. We emit
banks with q='' and img=[stem URL] (the site normalizer accepts image-stem
questions), options as cleaned text / letter labels, a = 1-based answer.

Only Biology/Chemistry/Physics are imported (the site's subject lists are
hardcoded to those three). Chapters are mapped onto the existing Edupulse
taxonomy via normalization + aliases; genuinely new topics become new
chapters (keyed by normalized title, display = most common cleaned variant).
"""
import json, re, html, os, sys, collections

SUBJECTS = ('Biology', 'Chemistry', 'Physics')

# ---------- title normalization ----------
def _singular(w):
    if w == 'organization': return 'organisation'
    if w == 'center': return 'centre'
    if len(w) > 4 and w.endswith('ies'): return w[:-3] + 'y'
    if len(w) > 3 and w.endswith('s') and not w.endswith(('ss', 'us', 'is')): return w[:-1]
    return w

def norm2(t):
    t = re.sub(r'\([^)]*\)', ' ', str(t or ''))
    t = t.lower().replace('&', ' and ')
    t = re.sub(r'[^a-z0-9 ]', ' ', t)
    toks = [_singular(w) for w in t.split() if w != 'the']
    return ' '.join(toks)

def clean_title(t):
    t = re.sub(r'\([^)]*\)', ' ', str(t or ''))
    t = re.sub(r'\s+', ' ', t).strip().strip(' .')
    if len(t.split()) > 2 and re.search(r'\b(i{1,3}|iv|v)$', t.lower()):
        t = re.sub(r'[\s\-]+(I{1,3}|IV|V)$', '', t).strip()
    return t or 'Untitled'

# ---------- existing taxonomy + aliases ----------
EXISTING = {
 'Biology': ['Diversity in the Living World', 'Biological Classification', 'Plant Kingdom', 'Animal Kingdom', 'Morphology and Anatomy of Flowering Plants', 'Structural Organisation in Animals', 'Cell: The Unit of Life', 'Biomolecules', 'Cell Cycle and Cell Division', 'Transport in Plants', 'Mineral Nutrition', 'Photosynthesis in Plants', 'Respiration in Plants', 'Plant Growth and Development', 'Breathing and Exchange of Gases', 'Body Fluids and Circulation', 'Excretory Products and their Elimination', 'Locomotion and Movement', 'Neural Control and Coordination', 'Chemical Coordination and Integration', 'Reproduction in Organisms', 'Sexual Reproduction in Flowering Plants', 'Human Reproduction', 'Reproductive Health', 'Principles of Inheritance and Variation', 'Molecular Basis of Inheritance', 'Evolution', 'Human Health and Disease', 'Microbes in Human Welfare', 'Biotechnology: Principles and Processes', 'Biotechnology and its Applications', 'Organisms and Populations', 'Ecosystem', 'Biodiversity and Conservation', 'Environmental Issues', 'Strategies for Enhancement in Food Production', 'Digestion and Absorption'],
 'Chemistry': ['Some Basic Concepts of Chemistry', 'Structure of Atom', 'Chemical Thermodynamics', 'Chemical and Ionic Equilibrium', 'Solutions', 'Electrochemistry and Redox Reactions', 'Chemical Kinetics', 'Classification of Elements and Periodicity', 'Chemical Bonding', 'p-Block Elements', 'd- and f-Block Elements', 'Coordination Compounds', 'Purification and Characterisation', 'General Organic Chemistry', 'Hydrocarbons', 'Haloalkanes and Haloarenes', 'Oxygen-Containing Compounds', 'Nitrogen-Containing Compounds', 'Biomolecules', 'Principles Related to Practical Chemistry'],
 'Physics': ['Basic Mathematics and Vectors', 'Units and Measurements', 'Motion in a Straight Line', 'Motion in a Plane', 'Laws of Motion', 'Work, Energy and Power', 'Rotational Motion', 'Gravitation', 'Mechanical Properties of Solids', 'Mechanical Properties of Fluids', 'Thermal Properties of Matter', 'Thermodynamics', 'Kinetic Theory of Gases', 'Oscillations', 'Waves', 'Electric Charges and Fields', 'Electrostatic Potential and Capacitance', 'Current Electricity', 'Moving Charges and Magnetism', 'Magnetism and Matter', 'Electromagnetic Induction', 'Alternating Current', 'Electromagnetic Waves', 'Ray Optics and Optical Instruments', 'Wave Optics', 'Dual Nature of Radiation and Matter', 'Atoms', 'Nuclei', 'Semiconductor Electronics', 'Relativity'],
}
TARGET_NORM = {s: {norm2(c): c for c in chs} for s, chs in EXISTING.items()}

ALIASES_RAW = {
 'Biology': {
  'Morphology of Flowering Plants': 'Morphology and Anatomy of Flowering Plants',
  'Anatomy of Flowering Plants': 'Morphology and Anatomy of Flowering Plants',
  'Photosynthesis in Higher Plants': 'Photosynthesis in Plants',
  'The Living World': 'Diversity in the Living World',
  'Diversity in Living Organisms': 'Diversity in the Living World',
  'The Fundamental Unit of Life': 'Cell: The Unit of Life',
  'Cockroach and Frog': 'Structural Organisation in Animals',
  'Tissues': 'Structural Organisation in Animals',
  'Biodiversity & its Conservation': 'Biodiversity and Conservation',
  'Why do we Fall ill?': 'Human Health and Disease',
  'Improvement in Food Resources': 'Strategies for Enhancement in Food Production',
  'Our Environment': 'Environmental Issues',
  'Control and Coordination': 'Neural Control and Coordination',
  'Heredity and Evolution': 'Principles of Inheritance and Variation',
 },
 'Chemistry': {
  'Equilibrium': 'Chemical and Ionic Equilibrium',
  'Ionic Equilibrium': 'Chemical and Ionic Equilibrium',
  'Chemical Equilibrium': 'Chemical and Ionic Equilibrium',
  'Electrochemistry': 'Electrochemistry and Redox Reactions',
  'Redox Reaction': 'Electrochemistry and Redox Reactions',
  'Redox Reactions and Electrochemistry': 'Electrochemistry and Redox Reactions',
  'Amines': 'Nitrogen-Containing Compounds',
  'Amines and Diazonium Salts': 'Nitrogen-Containing Compounds',
  'Aromatic Compounds Containing Nitrogen': 'Nitrogen-Containing Compounds',
  'Aliphatic Compounds Containing Nitrogen.': 'Nitrogen-Containing Compounds',
  'Thermodynamics': 'Chemical Thermodynamics',
  'Thermodynamics & Thermochemistry': 'Chemical Thermodynamics',
  'Thermodynamics and Thermochemistry': 'Chemical Thermodynamics',
  'Thermochemistry': 'Chemical Thermodynamics',
  'Chemical Bonding & Molecular Structure': 'Chemical Bonding',
  'Alcohols, Phenols and Ethers': 'Oxygen-Containing Compounds',
  'Alcohols and Ethers': 'Oxygen-Containing Compounds',
  'Aldehydes, Ketones and Carboxylic Acids': 'Oxygen-Containing Compounds',
  'Aldehydes and Ketones.': 'Oxygen-Containing Compounds',
  'Carboxylic Acids and their Derivatives': 'Oxygen-Containing Compounds',
  'Classification of Elements & Periodicity in Properties': 'Classification of Elements and Periodicity',
  'Periodic Table': 'Classification of Elements and Periodicity',
  'Periodic Classification of Elements': 'Classification of Elements and Periodicity',
  'Periodic Classification and Periodic Properties': 'Classification of Elements and Periodicity',
  'Classification of Elements': 'Classification of Elements and Periodicity',
  'Some Basic Principles and Techniques: General Organic Chemistry': 'General Organic Chemistry',
  'GOC': 'General Organic Chemistry',
  'Organic Chemistry': 'General Organic Chemistry',
  'Isomerism': 'General Organic Chemistry',
  'Optical Isomerism': 'General Organic Chemistry',
  'IUPAC Nomenclature': 'General Organic Chemistry',
  'Nomenclature of Organic Compounds': 'General Organic Chemistry',
  'Name Reactions': 'General Organic Chemistry',
  'Reagent Guide': 'General Organic Chemistry',
  'Solvent and Nucleophilicity': 'General Organic Chemistry',
  'Important Oxidizing and Reducing Agent': 'General Organic Chemistry',
  'Atomic Structure': 'Structure of Atom',
  'Mole Concept': 'Some Basic Concepts of Chemistry',
  'Atoms and Molecules': 'Some Basic Concepts of Chemistry',
  'Purification and Analysis of Organic Compound': 'Purification and Characterisation',
  'Principles of Qualitative Analysis Salt Analysis': 'Principles Related to Practical Chemistry',
  'Qualitative Analysis of Inorganic Salts': 'Principles Related to Practical Chemistry',
  'Qualitative, Quantitative Analysis and Purification': 'Principles Related to Practical Chemistry',
  'Salt Analysis': 'Principles Related to Practical Chemistry',
  'Practical Chemistry': 'Principles Related to Practical Chemistry',
  'Practical Organic Chemistry': 'Principles Related to Practical Chemistry',
  'Solutions and Colligative Properties': 'Solutions',
  'Alkyl Halides': 'Haloalkanes and Haloarenes',
  'Aryl Halides and Phenols': 'Haloalkanes and Haloarenes',
  'Benzene and Alkyl Benzene.': 'Hydrocarbons',
  'p-Block Elements-II': 'p-Block Elements',
  'p-Block Elements-I': 'p-Block Elements',
  'p-Block': 'p-Block Elements',
  'd & f-Block': 'd- and f-Block Elements',
  'Transition and Inner-Transition Elements': 'd- and f-Block Elements',
  'Hydrogen and its Compound': 'Hydrogen',
  'Extraction of Metals': 'General Principles and Processes of Isolation of Metals',
  'General Principles and Processes of Isolation of Elements': 'General Principles and Processes of Isolation of Metals',
  'Polymers and Chemistry in Everyday Life': 'Chemistry in Everyday Life',
  'Solid State': 'The Solid State',
 },
 'Physics': {
  'Kinetic Theory': 'Kinetic Theory of Gases',
  'Gas Laws': 'Kinetic Theory of Gases',
  'Units and Dimension': 'Units and Measurements',
  'Error and Measurement': 'Units and Measurements',
  'Semiconductor Electronics Materials, Devices and Simple Circuits': 'Semiconductor Electronics',
  'Semiconductor': 'Semiconductor Electronics',
  'Work, Power & Energy': 'Work, Energy and Power',
  'Work and Energy': 'Work, Energy and Power',
  'Centre of Mass & System of Particles': 'Rotational Motion',
  'Center of Mass': 'Rotational Motion',
  'System of Particles and Rotational Motion': 'Rotational Motion',
  'Rotation': 'Rotational Motion',
  "Newton's laws of motion": 'Laws of Motion',
  "Newton's Laws of motion & Friction": 'Laws of Motion',
  'Force and Laws of Motion': 'Laws of Motion',
  'Friction': 'Laws of Motion',
  'Collision': 'Work, Energy and Power',
  'Circular Motion': 'Motion in a Plane',
  'Motion in 1-D': 'Motion in a Straight Line',
  'Kinematics': 'Motion in a Straight Line',
  'Motion': 'Motion in a Straight Line',
  'Mathematical Tools': 'Basic Mathematics and Vectors',
  'Mathematics Tools': 'Basic Mathematics and Vectors',
  'Basic Maths & Calculus': 'Basic Mathematics and Vectors',
  'Basic Maths': 'Basic Mathematics and Vectors',
  'Vector': 'Basic Mathematics and Vectors',
  'Capacitance': 'Electrostatic Potential and Capacitance',
  'Capacitor': 'Electrostatic Potential and Capacitance',
  'Electric Potential and Dipole': 'Electrostatic Potential and Capacitance',
  'Electric Potential': 'Electrostatic Potential and Capacitance',
  'Electrostatics': 'Electric Charges and Fields',
  'Optics': 'Ray Optics and Optical Instruments',
  'Ray Optics': 'Ray Optics and Optical Instruments',
  'Light Reflection and Refraction': 'Ray Optics and Optical Instruments',
  'Human Eye and the Colourful World': 'Ray Optics and Optical Instruments',
  'KTG & Thermodynamics': 'Thermodynamics',
  'KTG and Thermodynamics': 'Thermodynamics',
  'Heat and Thermodynamics': 'Thermodynamics',
  'Heat Transfer': 'Thermal Properties of Matter',
  'Wave Motion': 'Waves',
  'Wave and Sound Motion': 'Waves',
  'Sound': 'Waves',
  'Simple Harmonic Motion': 'Oscillations',
  'Magnetics': 'Moving Charges and Magnetism',
  'Magnetism': 'Moving Charges and Magnetism',
  'Magnetic Effect of Electric Current': 'Moving Charges and Magnetism',
  'Elasticity': 'Mechanical Properties of Solids',
  'Fluid Mechanics': 'Mechanical Properties of Fluids',
  'Fluid Mechanics and Dynamics': 'Mechanical Properties of Fluids',
  'Dual Nature': 'Dual Nature of Radiation and Matter',
  'Electricity': 'Current Electricity',
 },
}
ALIASES = {s: {norm2(k): v for k, v in d.items()} for s, d in ALIASES_RAW.items()}

PREFIX_RULES = [
 ('Chemistry', 'organic chemistry some basic principle and technique', 'General Organic Chemistry'),
 ('Chemistry', 'some basic principle and technique', 'General Organic Chemistry'),
]

SKIP_PATTERNS = [re.compile(p) for p in (
    r'\brts set\b', r'\bmock test\b', r'\bneet \d{4} paper\b',
    r'\bjee advanced solved paper\b', r'cbse.*paper', r'^new neet essentials\b',
)]
SKIP_GENERIC_RAW = {
 'Physics': ['Modern Physics', 'Properties of Matter', 'General Physics',
             'Experiment Skills in Physics', 'Experimental Skills',
             'Electromagnetic Induction, Alternating Current and Electromagnetic Waves'],
 'Chemistry': [], 'Biology': [],
}
SKIP_GENERIC = {s: {norm2(x) for x in v} for s, v in SKIP_GENERIC_RAW.items()}

def resolve_chapter(subject, title):
    """Return (kind, key, display_hint, via_alias).
    kind: 'existing' (key=chapter name) | 'new' (key=norm2) | 'skip'."""
    low = str(title or '').lower()
    if any(p.search(low) for p in SKIP_PATTERNS): return ('skip', None, None, False)
    key = norm2(title)
    if key in SKIP_GENERIC.get(subject, set()): return ('skip', None, None, False)
    amap = ALIASES.get(subject, {})
    if key in amap:
        tgt = amap[key]
        if tgt in EXISTING[subject]: return ('existing', tgt, tgt, True)
        return ('new', norm2(tgt), tgt, True)
    for subj, prefix, tgt in PREFIX_RULES:
        if subject == subj and key.startswith(prefix):
            return ('existing', tgt, tgt, True)
    if key in TARGET_NORM.get(subject, {}):
        return ('existing', TARGET_NORM[subject][key], TARGET_NORM[subject][key], False)
    return ('new', key, clean_title(title), False)

# ---------- question conversion ----------
TAG_RE = re.compile(r'<[^>]+>')
def clean_text(v):
    if v is None: return ''
    if isinstance(v, dict): v = v.get('en') or next((x for x in v.values() if isinstance(x, str)), '')
    s = html.unescape(TAG_RE.sub(' ', str(v)))
    return re.sub(r'\s+', ' ', s).strip()

def convert_question(q):
    imgs = q.get('images') or {}
    stem_url = imgs.get('en') if isinstance(imgs, dict) else None
    if not stem_url or not str(stem_url).startswith('http'):
        return None, 'no-stem-image'
    opts_raw = q.get('options') or []
    if len(opts_raw) < 2: return None, 'too-few-options'
    if len(opts_raw) > 8: return None, 'too-many-options'
    correct_ids = set(q.get('correctOptionIds') or [])
    opt_ids = [(o.get('id') if isinstance(o, dict) else None) for o in opts_raw]
    correct_idx = [i for i, oid in enumerate(opt_ids) if oid in correct_ids]
    if not correct_idx: return None, 'no-correct-option'
    opts = []
    for i, o in enumerate(opts_raw):
        t = clean_text(o.get('text')) if isinstance(o, dict) else clean_text(o)
        if not t: t = chr(65 + i)
        elif len(t) == 1 and t.isalpha(): t = t.upper()
        opts.append(t)
    sol = ''
    for s in (q.get('solutions') or []):
        if isinstance(s, dict) and s.get('text'):
            sol = clean_text(s.get('text'))[:10000]
            if sol: break
    out = {
        'id': 'pk-' + str(q.get('id') or re.sub(r'\W', '', stem_url)[-16:]),
        'no': 0,
        'q': '',
        'o': opts,
        'a': correct_idx[0] + 1,
        's': sol,
        'c': '',  # filled after chapter display resolution
        'topic': str(q.get('topic') or ''),
        'section': 'pikachu',
        'source': 'pikachu',
        'img': [stem_url],
    }
    if len(correct_idx) > 1: out['acceptedCorrect'] = correct_idx
    if q.get('exam'): out['exam'] = str(q['exam'])[:80]
    sort_key = (str(q.get('_sort_book') or ''), str(q.get('_sort_ex') or ''), q.get('number') or 0, stem_url)
    return (out, sort_key), None

def slugify(s):
    s = re.sub(r'[^a-z0-9]+', '-', str(s).lower()).strip('-')
    return s or 'chapter'

def main():
    src = sys.argv[1] if len(sys.argv) > 1 else '/tmp/pikachu/pikachu-export.json'
    data = json.load(open(src, encoding='utf-8'))
    books = data.get('books') or {}

    banks = {}   # (kind, subject, key) -> {stem_url: (sort_key, question)}
    new_hints = collections.defaultdict(collections.Counter)  # (subject, norm2) -> Counter(display)
    alias_used = collections.Counter()
    skipped_chapters = collections.Counter()
    skip_reasons = collections.Counter()
    subject_excluded = collections.Counter()

    book_items = []
    for bid, book in books.items():
        if not isinstance(book, dict): continue
        entry = book.get('catalogEntry') or {}
        book_items.append((str(entry.get('title') or bid), bid, book))
    book_items.sort(key=lambda x: (x[0], x[1]))

    for book_title, bid, book in book_items:
        entry = book.get('catalogEntry') or {}
        chs_obj = book.get('chapters') or {}
        ch_list = chs_obj.get('chapters') if isinstance(chs_obj, dict) else chs_obj
        ch_map = {}
        for c in (ch_list or []):
            if isinstance(c, dict): ch_map[c.get('id')] = c
        exs = book.get('exercises') or {}
        for eid, ex in exs.items():
            if not isinstance(ex, dict): continue
            ch = ch_map.get(ex.get('chapterId')) or {}
            subject = ch.get('subject') or entry.get('subject') or ''
            if subject not in SUBJECTS:
                subject_excluded[subject or '?'] += 1
                continue
            title = ch.get('title') or ''
            kind, key, hint, via_alias = resolve_chapter(subject, title)
            if kind == 'skip':
                skipped_chapters[f'{subject}|{title}'] += 1
                continue
            if kind == 'new':
                new_hints[(subject, key)][hint] += 1
            elif via_alias:
                alias_used[f'{subject}|{title} -> {key}'] += 1
            bank = banks.setdefault((kind, subject, key), {})
            for sec in (ex.get('sections') or []):
                if not isinstance(sec, dict): continue
                for q in (sec.get('questions') or []):
                    if not isinstance(q, dict): continue
                    q = dict(q); q['_sort_book'] = book_title; q['_sort_ex'] = str(ex.get('name') or eid)
                    res, reason = convert_question(q)
                    if res is None:
                        skip_reasons[reason] += 1
                        continue
                    out, sort_key = res
                    url = out['img'][0]
                    if url in bank:
                        skip_reasons['duplicate-stem-in-chapter'] += 1
                        continue
                    bank[url] = (sort_key, out)

    # Resolve new-chapter display names.
    def display_for(subject, key):
        hints = new_hints.get((subject, key), {})
        if not hints: return clean_title(key)
        return hints.most_common(1)[0][0]

    os.makedirs('data', exist_ok=True)
    report = {'skipped_reasons': dict(skip_reasons),
              'excluded_subjects_exercises': dict(subject_excluded),
              'skipped_chapters': dict(skipped_chapters.most_common(60)),
              'alias_used_top': dict(alias_used.most_common(100)),
              'banks': [], 'new_chapters': []}
    total_questions = 0
    for (kind, subject, key), bank in sorted(banks.items()):
        if not bank: continue
        chapter = key if kind == 'existing' else display_for(subject, key)
        if kind == 'new':
            report['new_chapters'].append({'subject': subject, 'chapter': chapter})
        items = sorted(bank.values(), key=lambda kv: kv[0])
        questions = []
        for n, (_, out) in enumerate(items, 1):
            out = dict(out); out['no'] = n; out['c'] = chapter
            if not out.get('topic'): out['topic'] = chapter
            questions.append(out)
        total_questions += len(questions)
        fname = f"data/{slugify(subject)}-{slugify(chapter)}-pikachu.json"
        doc = collections.OrderedDict([
            ('sourceId', 'pikachu'),
            ('sourceLabel', 'Pikachu Books (PW)'),
            ('exercise', 'pikachu'),
            ('exerciseLabel', 'Pikachu Books'),
            ('chapter', chapter),
            ('subject', subject),
            ('importSource', 'https://pikachu-books.vercel.app (browser export pikachu-export.json)'),
            ('questions', questions),
        ])
        with open(fname, 'w', encoding='utf-8') as f:
            json.dump(doc, f, ensure_ascii=False, indent=1)
            f.write('\n')
        report['banks'].append({'file': fname, 'subject': subject, 'chapter': chapter,
                                'questions': len(questions), 'new_chapter': kind == 'new'})

    report['total_questions'] = total_questions
    report['bank_count'] = len(report['banks'])
    with open('PIKACHU-IMPORT-REPORT.json', 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    md = ['# Pikachu Books import report', '',
          f"- Exported at: {data.get('exportedAt')}",
          f"- Books in export: {len(books)}",
          f"- Questions converted (bank entries after dedupe): {total_questions}",
          f"- Bank files written: {len(report['banks'])}",
          f"- New chapters created: {len(report['new_chapters'])}",
          '', '## Skipped reasons (question level)', '']
    for k, v in skip_reasons.most_common(): md.append(f'- {k}: {v}')
    md += ['', '## Excluded subjects (exercise count)', '']
    for k, v in subject_excluded.most_common(): md.append(f'- {k}: {v}')
    md += ['', '## Skipped chapters (test papers / generic modules)', '']
    for k, v in skipped_chapters.most_common(): md.append(f'- {k}: {v}')
    md += ['', '## New chapters', '']
    for nc in sorted(report['new_chapters'], key=lambda x: (x['subject'], x['chapter'])):
        md.append(f"- {nc['subject']} | {nc['chapter']}")
    md += ['', '## Banks', '']
    for b in report['banks']: md.append(f"- {b['file']}: {b['questions']} questions")
    open('PIKACHU-IMPORT-REPORT.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    print(f"converted={total_questions} banks={len(report['banks'])} new_chapters={len(report['new_chapters'])}")
    print('skip reasons:', dict(skip_reasons))
    print('excluded subjects:', dict(subject_excluded))

if __name__ == '__main__':
    main()
