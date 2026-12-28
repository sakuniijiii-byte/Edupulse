#!/usr/bin/env python3
"""Extract a downloaded NCERT chapter PDF into EduPulse reader JSON.

Usage (on your own machine, with PDFs you downloaded yourself):
    pip install pypdf
    # one chapter:
    python scripts/extract-ncert-chapters.py --pdf kebo104.pdf \
        --slug animal-kingdom --title "Animal Kingdom" --chapter 4 \
        --book "NCERT Biology Class XI" --start-page 46
    # batch: every keXXnnn.pdf in a folder, matched to the catalogue:
    python scripts/extract-ncert-chapters.py --dir ~/ncert-pdfs

Writes ncert/ncert-<slug>.json (same schema as the existing extracts) and
updates ncert/ncert-index.json. Then run:
    node scripts/generate-ncert-catalogue.mjs

Copyright note: NCERT textbooks are copyrighted. NCERT permits downloading
them for study/reference; republication or redistributing them inside
software is prohibited by NCERT's terms (see the notice on
https://ncert.nic.in/textbook.php). Use this extractor for your own study
copy. The files it generates are git-ignored by default (see .gitignore) —
force-add them only if you hold the rights to do so.
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOK_LABELS = {
    "kebo1": "NCERT Biology Class XI", "kebo2": "NCERT Biology Class XII",
    "kech1": "NCERT Chemistry Class XI", "kech2": "NCERT Chemistry Class XII",
    "keph1": "NCERT Physics Class XI", "keph2": "NCERT Physics Class XII",
}
HEADING_RE = re.compile(r"^(\d+(?:\.\d+)*)\.?\s+([A-Z][A-Za-z0-9 ,\-']{2,70})$")
SENTENCE_RE = re.compile(r"[^.!?]+(?:[.!?]+|$)")


def _page_lines(text):
    return [ln.strip() for ln in text.splitlines()]


def _repeated_edges(pages_lines):
    """Lines that appear as first/last non-empty line on >60% of pages
    (running headers/footers) — removed everywhere."""
    if len(pages_lines) < 2:
        return set()
    page_hits = Counter()
    for lines in pages_lines:
        ne = [ln for ln in lines if ln]
        if ne:
            for ln in {ne[0], ne[-1]}:
                page_hits[ln] += 1
    threshold = max(2, -(-len(pages_lines) * 3 // 5))  # ceil(60% of pages)
    return {ln for ln, n in page_hits.items() if n >= threshold and len(ln) > 2}


def detect_start_page(pages_text):
    """Vote on the printed page number of the first PDF page from
    standalone page numbers near page edges. Returns None if unsure."""
    votes = Counter()
    for idx, text in enumerate(pages_text):
        ne = [ln.strip() for ln in text.splitlines() if ln.strip()]
        for ln in ne[:3] + ne[-3:]:
            if re.fullmatch(r"\d{1,3}", ln):
                votes[int(ln) - idx] += 1
                continue
            fm = re.match(r"^(\d{1,3})(?=[A-Za-z])", ln)
            if fm and len(ln) <= 18:
                votes[int(fm.group(1)) - idx] += 1
                continue
            sm = re.match(r"^(\d{1,3})\s+([A-Z][A-Za-z]+)$", ln)
            if sm and len(ln) <= 22:
                votes[int(sm.group(1)) - idx] += 1
                continue
            tm = re.match(r"^[A-Za-z]{2,}\s*(\d{1,3})$", ln)
            if tm and len(ln) <= 20:
                votes[int(tm.group(1)) - idx] += 1
    if not votes:
        return None
    best, count = votes.most_common(1)[0]
    return best if best >= 1 and count >= 2 else None


def _split_sentences(text):
    out = []
    for m in SENTENCE_RE.finditer(text):
        s = m.group(0).strip()
        if len(s) >= 2:
            out.append(s)
    return out


def _paragraphs(lines):
    """Join wrapped lines into paragraphs (blank-line separated)."""
    paras, cur = [], []
    for ln in lines:
        if ln:
            cur.append(ln)
        elif cur:
            paras.append(" ".join(cur))
            cur = []
    if cur:
        paras.append(" ".join(cur))
    cleaned = []
    for p in paras:
        p = p.replace("- ", "-")  # hyphenation across line joins
        p = re.sub(r"\s+", " ", p).strip()
        if p:
            cleaned.append(p)
    return cleaned


def convert_pages(pages_text, meta):
    slug = meta["id"]
    start = int(meta.get("startPage") or 1)
    pages_lines = [_page_lines(t) for t in pages_text]
    repeated = _repeated_edges(pages_lines)
    sections, exercises, pages = [], [], []
    sentence_total = 0
    current_section = None
    in_exercises = False
    ex_no = None
    ex_item = 0

    ex_start_page = None
    for _i, _lines in enumerate(pages_lines):
        if _i < 0.35 * len(pages_lines):
            continue
        if any(ln.strip().upper() in ("EXERCISES", "EXERCISE", "ADDITIONAL EXERCISES") for ln in _lines):
            ex_start_page = _i
            break

    for pdf_idx, lines in enumerate(pages_lines):
        pg = start + pdf_idx
        if ex_start_page is not None and pdf_idx == ex_start_page:
            in_exercises = True
        body_lines = [ln for ln in lines if ln not in repeated]
        # drop standalone page numbers sitting at either edge (after the
        # running-header strip, so a number under the header still goes)
        while True:
            ne = [(i, ln) for i, ln in enumerate(body_lines) if ln]
            if not ne:
                break
            dropped = False
            for i, ln in (ne[:2] + ne[-2:]):
                if re.fullmatch(r"\d{1,3}", ln) or (len(ln) <= 22 and (re.match(r"^\d{1,3}(?=[A-Za-z])", ln) or re.match(r"^\d{1,3}\s+[A-Z][A-Za-z]+$", ln) or re.match(r"^[A-Za-z]{2,}\s*\d{1,3}$", ln))):
                    body_lines[i] = ""
                    dropped = True
            if not dropped:
                break
        blocks = []
        para_lines = []

        def flush_para():
            nonlocal sentence_total
            if not para_lines:
                return
            para = re.sub(r"\s+", " ", " ".join(para_lines)).strip()
            para_lines.clear()
            if not para:
                return
            sentences = []
            for si, s in enumerate(_split_sentences(para)):
                sentences.append({
                    "id": f"{slug}-p{pg}-{len(blocks)}-{si}",
                    "text": s, "hl": None, "marks": [],
                })
            sentence_total += len(sentences)
            blocks.append({"type": "text", "section": current_section, "sentences": sentences})

        # Line-based pass: real PDF text flow rarely preserves the blank
        # lines around headings, so classify headings/exercise items per
        # line and only join the remaining lines into paragraphs.
        for ln in body_lines:
            stripped = ln.strip()
            if not stripped:
                flush_para()
                continue
            if (stripped.upper() in ("EXERCISES", "EXERCISE", "ADDITIONAL EXERCISES")
                    and pdf_idx >= 0.35 * len(pages_lines)):
                flush_para()
                if not in_exercises or not ex_item:
                    ex_no = None
                    ex_item = 0
                    exercises = []
                in_exercises = True
                _ht = stripped.title()
                if not (blocks and blocks[-1].get("type") == "heading" and blocks[-1].get("text") == _ht):
                    blocks.append({"type": "heading", "section": None, "text": _ht})
                continue
            hm = HEADING_RE.match(stripped) if len(stripped) <= 90 else None
            if hm and not in_exercises:
                flush_para()
                sec_id, sec_title = hm.group(1), hm.group(2).strip()
                sections.append({"id": sec_id, "title": sec_title,
                                  "level": sec_id.count(".") + 1, "page": pg})
                current_section = sec_id
                blocks.append({"type": "heading", "section": sec_id, "text": sec_title})
                continue
            if (not in_exercises and stripped.isupper() and 4 <= len(stripped) <= 70
                    and len(stripped.split()) <= 12 and not stripped.endswith(".")):
                flush_para()
                blocks.append({"type": "heading", "section": current_section, "text": stripped.title()})
                continue
            if in_exercises:
                bd = re.match(r"^(\d+)\.(\d+)$", stripped)
                if bd and int(bd.group(2)) >= (ex_item or 0) + 1:
                    flush_para()
                    ex_no = (ex_no or 0) + 1
                    ex_item = int(bd.group(2))
                    exercises.append({"no": ex_no, "text": "", "page": pg})
                    continue
                bn = re.match(r"^(\d+)\.?$", stripped)
                if bn and ((ex_no or 0) + 1 <= int(bn.group(1)) <= (ex_no or 0) + 3 or not exercises):
                    flush_para()
                    ex_no = int(bn.group(1)); ex_item = 0
                    exercises.append({"no": ex_no, "text": "", "page": pg})
                    continue
                dm = (re.match(r"^(\d+)\.(\d+)\s+(.*)$", stripped)
                      or re.match(r"^(\d+)\.\s+(\d+)\s+(.*)$", stripped))
                pm = re.match(r"^(\d+)\.\s*(.*)$", stripped)
                nxt = None; rest = ""
                if dm and int(dm.group(2)) >= (ex_item or 0) + 1:
                    nxt = (ex_no or 0) + 1; rest = dm.group(3); ex_item = int(dm.group(2))
                elif pm and (int(pm.group(1)) == (ex_no or 0) + 1 or not exercises):
                    nxt = int(pm.group(1)); rest = pm.group(2); ex_item = 0
                if nxt is not None:
                    flush_para()
                    ex_no = nxt
                    exercises.append({"no": ex_no, "text": rest.strip(), "page": pg})
                    para_lines.append(stripped)
                    continue
                if exercises:
                    exercises[-1]["text"] += " " + stripped
                    continue
            para_lines.append(stripped)
        flush_para()
        pages.append({"pg": pg, "pdf": pdf_idx + 1, "blocks": blocks})

    for e in exercises:
        e["text"] = re.sub(r"\s+", " ", e["text"]).strip()
    exercises = [e for e in exercises if len(e["text"]) >= 8]

    return {
        "schema": 1,
        "id": slug,
        "book": meta["book"],
        "chapter": meta["chapter"],
        "title": meta["title"],
        "sourcePdf": meta.get("sourcePdf") or f"{slug}.pdf",
        "pageOffset": start - 1,
        "legend": {"note": "Plain-text extraction; no highlights. See NCERT-EXTRACTION.md."},
        "counts": {
            "pages": len(pages),
            "sections": len(sections),
            "sentences": sentence_total,
            "highlightedSentences": 0,
            "exercises": len(exercises),
        },
        "sections": sections,
        "pages": pages,
        "exercises": exercises,
    }


def pdf_pages(path):
    try:
        from pypdf import PdfReader
    except ImportError:
        sys.exit("pypdf is required: pip install pypdf")
    reader = PdfReader(str(path))
    return [(page.extract_text() or "") for page in reader.pages]


def update_index(book):
    index_path = ROOT / "ncert" / "ncert-index.json"
    index = json.loads(index_path.read_text(encoding="utf-8"))
    entry = {
        "id": book["id"], "chapter": book["chapter"], "title": book["title"],
        "file": f"ncert-{book['id']}.json", "pdf": book["sourcePdf"],
        "counts": book["counts"],
    }
    chapters = [c for c in index.get("chapters", []) if c["id"] != book["id"]]
    chapters.append(entry)
    chapters.sort(key=lambda c: (c.get("chapter") or 999, c["title"]))
    index["chapters"] = chapters
    index_path.write_text(json.dumps(index, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def catalogue_lookup(pdf_name):
    cat_path = ROOT / "ncert" / "ncert-catalogue.json"
    if not cat_path.exists():
        return None
    cat = json.loads(cat_path.read_text(encoding="utf-8"))
    for ch in cat.get("chapters", []):
        if ch.get("pdfFile") == pdf_name:
            return ch
    return None


def extract_one(pdf_path, meta, update=True):
    pages_text = pdf_pages(pdf_path)
    if meta.get("startPage") is None:
        meta["startPage"] = detect_start_page(pages_text) or 1
    book = convert_pages(pages_text, meta)
    out = ROOT / "ncert" / f"ncert-{book['id']}.json"
    out.write_text(json.dumps(book, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if update:
        update_index(book)
    print(f"{book['id']}: {book['counts']['pages']} pages, "
          f"{book['counts']['sentences']} sentences, "
          f"{book['counts']['sections']} sections, "
          f"{book['counts']['exercises']} exercises -> {out.relative_to(ROOT)}")
    return book


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--pdf", help="single chapter PDF path")
    group.add_argument("--dir", help="folder of keXXnnn.pdf chapter files (batch)")
    ap.add_argument("--slug", help="reader id, e.g. animal-kingdom (single mode)")
    ap.add_argument("--title", help="chapter title (single mode)")
    ap.add_argument("--chapter", type=int, help="chapter number (single mode)")
    ap.add_argument("--book", help='book label, e.g. "NCERT Biology Class XI" (single mode)')
    ap.add_argument("--start-page", type=int, default=None,
                    help="printed page number of the PDF's first page (auto-detected in batch mode)")
    ap.add_argument("--no-index", action="store_true", help="do not update ncert-index.json")
    ap.add_argument("--list-urls", action="store_true", help="print every official chapter PDF URL from the catalogue and exit")
    if argv is None:
        argv = sys.argv[1:]
    if '--list-urls' in argv and '--pdf' not in argv and '--dir' not in argv:
        argv = argv + ['--pdf', '']
    args = ap.parse_args(argv)
    if args.list_urls and not args.pdf:
        cat = json.loads((ROOT / "ncert" / "ncert-catalogue.json").read_text(encoding="utf-8"))
        for ch in cat["chapters"]:
            if ch.get("officialChapterUrl"):
                print(ch["officialChapterUrl"])
        return
    update = not args.no_index
    if args.list_urls:
        cat = json.loads((ROOT / "ncert" / "ncert-catalogue.json").read_text(encoding="utf-8"))
        for ch in cat["chapters"]:
            if ch.get("officialChapterUrl"):
                print(ch["officialChapterUrl"])
        return

    if args.pdf:
        missing = [n for n, v in (("--slug", args.slug), ("--title", args.title),
                                  ("--chapter", args.chapter), ("--book", args.book)) if v is None]
        if missing:
            sys.exit(f"single mode requires: {', '.join(missing)}")
        extract_one(Path(args.pdf), {
            "id": args.slug, "title": args.title, "chapter": args.chapter,
            "book": args.book, "sourcePdf": Path(args.pdf).name,
            "startPage": args.start_page,
        }, update)
    else:
        pdfs = sorted(Path(args.dir).glob("*.pdf"))
        if not pdfs:
            sys.exit(f"no PDFs found in {args.dir}")
        for pdf in pdfs:
            ch = catalogue_lookup(pdf.name)
            if ch:
                meta = {"id": ch["id"], "title": ch["title"], "chapter": ch["chapterNo"],
                        "book": f"NCERT {ch['subject']} Class {'XI' if ch['classLevel'] == 11 else 'XII'}",
                        "sourcePdf": pdf.name, "startPage": args.start_page}
            else:
                m = re.match(r"^(ke[a-z]+\d)(\d\d)$", pdf.stem)
                if not m or m.group(1) not in BOOK_LABELS:
                    print(f"skip {pdf.name}: not in catalogue and filename not keXXnnn pattern")
                    continue
                meta = {"id": pdf.stem, "title": f"Chapter {int(m.group(2))}",
                        "chapter": int(m.group(2)), "book": BOOK_LABELS[m.group(1)],
                        "sourcePdf": pdf.name, "startPage": args.start_page}
            extract_one(pdf, meta, update)
    print("Next: node scripts/generate-ncert-catalogue.mjs")


if __name__ == "__main__":
    main()
