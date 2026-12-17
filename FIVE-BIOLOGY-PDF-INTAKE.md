# Five Biology exercise PDFs — intake and chapter release ledger

The request is to review and publish the five newly attached PDFs, splitting Ecology by topic. The user chose **hold** for Ecology's Environmental Issues questions rather than forcing pollution/climate/energy material into an unrelated existing Practice chapter. The inventory below is an **initial snapshot**, not a declaration that every extracted MCQ is approved. The five chapter releases, including the content-split Ecology release and its explicitly held questions, are recorded below.

| PDF in ignored `source-pdfs/` | Pages | Exercise I | II | III | Total | Target |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `Botany  Zoology  Reproductive Health  Exercises  S.pdf` | 12 | 31 | 33 | 27 | 91 | Biology / Reproductive Health |
| `EXERCISE - ECOLOGY  (2).pdf` | 38 | 78 | 125 | 115 | 318 | Split by **question content**; hold Environmental Issues |
| `EXERCISE - MICROBES IN HUMAN WELFARE (1).pdf` | 13 | 46 | 34 | 22 | 102 | Biology / Microbes in Human Welfare |
| `EXERCISE - ORIGIN AND EVOLUTION OF LIFE  (1).pdf` | 28 | 100 | 42 | 113 | 255 | Biology / Evolution |
| `BIOMOLECULES.pdf` | 18 | 62 | 50 | 67 | 179 | **Biology** / Biomolecules, not the existing Chemistry chapter |
| **Total** | **109** | **317** | **284** | **344** | **945** | 15 exercises |

The exact SHA-256 of each ignored source, PDF-page and per-exercise numbered-question inventory, code-prefix frequencies and parsed answer-grid *candidates* are recorded in `data/pdf-five-biology-intake.json`. All 945 printed exercise numbers are contiguous within their own exercises. Four PDFs use 766 distinct printed publisher codes (91 + 318 + 102 + 255); the Biology Biomolecules PDF has no corresponding publisher codes, so its stable IDs must use `(source hash, exercise, printed number)`.

`python` scripts in this checkpoint:

```sh
.venv/bin/python scripts/inventory-new-biology-pdfs.py
.venv/bin/python scripts/draft-five-biology-candidates.py
.venv/bin/python scripts/test-five-biology-intake.py
node scripts/generate-practice-bank-index.mjs --check
```

The draft review queue is `.cache/five-biology-review/candidates.json` (ignored, **not** Practice banks). It has 945 source-page-linked rows and all 15 *text-layer* answer-grid candidates. Only 934 have a provisional four-choice text split. Eleven need manual layout handling (Biology Biomolecules includes an image-only Ribose option). Three Reproductive Health questions (II 18, 24 and 29) continue onto the next PDF page; the draft explicitly appends those continuation choices instead of dropping them. The Biology Biomolecules III answer grid has non-monotone PDF text extraction order and must be checked from the rendered print. At intake time, no key cell had yet been independently read from print and no question or crop had been signed off against the rendered source. Later chapter checkpoints supersede this initial status. A parsed grid, a text-layer split, or a source hash is **not** publication evidence.

**Ecology routing at intake, not final chapter counts:** publisher prefixes suggest 77 Organisms/Populations (OP/DG), 125 Ecosystem (ES), 87 Biodiversity/Conservation (BC/EC), and 29 possible Environmental Issues (EI). Some questions can cross these boundaries; the final chapter must be selected by reading **each question**, not by blindly following its code. Mark actual Environmental Issues questions `hold` and do not silently omit them from the source total. The published Ecology split has 293 questions and 25 explicitly held source IDs; see its checkpoint below.

**Remaining gates:** test the Ecology split on the deployed public domain after a READY/PROMOTED deployment. The separate served-byte and browser checks are not implied by local preview success. An independent human retyping of all 945 stems and ordered alternatives or independent scientific verification of all printed answers is outside these source-ledger claims. The original inventory snapshot recorded **0/945 source-reviewed and no new banks**; it is not automatically rewritten by later publication scripts.

## Microbes in Human Welfare — chapter checkpoint

PDF pp.2–13 were inspected as rendered pages. All 102 numbered rows and 102 publisher codes are aligned, with 408 ordered choice slots. The three printed grids (46 + 34 + 22 cells) were separately transcribed from rendered pages and match text-layer candidates. Two inline-option questions and one nested-reference question were repaired against print. Ten matching/choice tables were cropped from the source, visually compared and assigned to their printed question IDs. Every PDF page's raw glyph stream was compared against its text layer; this is **not** a separate human re-transcription of all 102 stems or a proof of all scientific answers. The source-audit record is `data/pdf-microbes-biology-source-review.json`, and the three local banks are recorded in `data/pdf-microbes-biology-chapter-manifest.json`.

**Local Practice preview:** at 1280×900 and 390×844, all 102 IDs, keys, four choice slots and 10 source table crops rendered/decoded with zero test errors. Selected screenshots of matching tables were inspected at both sizes. The browser audit is ignored scratch at `.cache/five-biology-review/microbes-preview/browser-audit.json`. The chapter is locally published as three banks with 102 questions; **its public production domain is not verified by this local checkpoint**. Reproductive Health and the other chapter releases have separate checkpoints below; the 25 held Ecology source questions are not published.

## Reproductive Health — chapter checkpoint

PDF pp.1–12 were rendered and inspected. Three printed answer grids (31 + 33 + 27 cells) were independently read and compared with text-layer candidates. Page-spanning exercise II Q18/Q24/Q29 were checked with both source pages; II Q22's flattened inline alternatives were repaired. Ten table/diagram question placements use 12 source crops, including the four numbered rows for II Q5 and two real images for III Q16/Q19. A raw-PDF glyph/text check was performed for each page; this is **not** an independent human re-transcription of every stem/choice or proof of the printed scientific answers. The ledger and manifest are `data/pdf-reproductive-biology-source-review.json` and `data/pdf-reproductive-biology-chapter-manifest.json`.

The unpublished overlay passed 91/91 card and 12/12 crop checks at 1280×900 and 390×844; selected screenshots were inspected. Its three banks and crops are now published locally into Biology / Reproductive Health, distinct from other Biology chapters. Local HTTP checked 18 assets byte-for-byte. Production deployment reached READY/PROMOTED; subsequent production byte and render checks on main passed before the Ecology release. This local checkpoint alone did not establish them.

## Origin and Evolution of Life — chapter checkpoint

All 28 pages were rendered and visually inspected, including the three printed answer grids (100 + 42 + 113 = 255 cells). The grid cells were separately transcribed from the rendered pages and agree with the PDF text-layer candidates. Five inline choice-layout exceptions were repaired against print; one squared equation was restored. Four printed table crops preserve their labelled columns and alternatives. PDF raw-glyph streams were compared to the text layer on every page. This is **not** a separate human retyping of every stem/choice or proof of the printed scientific answers. The ledger and manifest are `data/pdf-evolution-biology-source-review.json` and `data/pdf-evolution-biology-chapter-manifest.json`.

The unpublished overlay passed 255/255 cards and 4/4 table crops at 1280×900 and 390×844. Selected cards/crops were visually inspected at both viewports. The three banks and four crops have been published locally to Biology / Evolution; 10 local HTTP assets were byte-compared. Production deployment was READY/PROMOTED and the main byte run `50067861120` and render run `50067866108` passed. Ecology and Biology Biomolecules were outside that earlier chapter-specific release.

## Biology Biomolecules — chapter checkpoint

This is **Biology / Biomolecules (179 questions)**, separate from the existing **Chemistry / Biomolecules (98 questions)**. All 18 PDF pages were rendered and viewed. Three printed answer grids (62 + 50 + 67 cells) were independently read, including the non-monotone printed Exercise III grid, and compared with the text-layer candidates. Two unparsed inline/graphic option layouts were repaired; 33 footer/header suffixes were removed from flattened alternatives. Twenty figure crops preserve chemical structures, matching tables and enzyme graphs, including the four diagram-only Ribose alternatives. Every page's raw glyph stream was checked against its text layer. This is **not** an independent human retyping of every stem and alternative or proof of scientific answers. The source ledger and manifest are `data/pdf-biology-biomolecules-source-review.json` and `data/pdf-biology-biomolecules-chapter-manifest.json`.

The unpublished Biology-only overlay passed 179/179 cards and 20/20 crops at 1280×900 and 390×844. Selected screenshots and all source crops were inspected. Three banks and 20 crops are published locally; 26 assets were byte-compared over local HTTP. Production deployment was READY/PROMOTED; main byte run `50069598753` and render run `50069603614` passed. The 25 held Ecology source questions remain outside every release.

## Ecology — three Biology topics, Environmental Issues held

All 38 PDF pages were rendered and viewed. Independently read printed answer grids (78 + 125 + 115 = **318** cells) match the PDF text-layer candidates; every page's raw glyph sequence and printed publisher-code order were checked. Routing was based on the **question content**, not the publisher prefix: 41 prefix-hint changes were examined, including some explicitly held out-of-scope natural-resource questions. The published split is **81 Organisms and Populations**, **123 Ecosystem**, **89 Biodiversity and Conservation** = **293 questions**. The other **25 source IDs are recorded individually as held**, not discarded. No Environmental Issues chapter was invented or populated. The source routing and chapter ledgers are `data/pdf-ecology-biology-{routing-review,source-review,chapter-manifest}.json`.

Five provisional text/graphic layouts were repaired, including Exercise II Q5's four pie-chart alternatives and Exercise III Q23's missing inline choices, Q61's logistic equation and Q106's food-web answer table. Eighteen source figure/table crops were viewed and attached to their numbered questions. All **293 cards / 18 crops** passed the unpublished three-topic desktop/mobile browser sweep at 1280×900 and 390×844, with zero browser errors. Local HTTP byte-compared 31 assets; banks and crops were then published locally. **Public-domain deployment/byte/render verification is pending.** The source ledgers do not claim a human retyping of every stem and alternative or scientific proof of all printed answers.

The ignored source files are not shipped to GitHub CI. Do not mistake a CI check of the JSON inventory for a fresh source-PDF or visual review. If the ignored files are unavailable in another workspace, request the sources or limit verification to recorded hashes and metadata.
