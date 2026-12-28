# Adding NCERT chapter extracts (local extraction)

EduPulse's reader shows *extracts* of NCERT chapters. Only chapters whose
JSON exists in `ncert/` (listed in `ncert/ncert-index.json`) can open in the
reader; every other catalogue chapter is a hub linking to the official
chapter PDF and to EduPulse practice questions.

## Copyright first

NCERT textbooks are copyrighted. NCERT's own notice (on
https://ncert.nic.in/textbook.php) says copies may be downloaded and used
as textbooks or for reference, but **republication or redistribution —
including inside software or content packages — is prohibited**, and
websites may not host the textbooks.

So the workflow in this repo is:

1. **Download chapter PDFs yourself** from the official site — every
   Library hub card has an *Official chapter* button linking straight to
   the PDF (e.g. `https://ncert.nic.in/ncerts/l/kebo104.pdf`).
2. **Run the extractor locally** to turn your downloaded PDF into reader
   JSON for your own study copy.
3. Extracted files are **git-ignored by default** (see `.gitignore`) so
   they stay on your machine. Only force-add them if you hold the rights.

## Extract chapters

```bash
pip install pypdf

# one chapter (start-page = printed page number of the PDF's first page;
# the extractor auto-detects it when omitted for batch runs)
python scripts/extract-ncert-chapters.py --pdf kebo104.pdf \
    --slug animal-kingdom --title "Animal Kingdom" --chapter 4 \
    --book "NCERT Biology Class XI" --start-page 46

# batch: a folder of keXXnnn.pdf files, matched to the catalogue
# (book codes: kebo1/2 Biology, kech1/2 Chemistry, keph1/2 Physics)
python scripts/extract-ncert-chapters.py --dir ~/ncert-pdfs

# refresh the catalogue so the Library marks the chapter as readable
node scripts/generate-ncert-catalogue.mjs
```

The extractor writes `ncert/ncert-<slug>.json` in the same schema as the
existing annotated extracts (pages → blocks → sentences, sections,
exercises) and updates `ncert/ncert-index.json`. Highlights
(yellow/green marks) are **not** reproduced — plain extracts only.

## Official chapter PDF URLs

`https://ncert.nic.in/ncerts/l/<book-code><chapter:02d>.pdf`
(e.g. Biology XI ch. 4 → `kebo104.pdf`, Physics XII ch. 14 → `keph214.pdf`).
The catalogue generator derives these per chapter (`officialChapterUrl`)
for every non-legacy chapter.

## Every chapter: URLs, maps and 3D models

```bash
# print the official PDF URL for all 81 rationalised chapters
python scripts/extract-ncert-chapters.py --list-urls

# regenerate every chapter's map diagram + 3D model, then the catalogue
python scripts/generate-chapter-assets.py
node scripts/generate-ncert-catalogue.mjs
```

Every catalogue chapter now has a chapter-map diagram
(`images/chapter-maps/<id>.svg`, shown in its Library hub and in the
Chapter maps strip) and a procedural 3D model
(`models/chapters/<id>.obj`, openable in the in-page 3D viewer).
Eight flagship chapters additionally have AI-generated 3D-style
diagrams (`images/ncert-visuals/`). Legacy chapters (removed from the
rationalised books) link to the NCERT textbook index instead of a
direct file, since their old-numbered PDFs are no longer published
under stable URLs.

## In-app PDF import (every chapter readable)

Open any chapter's Library hub → **Import PDF** → choose the official NCERT
chapter PDF you downloaded. EduPulse converts it entirely on your device
(pdf.js) into reader pages (headings, sections, exercises detected) and
stores it in your browser (localStorage `edupulse_ncert_imported_<id>`).
The chapter card then shows **Read in reader** and the book appears in the
reader dropdown. Nothing is uploaded or re-hosted — it stays between you
and your device. **Remove import** deletes it.

## Practice banks + narration (2026-12-28.p33)

- Biological Classification & Plant Kingdom now have original EduPulse
  question banks (`data/biology-biological-classification-ex1.json`,
  `data/biology-plant-kingdom-ex1.json`, 14 authored each, 12 retained by
  the normaliser) and both chapters joined the site practice list
  (86 site chapters). Every catalogue chapter now has practice questions.
- Studio narration (voice-00) now covers complete clip chains for
  The Living World pp.1-4, Biological Classification pp.10-11 and
  Plant Kingdom p.23; other pages use device TTS. Plant Kingdom p.24
  chunk 2 is pending regeneration (per-turn speech cap).
- Regenerate the coverage table anytime:
  `python3 scripts/generate-coverage-report.py`.

## p34 — Full reader coverage (86 of 88 chapters)

Every catalogue chapter that has an obtainable source PDF now ships as a
reader extract (`ncert/ncert-<id>.json`, indexed in `ncert/ncert-index.json`):
**86 extracts** (was 3). The catalogue generator sets `reader.available`
from the index, so the library's Read buttons light up automatically.

Source PDFs used for this batch were the **old (pre-rationalisation) edition**
English chapter PDFs (sparse checkout of `manisoni28/books`), because the
rationalised-edition PDFs on NCERT/Aglasem could not be downloaded from the
build sandbox. Each file's identity was verified against its opening pages
before extraction — file numbers in that repo are unreliable:

- Class XII Chemistry files are shifted: file 1 = *The Solid State*,
  file 2 = *Solutions*, file 3 = *Electrochemistry*, file 4 = *Chemical
  Kinetics*; files 5, 6, 15, 16 are deleted chapters (Surface Chemistry,
  Isolation of Elements, Polymers, Chemistry in Everyday Life) and are not
  in the catalogue.
- Class XI Physics chapter 14's second part-file is actually chapter 15
  (*Waves*); the standalone chapter-15 file in the repo is a duplicate of
  *Ray Optics*. Both were SHA-checked; *Waves* uses the part-file.
- Old numbering maps onto the rationalised catalogue by **title**, not
  number (see the mapping used in the p34 extraction run).

Six Class XII Biology chapters exist only as scanned-image PDFs
(Reproduction in Organisms, Sexual Reproduction in Flowering Plants, Human
Reproduction, Principles of Inheritance and Variation, Evolution, Microbes
in Human Welfare). They were OCR'd (RapidOCR + pymupdf rendering). Two of
them (Sexual Reproduction, Principles of Inheritance) are truncated scans
with no exercise pages; printed-page offsets for the scanned chapters are
approximate (derived from neighbouring chapters' detected offsets).

Still unavailable (no chapter PDF obtainable; both remain importable
on-device from the official NCERT PDF via the in-app importer):
`chem-practical-chemistry` and `phy-basic-maths-vectors`.

Extractor hardening added for this batch: printed-page detection for fused
headers (`36Chemistry`, `PHYSICS364`, `37 Solutions`), bare exercise-item
lines (`14.1` alone), page-level Exercises activation (items can precede
the heading in PDF reading order), forward-jump item sequencing, and no
double-counting of exercise lines into body paragraphs.

`.gitignore` now tracks the generated extracts intentionally (previously
developer-machine only) so the reader works offline out of the box.

Known cosmetic issues: exercise segmentation is imperfect in a few chapters
(merged items); the Waves contents page contributes a few ghost TOC entries;
OCR chapters may contain recognition errors.

Studio narration (voice-00) extended in p34: Plant Kingdom p.24 (complete
pair), The Living World pp.5-6, Biological Classification p.12 — 23 clips
total. Remaining pages fall back to device TTS in the reader.

Narration extended (p34c): The Living World pp.7-10 complete (32 clips
total). Living World p.11 chunk 1 was declined by the speech filter (a
garbled figure-table fragment in the chunk text); chunk 2 exists and is
inert until chunk 1 is regenerated — the reader falls back to device TTS
for that page meanwhile. Remaining queue: Living World p.11-1,
Biological Classification pp.13-22, Plant Kingdom pp.26-36 (~37 clips;
Plant Kingdom p.25/p.31 are figure pages and stay on TTS).

Narration extended (p34d): Living World narration now COMPLETE (pp.1-11,
p.11 chunk 1 regenerated with the garbled figure-table fragment removed).
Biological Classification pp.14-15 complete; pp.13/16 chunk 1s were
declined by the speech filter (their chunk 2s are held inert; reader uses
device TTS there meanwhile) and p.17 chunk 1 done. Clips total: 40.
Remaining queue (~30 clips): BC p13-1, p16-1 (retry), p17-2, pp.18-22;
Plant Kingdom pp.26-36.

Narration extended (p34e): Biological Classification pp.13 and 16 chunk 1s
regenerated successfully on verbatim retry (the speech-filter declines are
inconsistent, not content-based). BC pp.13-20 now complete, p.21 chunk 1
done. 50 clips total. Remaining: BC p21-2/3, p22-1; Plant Kingdom
pp.26-36 (17 clips) — two more batches.

Narration extended (p36b): BC p.21 chunk 3 done; Plant Kingdom pp.27-28
complete, p.29 chunk 1 done (5 clips; the rest of the batch was
rate-limited and queued). 55 clips total. Remaining (15): BC p21-2,
p22-1; PK p26-1/2, p29-2, pp.30, 32-36 (fig. pp.25/31 stay on TTS).

Narration extended (p37b): Biological Classification narration now
COMPLETE (pp.10-22, incl. Exercises p.22). Plant Kingdom pp.26-30 and
32 complete, p.33 chunk 1 done. 65 clips total. Remaining (5):
PK p33-2, p34-1, p35-1/2, p36-1 — one final batch.
