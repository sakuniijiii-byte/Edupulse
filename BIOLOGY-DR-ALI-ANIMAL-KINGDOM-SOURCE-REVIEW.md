# Dr. Ali Volume 1 — Animal Kingdom source review (draft)

**Status: 29 source cells screened; no Animal Kingdom cards published.** Skip the first three Volume 1 chapters already in the app. This review does not modify the existing 722-card Dr. Ali Diversity bank or the existing ALLEN Animal Kingdom banks.

## Source and boundaries

- Published source: [Dr. Ali Objective Biology Volume 1](https://github.com/sakuniijiii-byte/Edupulse/releases/tag/Dr.ali), SHA-256 `f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd`.
- Chapter 4 begins at **PDF page 69 / printed page 68**. Its questions continue through **PDF page 96 / printed page 95**. The printed **Q1–Q275 answer grid** is on **PDF page 97 / printed page 96**. PDF page 98 begins Morphology of Flowering Plants.
- [Source-page render workflow](https://github.com/sakuniijiii-byte/Edupulse/actions/runs/50500200008) passed: it verified the complete PDF SHA-256 before rendering all **29 pages, PDF 69–97**. The JPEGs, page-order manifest, first-29 review JSON and draft 275-cell key transcription are in the ignored `source-pdfs/dr-ali-review/animal-kingdom/` folder. The release notes carry the public Git-blob SHA for the render manifest. The rendered key was visually checked at selected cells; the **entire 275-cell grid is not independently image-verified**.

## First screening: printed Q1–Q29

| Printed source questions | PDF source page(s) | Printed keys | Disposition |
|---|---|---|---|
| Q1–Q9 | 69 (printed 68) | a d c a b d c d a | Eight page/key-checked candidates; **hold Q5** |
| Q10–Q18 | 70, with Q18 continuing onto 71 (printed 69–70) | d b b d b d a d c | Eight page/key-checked candidates; **hold Q16** |
| Q19–Q29 | 71, with Q29's option table continuing onto 72 (printed 70–71) | d b c c d d b d c b b | Ten page/key-checked candidates; **hold Q29** |

**26 candidates + 3 numbered holds = 29 screened source cells.** “Candidate” here means the question location, options and printed key were screened against rendered pages; it is **not** a transcribed or approved Practice card. Question wording, figures and scientific correctness still require question-level review before publication.

### Numbered holds

1. **Q5 (PDF 69; printed key b).** The printed “all are correct” key includes an assertion that Porifera are diploblastic. Sponges do not have true germ layers; another line classifies Porifera among acoelomates. This source/key conflict needs a scientific decision, not an automatic correction.
2. **Q16 (PDF 70; printed key a).** The answer depends on figures A–C and their matching table. Keep held until a source-faithful figure/table image is cropped, paired with the options and visually verified.
3. **Q29 (PDF 71–72; printed key b).** Figures A–D and the matching table are on **different PDF pages**. Preserve both visuals or hold; the answer letter alone cannot represent this question faithfully.

**Future flag: Q272** on PDF 96 concerns viruses/prions rather than the Animal Kingdom topic. Review chapter scope before assigning it to any bank.

## Next steps and release gate

Screen Q30–Q275 page by page, reconcile all printed answer-grid cells against the rendered key, write exact ordered choices and crop any required figures. Track each excluded question by printed number and reason; confirm `published + held = 275` before a full-chapter release. If publishing incremental reviewed batches instead, record the precise reviewed page span and never imply that the remaining chapter is approved. OCR and extracted text are only drafts; never publish a key, diagram or formula solely from them. **No publisher was run, no new bank/index entry was written, and no existing card was changed in this screening.**
