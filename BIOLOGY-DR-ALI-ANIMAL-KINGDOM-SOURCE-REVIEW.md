# Dr. Ali Volume 1 — Animal Kingdom source review (draft)

**Status: all Q1–Q275 source cells disposed; PDF pp.69–96 reviewed for 208 published cards (including 23 original source-cropped figures), with 67 numbered holds still unresolved.** Two hundred and eight source-checked Practice cards, **67 numbered holds**, no pending screening candidates (`208 + 67 = 275`). Skip the first three Volume 1 chapters already in the app. This Animal Kingdom update does not change the separately reviewed first-three-chapters Diversity bank or the existing ALLEN Animal Kingdom banks.

## Source and boundaries

- Published source: [Dr. Ali Objective Biology Volume 1](https://github.com/sakuniijiii-byte/Edupulse/releases/tag/Dr.ali), SHA-256 `f6726dfe84af352d6aad340e3e56d9c9432938528ecd6455f114846b2e5785bd`.
- Chapter 4 begins at **PDF page 69 / printed page 68**. Its questions continue through **PDF page 96 / printed page 95**. The printed **Q1–Q275 answer grid** is on **PDF page 97 / printed page 96**. PDF page 98 begins Morphology of Flowering Plants.
- [Source-page render workflow](https://github.com/sakuniijiii-byte/Edupulse/actions/runs/50500200008) passed: it verified the complete PDF SHA-256 before rendering all **29 pages, PDF 69–97**. The JPEGs, page-order manifest, numbered review JSON and draft 275-cell key transcription are in the ignored `source-pdfs/dr-ali-review/animal-kingdom/` folder. The release notes carry the public Git-blob SHA for the render manifest. The rendered key was visually checked at selected cells; the **entire 275-cell grid is not independently image-verified**.

## First-pass screening (historical baseline; not the current publication count)

| Printed source cells | PDF question pages | Screened candidates | Numbered holds |
|---|---|---:|---:|
| Q1–Q29 | 69–72 | 26 | Q5, Q16, Q29 |
| Q30–Q74 | 72–75 | 36 | Q39, Q43, Q46, Q57, Q60, Q63, Q66, Q67, Q68 |
| Q75–Q101 | 75–78 | 20 | Q76, Q81, Q83, Q89, Q90, Q92, Q96 |
| Q102–Q117 | 79–81 | 13 | Q103, Q104, Q110 |
| Q118–Q141 | 81–84 | 17 | Q118, Q123, Q129, Q136, Q137, Q138, Q139 |
| Q142–Q161 | 84–86 | 15 | Q143, Q144, Q147, Q156, Q161 |
| Q162–Q188 | 86–88 | 25 | Q173, Q177 |
| Q189–Q213 | 88–90 | 21 | Q203, Q208, Q211, Q212 |
| Q214–Q232 | 91–92 | 14 | Q216, Q217, Q218, Q220, Q221 |
| Q233–Q275 | 93–96 | 34 | Q240, Q253, Q254, Q260, Q261, Q262, Q263, Q264, Q272 |
| **All Q1–Q275 screened** | **69–96** | **221** | **54** |

**At first pass: 221 screening candidates + 54 holds = 275 source cells.** This table records the earlier screening, not a current Practice count. Deep review moved one hundred and eighty-five of those candidates into the local bank and Q2, Q12, Q18, Q23, Q33, Q55, Q59, Q62, Q69, Q75, Q82, Q87, Q88, Q91, Q97, Q101, Q102, Q108, Q109, Q115, Q116, Q132, Q142, Q159, Q183, Q184, Q189, Q195, Q197, Q199, Q210, Q219, Q224, Q228, Q251 and Q268 into new numbered holds: **185 initially published + 90 initially held = 275**. Subsequently the Q57 figure was source-cropped and its original printed key verified: **186 published + 89 held = 275** at that stage; after Q16 and Q68 figure resolution, **188 published + 87 held = 275**; after Q76 and Q81, **190 locally published + 85 held = 275**. All rendered chapter pages were viewed; each published card was checked against its source wording, ordered options and printed key. Held cells are tracked by source number and reason, but not approved for Practice. Production deployment remains unverified.

## Incremental page-69 publication — Q1–Q9 only

The rendered PDF p.69 (printed p.68, SHA-256 `0486255323c98f2d5adf23e8874923352413e883aad514ec81f44bbdd63767eb`) was compared question-by-question with its printed Q1–Q9 answer-key cells on rendered PDF p.97 (SHA-256 `7bd7d2da0e3b0a0c5a5bc6b074e128b5b7bbd71142eacd15686d7bce1ad5c84f`). The exact ordered choices and source wording for **Q1, Q3, Q4, Q6, Q7, Q8 and Q9** are in `data/biology-animal-kingdom-dr-ali-ex1.json`; the audit with individual stem/choice SHA-256 digests and two holds is `review-data/biology-animal-kingdom-dr-ali-q1-9.json`. No figures occur in these seven questions. The Practice local catalog discovers the new bank as the separate Dr. Ali source (`Set E`) in Animal Kingdom; no earlier chapter or ALLEN card was changed. This is a **partial local publication; production deployment is unverified**.

**Q2 is newly held**: printed key `d` (“None of the above”) treats unqualified bilateral symmetry of all molluscs as correct, but gastropods can be secondarily asymmetric after torsion. The already-held Q5 has a Porifera germ-layer conflict. Thus the first nine source cells are **7 published + 2 held**, not nine cards.

## Incremental page-70 publication — Q10–Q18 only

The rendered PDF p.70 (printed p.69, SHA-256 `18b99ea91834ea75985389032deb1ecdfba7d32c72e124f619eb57f7d323e4a3`) and p.71 continuation were compared with the printed Q10–Q18 key cells on PDF p.97. **Q10, Q11, Q13, Q14, Q15 and Q17** are source-checked, image-free cards appended to the *same* Dr. Ali bank, with their exact source order preserved. The tracked audit `review-data/biology-animal-kingdom-dr-ali-q10-18.json` pins their text and options, the two source page renders and the printed-key render. **Q12 and Q18 were newly held** after deeper review; Q16 remained held for its labeled sponge figures at the time of this batch (resolved below). The nine source cells were **6 published + 3 held** at that stage. Production deployment of this second batch is unverified.

## Incremental page-71 publication — Q19–Q28 only

The rendered PDF p.71 (printed p.70, SHA-256 `dcf927560bbaa3eabab7ae2374e8f5320596baf84624696f1b36869803413429`) and its printed key cells on PDF p.97 were checked question-by-question. The image-free **Q19–Q22 and Q24–Q28** were appended to the same Dr. Ali bank with their exact ordered alternatives. The text, choices, source render and key render are pinned in `review-data/biology-animal-kingdom-dr-ali-q19-28.json`. **Q23 is newly held**: the printed key `d` selects Obelia alone for metagenesis, although Aurelia also alternates polyp and medusa stages. The ten cells are **9 published + 1 held**. Q29's cross-page figure remains held. Production deployment of this third batch is unverified.

## Incremental page-72 publication — Q30–Q38 only

The rendered PDF p.72 (printed p.71, SHA-256 `2cc4d7fb41d01e2af7ead44ffdc1e7a12868283d9a1f9db44aa7d4279776ecdb`) and the printed Q30–Q38 key cells on PDF p.97 were checked individually. **Q30–Q32 and Q34–Q38** are eight image-free, source-ordered cards added to the same Dr. Ali bank; their exact text and options are pinned by `review-data/biology-animal-kingdom-dr-ali-q30-38.json`. **Q33 is newly held**: the printed “all” key treats the multiple larval stages of parasitic flatworms as though they applied without qualification to all flatworms, including free-living planarians. The nine cells are **8 published + 1 held**. Q29 and Q39 remain image-dependent holds. Production deployment of this fourth batch is unverified.

## Incremental pages-73–74 publication — Q40–Q51 only

The rendered PDF pp.73–74 (printed pp.72–73; SHA-256 `d5ded622f451d85851520cf7d329734d9bd8aec3f94c7c40a84e0f0cac431309` / `080b8508c3c4686f14f6f8ba81a9c79f232d73e4f5a2142fe8795d5fe7b1f0eb`) and the printed Q40–Q51 grid cells on PDF p.97 were compared in order. **Q40–Q42, Q44–Q45 and Q47–Q51** are ten source-checked, image-free cards appended to the same Dr. Ali bank. Q51's options (c) and (d) continue onto PDF p.74; both pages are pinned in `review-data/biology-animal-kingdom-dr-ali-q40-51.json` together with individual stem/choice digests. Q43 (source typo) and Q46 (two synonymous figure-matching answers) remain held; the twelve cells are **10 published + 2 held**. Q39 is separately held for its split-page figure. Production deployment of this fifth batch is unverified.

## Incremental page-74 publication — Q52–Q63 only

The rendered PDF p.74 (printed p.73, SHA-256 `080b8508c3c4686f14f6f8ba81a9c79f232d73e4f5a2142fe8795d5fe7b1f0eb`) and Q52–Q63 printed-key cells on PDF p.97 were checked. **Q52–Q54, Q56, Q58 and Q61** are six text-only, source-ordered cards added to the same bank; the source page, key page and individual question/choice digests are pinned in `review-data/biology-animal-kingdom-dr-ali-q52-63.json`. Three new holds arose: Q55 (arthropod excretion varies by group), Q59 (not all molluscs have a radula), and Q62 (not all molluscs bear mantle-cavity gills). The earlier Q57, Q60 and Q63 holds remained at the time of this historical batch. Thus **6 published + 6 held = 12 source cells** at that point. Q64–Q275 remain unpublished by this batch. Production deployment is unverified.

## Figure-hold resolution — Q57 only (after Q1–Q275 disposition)

The original PDF p.74 Balanoglossus diagram was cropped without redrawing into `images/animal-kingdom-dr-ali-ex1-q57.png` (SHA-256 `1fc26d9f242a7ab86a93e93d480b65398dc8a0e612eb706093066bc93d945b25`). The diagram, source stem and four ordered identification/phylum choices were checked against the rendered page; PDF p.97 keys **Q57 (a): Balanoglossus, Hemichordata**. The page renders and exact crop coordinates, card/choice digests and image digest are pinned in `review-data/biology-animal-kingdom-dr-ali-q57-figure-resolution.json`. The historical six-card Q52–Q63 batch audit remains unchanged; Q57 is a separate supplemental publication. **At this stage: 186 published + 89 held = 275**, not a 275-card release. The other figure and scientific holds remain unresolved; production deployment is unverified.

## Further figure-hold resolutions — Q16 and Q68 only

Two additional figure-dependent holds have been resolved from the original rendered PDF pages and the printed key on PDF p.97:

- **Q16 (PDF p.70; key a):** the source crop `images/animal-kingdom-dr-ali-ex1-q16.png` (SHA-256 `1492c6894d0df0e592f38ca4aeea73cd719269d96b131669db7e52565613cec9`) includes all three labeled sponge drawings **and the original four-row A/B/C answer table**. Option (a) matches A Sycon, B Euspongia, C Spongilla. The printed misspelling “Spngilla” in option (c) is retained in the ordered choices, not silently repaired. The supplemental source/key and image audit is `review-data/biology-animal-kingdom-dr-ali-q16-figure-resolution.json`.
- **Q68 (PDF p.75; key c):** the source crop `images/animal-kingdom-dr-ali-ex1-q68.png` (SHA-256 `c77c96438fffe645f98f99c0857e434f5f5bf0830b122b61e5774269cabb0e27`) retains labeled figures A Octopus, B Asterias and C Ophiura. The four ordered alternatives and figure/key fingerprints are pinned in `review-data/biology-animal-kingdom-dr-ali-q68-figure-resolution.json`.

These are supplemental releases; the Q10–Q18 and Q64–Q74 historical batch digests and hold records remain unchanged. **At this stage: 188 published + 87 held = 275**, not a full 275-card release. Other holds are still unapproved; production deployment remains unverified.

## Further figure-hold resolutions — Q76 and Q81 only

The rendered PDF p.76 (printed p.75) and Q76/Q81 cells of the printed key on PDF p.97 were checked together with the original labeled figures and four source-ordered options for each card.

- **Q76 (key b):** A points to the dorsal nerve cord, B to the notochord, C to the pharyngeal gill slits and D to the post-anal part. The intact A–D anatomy crop `images/animal-kingdom-dr-ali-ex1-q76.png` has SHA-256 `4d8d9f1f4da859f7237c5a0478e0a1c78a7d6b9802168b0181ec6f3edc449fb9`; source/key page hashes, exact coordinates and ordered-option digests are in `review-data/biology-animal-kingdom-dr-ali-q76-figure-resolution.json`.
- **Q81 (key a):** the source figure and genus captions identify A *Petromyzon* as Cyclostomata, B *Scoliodon* and C *Pristis* as Chondrichthyes. The crop `images/animal-kingdom-dr-ali-ex1-q81.png` has SHA-256 `42f1d4d21a0e725bd0546f742deb6ca537e9f58359948343e133a2d3ce8660b5`; the full captions, source stem and three drawings remain together. Its exact ordered alternatives, page/key hashes and crop coordinates are pinned in `review-data/biology-animal-kingdom-dr-ali-q81-figure-resolution.json`.

The earlier Q75–Q88 batch remains historically unchanged; these are separate, later resolutions. **At that stage: 190 published + 85 held = 275**. Cross-page Q29 and Q39 were resolved later (below); production deployment is unverified.

## Cross-page figure-hold resolutions — Q29 and Q39

PDF p.71 Q29 figures A–D (A *Aurelia*, B *Adamsia*, C cnidoblast, D *Pleurobrachia*) and the complete ordered matching table on p.72 support printed **b**. PDF p.72 Q39 figures A–F (tapeworm, liver fluke, curved-tailed male roundworm, female roundworm, *Nereis*, *Hirudinaria*) and the p.73 matching options support printed **d**. Crops `images/animal-kingdom-dr-ali-ex1-q29.png` and `images/animal-kingdom-dr-ali-ex1-q39.png` preserve the labeled figures without AI redrawing; the ordered table choices are rendered as text. Supplemental figure-resolution ledgers pin both PDF page hashes, the p.97 printed key, crop coordinates, exact stem and ordered choices, and card/figure digests. The original batch ledgers remain historical. **At that stage: 192 scored + 83 held = 275; Q89/Q90 were resolved later.**

## Source figure-hold resolutions — Q89 and Q90

On PDF p.77 the two labeled Q89 images identify A as *Hippocampus* and B as *Catla*, both bony fishes; the printed p.97 key is **a**. The Q90 A–D flowchart splits jawless Agnatha/Cyclostomata from jawed fin-bearing Pisces and limb-bearing Tetrapods, matching the original option **a** in the source textbook classification. The source images are cropped intact into `images/animal-kingdom-dr-ali-ex1-q89.png` and `images/animal-kingdom-dr-ali-ex1-q90.png`, while all four answer choices for each are preserved in printed order as text. Separate resolution ledgers pin source/key hashes, crop bounds, image and exact card/choice digests. Historical Q89–Q101 records remain unchanged. **At that stage: 194 scored + 81 held = 275; Q103/Q110/Q118 were resolved later.**

## Further labeled-figure resolutions — Q103, Q110 and Q118

PDF p.79 Q103 shows A salamander (*Salamandra*, Amphibia), B turtle (*Chelone*, Reptilia), C chameleon (Reptilia): printed **a**. PDF p.80 Q110 shows A vulture (*Neophron*, Aves), B ostrich (*Struthio*, Aves), C platypus (*Ornithorhynchus*, Mammalia): printed **a**. PDF p.81 Q118 shows A parrot (*Psittacula*), B peacock (*Pavo*): printed **a**. The original labeled figures are retained in three source-cropped PNGs; each source-ordered alternative remains text, with exact source/key hashes and card/figure digests in separate resolution ledgers. Historical batch ledgers are unchanged. **At that stage: 197 scored + 78 held = 275; Q129 and Q136–Q139 were resolved later.**

## Cross-page mammal and body-plan figure resolutions — Q129 and Q136–Q139

Source PDF p.81 shows Q129 A bat, B whale and C kangaroo; the options continue on p.82 and printed **a** pairs *Pteropus*, *Balaenoptera* and *Macropus*. PDF p.82 Q136 labels true coelom, pseudocoelom and acoelom, supporting the printed annelid/aschelminth/flatworm **a**. On PDF p.83 Q137 labels the two germ layers plus mesoglea in A and the additional mesoderm in B (printed **a**); Q138 has radial Hydra A and bilateral crab B (printed **b**); Q139 has a parenchyma-filled acoelomate body section identifying flatworm *Planaria* (printed **c**). All five original figures are cropped directly from SHA-verified page renders, with printed-key p.97, ordered alternatives, figure bytes and exact card digests pinned in supplemental resolution ledgers. The historical batch ledgers remain unchanged. **At that stage: 202 scored + 73 held = 275; Q144/Q203/Q208/Q218 were resolved later.**

## Further classification and cnidarian/fish diagram resolutions — Q144, Q203, Q208 and Q218

PDF p.84 Q144's complete animal-phyla flowchart yields printed **a** (Cnidaria, Platyhelminthes, Aschelminthes, Arthropoda, Annelida, Echinodermata, Chordata). PDF p.89 Q203's transverse section depicts a roundworm pseudocoelom (**a**). Q208's source medusa A and polyp B are on p.89 and its four alternatives continue onto p.90; the polyp buds medusae asexually and the medusa gives rise to the polyp stage sexually (**d**). PDF p.91 Q218 depicts a bony fish for the externally fertilised, oviparous choice (**c**). Original diagrams, printed key p.97, both pages at Q208's turn, all alternatives and hashes are pinned in four supplemental resolution ledgers. **Q211 and Q212 remain unscored:** their diagrams alone do not resolve the leech circulatory-system or unqualified starfish-dioecy claims. Historical batch ledgers are unchanged. **At that stage: 206 scored + 69 held = 275; Q220/Q221 were resolved later.**

## Cross-page organ table and phylogeny diagram resolutions — Q220–Q221; Q264 recheck

PDF p.91 Q220's A–E organ/phylum/function table and its first option continue with the other three alternatives on p.92; the original printed **a** uniquely maps parapodia/swimming, comb plates/locomotion, radula/rasping, Malpighian tubules/excretion and cnidoblasts/defense. PDF p.92 Q221's tissue-grade, radial, acoelomate flowchart points to Ctenophora among its printed options (**d**). Both crops are taken directly from SHA-verified source pages, with original ordered alternatives, printed p.97 key, figure and card hashes in supplemental resolution ledgers. **Q264 remains held:** reinspection of PDF p.95 found a scorpion rather than the historically recorded Hippocampus. Both a genital operculum (printed a) and a venom sting at the tail (d) fit that unqualified “which is true” stem. `review-data/biology-animal-kingdom-dr-ali-q264-hold-recheck.json` pins the corrected interpretation without silently changing the historical batch record. **Current disposition: 208 scored + 67 held = 275.** Production remains unverified.

## Incremental page-75 publication — Q64–Q74 only

The rendered PDF p.75 (printed p.74, SHA-256 `6dde0e696a2f5aaae41fc89c9aeb9cca5f4debe402785bd15963f90bd4e90466`) and Q64–Q74 printed-key cells on PDF p.97 were compared individually. **Q64–Q65 and Q70–Q74** are seven source-ordered, image-free cards added to the same bank, with ordered choice and stem digests in `review-data/biology-animal-kingdom-dr-ali-q64-74.json`. **Q69 is newly held:** the printed “none” answer treats Antedon (“Sea lily”) as a sound genus/common-name pairing, but Antedon is generally termed a feather star rather than a stalked sea lily. Q66 (Myxine as false fish), Q67 (unqualified mollusc traits) and Q68 (three illustrations) remained held in this historical batch; Q68 was later resolved above. At this stage **7 published + 4 held = 11 source cells**; Q75–Q275 are unapproved. Production deployment is unverified.

## Incremental pages-75–77 publication — Q75–Q88 only

Q75 begins on rendered PDF p.75 and finishes on p.76; Q86 options continue from p.76 onto p.77. All three rendered pages were checked alongside the **Q75–Q88 printed key cells** on PDF p.97. **Q77–Q80 and Q84–Q86** are seven source-ordered, text-only cards added to the Dr. Ali bank, with exact question/choice digests and page hashes pinned in `review-data/biology-animal-kingdom-dr-ali-q75-88.json`. Four new holds arose: Q75 (echinoderm anus not universal), Q82 (chordates can possess external skeletal elements), Q87 (lancelets lack a distinct ventral heart), and Q88 (vertebral-column replacement is not universal to all chordates). Q76, Q81 and Q83 remained held at the time of this batch (Q76 and Q81 were resolved above). The fourteen cells were **7 published + 7 held** at that stage; Q89–Q275 remain unapproved. Production deployment is unverified.

## Incremental page-78 publication — Q89–Q101 only

Q89–Q90 figures begin on PDF p.77; Q91–Q101 occupy rendered PDF p.78 (printed p.77, SHA-256 `60e63a6efce400400eea9e9cb5638f1b4968f65d1ca372f3d078797c331b044c`). The Q89–Q101 printed-key cells on PDF p.97 were compared individually. **Q93–Q95 and Q98–Q100** are six source-ordered, text-only cards added to the same bank. The stem/ordered-choice digests and source/key page hashes are in `review-data/biology-animal-kingdom-dr-ali-q89-101.json`. Three new holds: Q91 generalizes cyclostome habitat as exclusively marine, Q97 assigns direct development to all bony fish, and Q101 presumes a swim bladder for all bony fish. Q89–Q90 (figures), Q92 (universal ectoparasitism) and Q96 (hagfish migration) remain held. The thirteen cells are **6 published + 7 held**; Q102–Q275 remain unapproved. Production deployment is unverified.

## Incremental pages-79–81 publication — Q102–Q117 only

The rendered PDF pp.79–81 (printed pp.78–80) and the Q102–Q117 printed-key cells on PDF p.97 were checked individually. **Q105–Q107, Q111–Q114 and Q117** are eight source-ordered, image-free cards added to the same bank. Q117's four matching choices continue from PDF p.80 to p.81; both pages and the ordered-option digests are pinned in `review-data/biology-animal-kingdom-dr-ali-q102-117.json`. Five new holds arose: Q102 (dioecy exceptions in bony fish), Q108 (non-universal tympanum), Q109 (non-universal amphibian eyelids/respiratory routes), Q115 (crocodilian heart exception), and Q116 (“poisonous” for venomous snakes). Q103, Q104 and Q110 remain held. The sixteen cells are **8 published + 8 held**; Q118–Q275 remain unapproved. Production deployment is unverified.

## Incremental page-81 publication — Q118–Q128 only

The rendered PDF p.81 (printed p.80, SHA-256 `2b7d90b8b96081394e0be2b1d3626ac21176f41f8993cd5f55a639d5f31b0ae3`) and Q118–Q128 printed-key cells on PDF p.97 were checked individually. **Q119–Q122 and Q124–Q128** are nine source-ordered, image-free cards appended to the Dr. Ali bank. Ordered-choice digests and page hashes are pinned in `review-data/biology-animal-kingdom-dr-ali-q118-128.json`. Figure-dependent Q118 and ambiguous Q123 remain held; no new holds arose. The eleven cells are **9 published + 2 held**; Q129–Q275 remain unapproved. Production deployment is unverified.

## Incremental page-82 publication — Q129–Q135 only

The rendered PDF p.82 (printed p.81) and Q129–Q135 printed-key cells on PDF p.97 were checked individually; p.81 is also pinned because Q129's illustrations occur there. **Q130–Q131 and Q133–Q135** are five source-ordered, text-only cards appended to the Dr. Ali bank, with stem/choice digests recorded in `review-data/biology-animal-kingdom-dr-ali-q129-135.json`. Q129 remains held for its cross-page figures, and **Q132 is newly held** because heterodont/thecodont teeth are not universal to all mammals. The seven cells are **5 published + 2 held**; Q136–Q275 remain unapproved. Production deployment is unverified.

## Incremental pages-83–84 publication — Q136–Q142 only

The rendered PDF pp.82–84 and the Q136–Q142 printed-key cells on PDF p.97 were compared individually. **Q140 and Q141** are two source-ordered, image-free cards; Q141's four choices continue onto p.84. Their ordered-choice digests and page hashes are pinned in `review-data/biology-animal-kingdom-dr-ali-q136-142.json`. Q136–Q139 remain figure-dependent holds. **Q142 is a new hold:** “tigris” alone is a specific epithet, not the complete binomial species name *Panthera tigris*, despite the printed key selecting that taxonomic match. The seven cells are **2 published + 5 held**; Q143–Q275 remain unapproved. Production deployment is unverified.

## Incremental pages-84–86 publication — Q143–Q161 only

The rendered PDF pp.84–86 and Q143–Q161 printed-key cells on PDF p.97 were compared individually. **Q145–Q146, Q148–Q155, Q157–Q158 and Q160** are thirteen source-ordered, image-free cards added to the Dr. Ali bank, with ordered-choice digests and source/key render fingerprints in `review-data/biology-animal-kingdom-dr-ali-q143-161.json`. Figure/answer conflicts Q143, Q144, Q147, Q156 and Q161 remain held. **Q159 is newly held:** the keyed A+B answer says nematodes are dioecious without qualification, although hermaphroditic nematodes exist. The nineteen cells are **13 published + 6 held**; Q162–Q275 remain unapproved. Production deployment is unverified.

## Incremental page-86 publication — Q162–Q172 only

The rendered PDF p.86 (printed p.85, SHA-256 `3e8182b36d6df57c8d733a0d2643bde3e3273c60657d7e4497368ec72e170c25`) and Q162–Q172 printed-key cells on PDF p.97 were compared individually. All **eleven source-ordered, image-free cells Q162–Q172** were added to the same Dr. Ali bank; no holds arose in this span. Their ordered-choice digests and render hashes are pinned in `review-data/biology-animal-kingdom-dr-ali-q162-172.json`. Q173–Q275 remain unapproved; production deployment is unverified.

## Incremental pages-86–88 publication — Q173–Q188 only

The rendered PDF pp.86–88 and Q173–Q188 printed-key cells on PDF p.97 were checked individually. **Q174–Q176, Q178–Q182 and Q185–Q188** are twelve source-ordered cards added to the same Dr. Ali bank; Q178 and Q188 continue onto the next PDF page. Their text, ordered-choice digests and render hashes are pinned in `review-data/biology-animal-kingdom-dr-ali-q173-188.json`. Q173 (lamprey labeled “not a fish”) and Q177 (all cyclostomes as spawning migrants) remain held. Two new holds arose: Q183 (more than one inaccurate class description) and Q184 (unqualified Osteichthyes body form). The sixteen cells are **12 published + 4 held**; Q189–Q275 remain unapproved. Production deployment is unverified.

## Incremental pages-88–89 publication — Q189–Q202 only

The rendered PDF pp.88–89 and Q189–Q202 printed-key cells on PDF p.97 were checked individually. **Q190–Q194, Q196, Q198 and Q200–Q202** are ten image-free, source-ordered cards added to the Dr. Ali bank; `review-data/biology-animal-kingdom-dr-ali-q189-202.json` pins stems, ordered options and render hashes. Four additional cells were held: Q189 (all bony fish gill anatomy asserted without exceptions), Q195 (printed sexual-only Porifera key contradicts asexual reproduction), Q197 (printed Insecta key selects centipedes and spiders instead of actual insects), and Q199 (printed Arthropoda key selects a flying fish, not the silverfish insect). The fourteen cells are **10 published + 4 held**; Q203–Q275 remain unapproved. Production deployment is unverified.

## Incremental pages-89–90 publication — Q203–Q213 only

The rendered PDF pp.89–90 and Q203–Q213 printed-key cells on PDF p.97 were compared individually. **Q204–Q207, Q209 and Q213** are six image-free, source-ordered cards added to the Dr. Ali bank. Q206's printed sexual-only Ctenophora answer contrasts with the conflicting printed Q195 Porifera key, which remains held. Stem/choice digests and page hashes are pinned in `review-data/biology-animal-kingdom-dr-ali-q203-213.json`. Figure-dependent Q203, Q208, Q211 and Q212 remain held; **Q210 is newly held** because the printed “all organ-system-level animals have tube-within-tube plan” assertion has exceptions and the alternatives do not provide a clear true answer. The eleven cells are **6 published + 5 held**; Q214–Q275 remain unapproved. Production deployment is unverified.

## Incremental pages-91–92 publication — Q214–Q232 only

The rendered PDF pp.91–92 and Q214–Q232 printed-key cells on PDF p.97 were checked individually. **Q214–Q215, Q222–Q223, Q225–Q227 and Q229–Q232** are eleven source-ordered, image-free cards added to the Dr. Ali bank, with stem/choice digests and render fingerprints in `review-data/biology-animal-kingdom-dr-ali-q214-232.json`. Five previous holds Q216–Q218 and Q220–Q221 remain figure/scientific disputes. Three new holds arose: Q219 generalizes echinoderm dioecy, Q224 has multiple non-universal mammal traits in a single-answer stem, and Q228 claims a Chondrichthyes trait set has no exceptions. The nineteen cells are **11 published + 8 held**; Q233–Q275 remain unapproved. Production deployment is unverified.

## Incremental page-93 publication — Q233–Q245 only

The rendered PDF p.93 and Q233–Q245 printed-key cells on PDF p.97 were checked individually. **Q233–Q239 and Q241–Q245** are twelve source-ordered, image-free cards added to the Dr. Ali bank, with exact ordered-choice digests and source/key fingerprints in `review-data/biology-animal-kingdom-dr-ali-q233-245.json`. Q240 remains held for its questionable 180-degree shark-jaw assertion. The thirteen cells are **12 published + 1 held**; Q246–Q275 remain unapproved. Production deployment is unverified.

## Incremental page-94 publication — Q246–Q258 only

The rendered PDF p.94 and Q246–Q258 printed-key cells on PDF p.97 were checked individually. **Q246–Q250, Q252 and Q255–Q258** are ten source-ordered, image-free cards added to the Dr. Ali bank. Their stem/ordered-choice digests and page hashes are pinned in `review-data/biology-animal-kingdom-dr-ali-q246-258.json`; the unusual source choice “Ferus” in Q250 is preserved rather than silently repaired. Q253–Q254 remain held. **Q251 is newly held** because its generic poriferan stem places choanocytes in the spongocoel despite syconoid/leuconoid canal variations. The thirteen cells are **10 published + 3 held**; Q259–Q275 remain unapproved. Production deployment is unverified.

## Final pages-95–96 source disposition — Q259–Q275 only

The rendered PDF pp.95–96 and Q259–Q275 printed-key cells on PDF p.97 were checked individually. **Q259, Q265–Q267, Q269–Q271 and Q273–Q275** are ten source-ordered, image-free cards added to the Dr. Ali bank; their stem/choice digests and page hashes are pinned in `review-data/biology-animal-kingdom-dr-ali-q259-275.json`. Q260–Q264 and Q272 retain their previous holds for duplicated option labels, conflicting answers, required figures or off-topic content. **Q268 is newly held**: the only keyed correct table row prints “Planara” rather than *Planaria*, so it cannot be silently normalized for a source-faithful card. The seventeen cells are **10 published + 7 held**. This completed the initial disposition of all 275 source numbers, **not** approval of the then-held 90 or verification of production deployment. Q57 was subsequently resolved as documented above.

### Numbered holds in the screened range

| Source question | Why it cannot be published as-is |
|---|---|
| Q2 (PDF 69; key d; **new deep-review hold**) | Printed “none false” key assumes unqualified bilateral symmetry for molluscs, while gastropods may be secondarily asymmetric. Do not silently edit the option. |
| Q5 (PDF 69; key b) | Printed “all are correct” includes Porifera as diploblastic, despite sponges lacking true germ layers; scientific/source conflict. |
| Q12 (PDF 70; key b; **new deep-review hold**) | Unqualified claim that choanocytes line both spongocoel and canals ignores different asconoid, syconoid and leuconoid canal structures. |
| Q18 (PDF 70–71; key c; **new deep-review hold**) | Hypostome (a) is not a universal cnidarian structure; “cellular level” (c) is also wrong. A single-answer “not characteristic” stem is ambiguous. |
| Q23 (PDF 71; key d; **new deep-review hold**) | Obelia and Aurelia both have polyp/medusa alternation; a single-answer metagenesis key selecting only Obelia is questionable. |
| Q33 (PDF 72; key d; **new deep-review hold**) | The “all” key includes many larval stages as a general flatworm trait, although free-living planarians do not typically have parasitic larval stages. |
| Q43 (PDF 73; key d) | Choice (a) actually prints “closed circular system,” not *circulatory* system; do not silently correct a choice in an “all” answer. |
| Q46 (PDF 73; key a) | In the figure-matching choices, (a) calls D “Pila” and (c) calls the same animal “Snail”; both are substantively correct. |
| Q55 (PDF 74; key c; **new deep-review hold**) | Arthropod excretion is not universally via Malpighian tubules: crustaceans and other groups have different excretory organs. |
| Q59 (PDF 74; key d; **new deep-review hold**) | A radula is not universal in molluscs; bivalves lack one. Unqualified mouth/radula stem needs review. |
| Q60 (PDF 74; key d) | “All of the above” includes molluscs being shelled without exceptions; some molluscs lack an external shell. |
| Q62 (PDF 74; key a; **new deep-review hold**) | A mantle cavity may become a lung in terrestrial gastropods; gills are not universal. |
| Q63 (PDF 74; key c) | The first **two** source options are both printed as “(b)”; the third is “(c).” Preserve the ordered choices and decide how to represent the duplicated labels. |
| Q66 (PDF 75; key d) | “All” false fish includes Myxine/hagfish, conventionally a jawless fish; needs scientific adjudication. |
| Q67 (PDF 75; key d) | “None” of the generalized mollusc statements is false, despite exceptions to indirect development and head tentacles; adjudicate. |
| Q69 (PDF 75; key d; **new deep-review hold**) | Option (b) identifies Antedon as a “Sea lily,” while Antedon is generally called a feather star; printed “none wrong” needs common-name adjudication. |
| Q75 (PDF 75–76; key c; **new deep-review hold**) | The echinoderm characteristic list includes a dorsal anus as a general trait, but ophiuroids/brittle stars lack an anus. |
| Q82 (PDF 76; key d; **new deep-review hold**) | “Not found in Chordata” keys an external skeleton, though some chordates have external/dermal skeletal elements such as scales. |
| Q83 (PDF 76; key d) | The “all members of Chordata” wording may make “endoskeleton” problematic in addition to “Vertebrate.” |
| Q87 (PDF 77; key d; **new deep-review hold**) | “All” includes a ventral heart as a trait of all chordates, but lancelets lack a distinct heart. |
| Q88 (PDF 77; key a; **new deep-review hold**) | “All are correct” includes unqualified replacement of the notochord by a vertebral column, which is specific to vertebrates. |
| Q91 (PDF 78; key c; **new deep-review hold**) | “All rows correct” includes cyclostomes as categorically marine, despite freshwater lampreys; habitat and sucking-mouth generalizations need adjudication. |
| Q92 (PDF 78; key d) | “All living Cyclostomata are ectoparasites” is questionable for scavenging hagfishes. |
| Q97 (PDF 78; key b; **new deep-review hold**) | The matching key groups direct development with all bony fish, despite larval phases in many teleosts. |
| Q96 (PDF 78; key c) | The stem says both Petromyzon and Myxine migrate from marine to freshwater for spawning; that is not true for hagfish. |
| Q101 (PDF 78; key d; **new deep-review hold**) | Buoyancy via swim bladder is not universal to all bony fish; the unqualified wording needs review. |
| Q102 (PDF 79; key d; **new deep-review hold**) | “Both cartilaginous and bony fishes are dioecious” has hermaphroditic bony-fish exceptions, so more than one choice can be false. |
| Q104 (PDF 79; key d) | Choice (a) calls amphibian skin “without scales,” but caecilians can have dermal scales; the single-answer “not characteristic” question needs adjudication. |
| Q108 (PDF 79; key b; **new deep-review hold**) | A tympanum is not shared by all amphibians and reptiles; snakes lack a typical external tympanum. |
| Q109 (PDF 79; key c; **new deep-review hold**) | “Only III is wrong” assumes all amphibians have eyelids and the listed respiratory modes; caecilian anatomy and life histories complicate that generalization. |
| Q115 (PDF 80; key a; **new deep-review hold**) | The reptile characteristic list says three-chambered heart without the four-chambered crocodilian exception. |
| Q116 (PDF 80; key d; **new deep-review hold**) | Cobra, krait and viper are venomous, not “poisonous” in the stem’s biological terminology. |
| Q123 (PDF 81; key a) | “In which group are animals more alike?” compares broad classes without defining a similarity criterion; key selects birds. |
| Q132 (PDF 82; key b; **new deep-review hold**) | The combined mammal trait list treats heterodont/thecodont teeth as universal, despite toothless adult monotremes and other mammalian exceptions. |
| Q142 (PDF 84; key a; **new deep-review hold**) | “tiger–tigris, species” uses only the specific epithet, not the full binomial *Panthera tigris*; the other taxonomic-rank choices also conflict. |
| Q143 (PDF 84; key b) | The selected Salamandra row claims a tympanum and external fertilization; both are questionable for salamanders, while the other rows also appear false. |
| Q147 (PDF 84–85; key d) | Both “all triploblastic” and “all eukaryote” appear correct for the specified phyla; printed “none” key conflicts. |
| Q156 (PDF 85; key c) | Aurelia as well as Obelia may exhibit polyp/medusa alternation; adjudicate single-answer metagenesis wording. |
| Q159 (PDF 85; key a; **new deep-review hold**) | “They are dioecious” is not universal for nematodes: hermaphroditic free-living species exist, so the keyed A+B generalization needs review. |
| Q161 (PDF 86; key a) | Key places the mesodermal notochord **dorsal** to the nerve cord, while it is ventral to the dorsal hollow nerve cord (source choice c). |
| Q173 (PDF 86; key c) | Calls lamprey “not a fish” because it lacks scales; lampreys are jawless fish and scale absence does not exclude a fish. |
| Q177 (PDF 86; key c) | Treats cyclostomes as uniformly marine-to-freshwater spawning migrants; hagfishes are an exception (compare Q96). |
| Q183 (PDF 87; key a; **new deep-review hold**) | The keyed cyclostome/scales row is incorrect, but other rows also make non-universal claims about bony-fish scale types, reptile tympana and pneumatic bird bones. |
| Q184 (PDF 87; key b; **new deep-review hold**) | The keyed III and IV are not general Osteichthyes traits, but I also assumes every bony fish is streamlined with a terminal mouth; adjudicate multiple exceptions. |
| Q189 (PDF 88; key b; **new deep-review hold**) | “No single exception” includes all bony fish having four gill pairs and an operculum on each side; gill anatomy varies in some bony-fish lineages. |
| Q195 (PDF 88; key c; **new deep-review hold**) | Porifera also reproduce asexually; Ctenophora is the usual exclusively sexual choice, conflicting with the printed key. |
| Q197 (PDF 88; key b; **new deep-review hold**) | Centipede, millipede, spider and scorpion are not Insecta; the house fly/butterfly/tsetsefly/silverfish group is. Printed key conflicts. |
| Q199 (PDF 88–89; key d; **new deep-review hold**) | Flying fish is Chordata, not Arthropoda; silverfish (source choice b) is the insect arthropod. |
| Q210 (PDF 90; key a; **new deep-review hold**) | “All organ-system-level animals have tube-within-tube plan” is not universal (e.g. brittle stars lack an anus); other listed statements also appear false. |
| Q211 (PDF 90; key d) | The leech figure is essential; moreover, whether a reduced leech circulatory system supports the unqualified “closed circulatory” statement (iv) needs biological adjudication before counting three as keyed. |
| Q212 (PDF 90; key d) | The four source drawings identify a fluke, Nereis, Pila and a starfish, but keyed (d) treats the unlabeled starfish as dioecious without a species restriction; some sea stars are hermaphroditic. A crop alone does not settle this single-key claim. |
| Q216 (PDF 91; key c) | Key includes metagenesis for both Physalia and Obelia; colonial zooids versus alternating generations requires adjudication. |
| Q217 (PDF 91; key d) | Four labeled animal drawings are needed, and the selected ventral double solid nerve-cord property appears inconsistent for a brittle star. |
| Q219 (PDF 91; key a; **new deep-review hold**) | The keyed echinoderm list treats dioecy as universal, although hermaphroditic echinoderm species occur. |
| Q224 (PDF 92; key b; **new deep-review hold**) | Ten cranial-nerve pairs are wrong for mammals, but diphyodont teeth and seven cervical vertebrae are not universal either; single answer is ambiguous. |
| Q228 (PDF 92; key d; **new deep-review hold**) | “Without any exception” keys universal placoid scales and persistent notochord for Chondrichthyes despite reduced scales in some rays and variation in the axial skeleton. |
| Q240 (PDF 93; key a) | Chondrichthyes being defined by jaws opening 180 degrees requires biological verification. |
| Q251 (PDF 94; key b; **new deep-review hold**) | Choanocytes do not line the spongocoel of every sponge body plan; in syconoid/leuconoid forms they line radial canals or chambers. |
| Q253 (PDF 94; key d) | Leech trait-count key excludes clitellum, although it may be present at reproductive maturity. |
| Q254 (PDF 94; key b) | “Mostly marine” is imprecise for an entirely marine group, affecting the count of true echinoderm statements. |
| Q260 (PDF 95; key a) | The first two source choices are both labeled `(a)`; source order must not be silently altered. |
| Q261 (PDF 95; key a) | Both Macropus traits (a) and Pavo traits (b) appear correct; single key is not unique. |
| Q262 (PDF 95; key b) | Both the arthropod trio (b) and mollusc trio (d) appear correct; single key is not unique. |
| Q263 (PDF 95; key c) | Salamander image required; key calls “anus” wrong, whereas “tympanum” (b) appears wrong. |
| Q264 (PDF 95; key a; **source recheck**) | The image actually depicts a scorpion, not Hippocampus. Both its genital operculum (key a) and venom sting at the tail (choice d) are true, so the single-answer key is non-unique; see `review-data/biology-animal-kingdom-dr-ali-q264-hold-recheck.json`. |
| Q268 (PDF 96; key a; **new deep-review hold**) | The only keyed correct genus/phylum/trait row prints “Planara,” not *Planaria*; confirm whether this is a source typo or historic name before publication. |
| Q272 (PDF 96; key c) | Viruses, viroids and prions are outside Animal Kingdom subject matter; decide chapter scope. |

## Release gate and next work

The first-pass source-page screening is complete; **Question-level resolution remains open for the 67 held cells.** The printed Q1–Q275 key is now independently checked, including the formerly held cross-page Q29 and Q39. The saved complete 275-cell transcription remains a draft outside these verified ranges. The chapter-wide disposition is now **208 source-reviewed cards + 67 held = 275**; this is *not* a full 275-card publication. Next, adjudicate scientific/key conflicts, produce source-faithful crops for image-dependent cells, resolve printed-label errors without silently rewriting source options, and document any still-excluded cells. Production deployment is unverified; do not claim that the partial local bank is live. OCR and extracted text are only drafts; never publish a question, option, diagram or key solely from them. **The prior EMW publisher and completed bulk extraction were not rerun.**
