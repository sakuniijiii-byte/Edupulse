# MedZenith JEE Main PYQ import report

Generated: 2026-12-30T06:31:26.155Z · Source: https://medzenithjeepyq.pages.dev (Team MEDZENITH JEE Main PYQ Portal, JEE Main PYQs 2002–2026)

> Written by scripts/import-medzenith-pyq.mjs. Banks: data/<subject>-<chapter>-pyq.json (source `pyq`).

- Source questions seen: **7532**
- Converted into PYQ sets: **5549**
- Skipped: **1983**

## Skipped by reason

| Reason | Count |
|---|---:|
| missing-options | 1952 |
| empty-option-no-image | 18 |
| answer-not-in-options | 7 |
| numerical-answer-out-of-range | 4 |
| empty-stem | 2 |

### Samples: empty-option-no-image

- `units` id=213 on=213 s=A yr=2018 ans="A" t=JEE Main 2018 (Online) 15th April Morning Slot — {"blocks":[{"type":"text","content":"The relative error in the determination of the surface area of sphere is α. Then the relative error in the determination of
- `units` id=228 on=228 s=A yr=2014 ans="B" t=JEE Main 2014 (Online) 12th April Morning Slot — {"blocks":[{"type":"text","content":"From the following combinations of physical constant (expressed through their usual symbols) the only combination, that wou
- `units` id=233 on=233 s=A yr=2013 ans="C" t=JEE Main 2013 (Online) 23th April Morning Slot — {"blocks":[{"type":"text","content":"If the time period t of the oscillation of a drop of liquid of density d, radius r, vibrating under surface tension s is gi

### Samples: missing-options

- `units` id=257 on=257 s=B yr=2026 ans="1" t=JEE Main 2026 (Online) 23rd January Evening Shift — {"blocks":[{"type":"text","content":"A ball of radius r and density ρ dropped through a viscous liquid of density σ and viscosity η attains its terminal velocit
- `units` id=258 on=258 s=B yr=2025 ans="15" t=JEE Main 2025 (Online) 3rd April Evening Shift — {"blocks":[{"type":"text","content":"A physical quantity C is related to four other quantities p, q, r and s as follows C =<span class=\"frac\"><span class=\"nu
- `units` id=259 on=259 s=B yr=2025 ans="7700" t=JEE Main 2025 (Online) 29th January Evening Shift — {"blocks":[{"type":"text","content":"A physical quantity Q is related to four observables a, b, c, d as follows : Q =<span class=\"frac\"><span class=\"num\">a 

### Samples: answer-not-in-options

- `motion_plane` id=345 on=20 s=B yr=2024 ans="Bonus" t=JEE Main 2024 (Online) 30th January Evening Shift — {"blocks":[{"type":"text","content":"Projectiles A and B are thrown at angles of 45° and 60° with vertical respectively from top of a 400 m high tower. If their
- `curr` id=3361 on=255 s=B yr=2019 ans="BONUS" t=JEE Main 2019 (Online) 10th April Morning Slot — {"blocks":[{"type":"text","content":"A moving coil galvanometer allows a full scale current of 10–4 A. A series resistance of 2 M is required to convert the abo
- `c_dfblk` id=8882 on=105 s=B yr=2021 ans="Bonus" t=JEE Main 2021 (Online) 31st August Evening Shift — {"blocks":[{"type":"text","content":"In which one of the following sets all species show disproportionation reaction?"}]}

### Samples: numerical-answer-out-of-range

- `wpe` id=598 on=5 s=B yr=2026 ans="157" t=JEE Main 2026 (Online) 23rd January Evening Shift — {"blocks":[{"type":"text","content":"A bead P sliding on a frictionless semi-circular string (ACB) and it is at point S at t = 0 and at this instant the horizon
- `wpe` id=599 on=6 s=B yr=2026 ans="800" t=JEE Main 2026 (Online) 23rd January Morning Shift — {"blocks":[{"type":"text","content":"An object is projected with kinetic energy K from a point A at an angle 60° with the horizontal. The ratio of the differenc
- `lom` id=431 on=3 s=B yr=2026 ans="157" t=JEE Main 2026 (Online) 5th April Morning Shift — {"blocks":[{"type":"text","content":"Three masses m<sub>1</sub> = 4 kg, m<sub>2</sub> = 4 kg and m<sub>3</sub> = 6 kg are suspended from a fixed smooth friction

### Samples: empty-stem

- `c_pblk` id=8600 on=105 s=A yr=2015 ans="A" t=JEE Main 2015 (Offline) — {"blocks":[{"type":"stmt_box","items":[{"type":"text","content":"Assertion : Nitrogen and Oxygen are the main components in the atmosphere but these do not re t
- `c_pblk` id=8730 on=235 s=A yr=2016 ans="B" t=JEE Main 2016 (Online) 10th April Morning Slot · MCQ (Single Correct Answer) — {"blocks":[{"type":"stmt_box","items":[{"type":"text","content":"Assertion : Among the carbon allotropes, diamond is an insulator, whereas, graphite is a good c

## Source shape statistics

- Sections: {"A":5764,"B":1755,"C":13}
- Stem kinds: {"blocks":7376,"match_table":156}
- Stem block types: {"text":7993,"stmt_box":670,"img":982,"table":59}
- Option counts: {"0":1952,"4":5580}
- Answer forms: {"letter":5557,"numeric":1714,"multi-letter":18,"other":243}
- multi flag: 13; multi-letter answers: 11
- Match tables: 156; stem images: 982; option images: 1569
- Missing/empty solutions: 0

## Figures

- data-URI images stored: 2551; downloaded: 0; failed: 0
- Unique files in images/medzenith-pyq/: 2527 (20.78 MB)

## Merged source chapters (one EduPulse file)

- `chemistry-chemical-and-ionic-equilibrium-pyq.json` <- c_ieq, c_ceq (195 questions)
- `chemistry-electrochemistry-and-redox-reactions-pyq.json` <- c_redox, c_ech (197 questions)

## Unmapped / ambiguous source chapters (not imported)

Add an entry to CHAPTER_OVERRIDES in scripts/import-medzenith-pyq.mjs, then re-run.

- `com` Center of Mass and Collision (phy, class 11) — unmapped: no token match; closest: Basic Mathematics and Vectors (0), Units and Measurements (0), Motion in a Straight Line (0)
- `shm` Simple Harmonic Motion (phy, class 11) — unmapped: no token match; closest: Motion in a Straight Line (1), Motion in a Plane (1), Laws of Motion (1)
- `electro` Electrostatics (phy, class 12) — unmapped: no token match; closest: Basic Mathematics and Vectors (0), Units and Measurements (0), Motion in a Straight Line (0)
- `cap` Capacitor (phy, class 12) — unmapped: no token match; closest: Basic Mathematics and Vectors (0), Units and Measurements (0), Motion in a Straight Line (0)
- `mec` Magnetic Effect of Current (phy, class 12) — unmapped: no token match; closest: Current Electricity (1), Alternating Current (1), Basic Mathematics and Vectors (0)
- `mpm` Magnetic Properties of Matter (phy, class 12) — unmapped: no token match; closest: Thermal Properties of Matter (2), Mechanical Properties of Solids (1), Mechanical Properties of Fluids (1)
- `geo_opt` Geometrical Optics (phy, class 12) — unmapped: no token match; closest: Ray Optics and Optical Instruments (1), Wave Optics (1), Basic Mathematics and Vectors (0)
- `atoms` Atoms and Nuclei (phy, class 12) — ambiguous; candidates: Atoms | Nuclei
- `semi` Semiconductors & Electronic Devices (phy, class 12) — unmapped: no token match; closest: Basic Mathematics and Vectors (0), Units and Measurements (0), Motion in a Straight Line (0)
- `c_per` Periodic Table & Periodicity (chem, class 11) — unmapped: no token match; closest: Classification of Elements and Periodicity (1), Some Basic Concepts of Chemistry (0), Structure of Atom (0)
- `c_goc` Basics of Organic Chemistry (chem, class 11) — unmapped: no token match; closest: General Organic Chemistry (2), Some Basic Concepts of Chemistry (1), Principles Related to Practical Chemistry (1)
- `c_salt` Salt Analysis (chem, class 12) — unmapped: no token match; closest: Some Basic Concepts of Chemistry (0), Structure of Atom (0), Chemical Thermodynamics (0)
- `c_ape` Alcohols, Phenols and Ethers (chem, class 12) — unmapped: no token match; closest: Some Basic Concepts of Chemistry (0), Structure of Atom (0), Chemical Thermodynamics (0)
- `c_akc` Aldehydes, Ketones and Carboxylic Acids (chem, class 12) — unmapped: no token match; closest: Some Basic Concepts of Chemistry (0), Structure of Atom (0), Chemical Thermodynamics (0)
- `c_poc` Practical Organic Chemistry (chem, class 12) — unmapped: no token match; closest: General Organic Chemistry (2), Principles Related to Practical Chemistry (2), Some Basic Concepts of Chemistry (1)

## Per-chapter results

| Source id | Name | Target | Source n | Converted | Skipped |
|---|---|---|---:|---:|---|
| c_ape | Alcohols, Phenols and Ethers | **unmapped** | 0 | 0 |  |
| c_akc | Aldehydes, Ketones and Carboxylic Acids | **unmapped** | 0 | 0 |  |
| c_goc | Basics of Organic Chemistry | **unmapped** | 0 | 0 |  |
| c_bio | Biomolecules | chemistry-biomolecules-pyq.json | 220 | 197 | missing-options:23 |
| c_bond | Chemical Bonding & Molecular Structure | chemistry-chemical-bonding-pyq.json | 309 | 245 | missing-options:64 |
| c_ceq | Chemical Equilibrium | chemistry-chemical-and-ionic-equilibrium-pyq.json | 130 | 82 | missing-options:48 |
| c_ck | Chemical Kinetics and Nuclear Chemistry | chemistry-chemical-kinetics-pyq.json | 242 | 136 | missing-options:106 |
| c_nit | Compounds Containing Nitrogen | chemistry-nitrogen-containing-compounds-pyq.json | 255 | 230 | missing-options:25 |
| c_coord | Coordination Compounds | chemistry-coordination-compounds-pyq.json | 380 | 298 | missing-options:80, answer-not-in-options:2 |
| c_dfblk | d and f Block Elements | chemistry-d-and-f-block-elements-pyq.json | 249 | 209 | answer-not-in-options:2, missing-options:38 |
| c_ech | Electrochemistry | chemistry-electrochemistry-and-redox-reactions-pyq.json | 238 | 145 | missing-options:93 |
| c_halo | Haloalkanes and Haloarenes | chemistry-haloalkanes-and-haloarenes-pyq.json | 195 | 186 | missing-options:9 |
| c_hc | Hydrocarbons | chemistry-hydrocarbons-pyq.json | 191 | 160 | missing-options:31 |
| c_ieq | Ionic Equilibrium | chemistry-chemical-and-ionic-equilibrium-pyq.json | 157 | 113 | missing-options:44 |
| c_pblk | p-Block Elements | chemistry-p-block-elements-pyq.json | 282 | 258 | empty-stem:2, missing-options:21, answer-not-in-options:1 |
| c_per | Periodic Table & Periodicity | **unmapped** | 0 | 0 |  |
| c_poc | Practical Organic Chemistry | **unmapped** | 0 | 0 |  |
| c_redox | Redox Reactions | chemistry-electrochemistry-and-redox-reactions-pyq.json | 87 | 52 | missing-options:35 |
| c_salt | Salt Analysis | **unmapped** | 0 | 0 |  |
| c_sol | Solutions | chemistry-solutions-pyq.json | 209 | 124 | missing-options:85 |
| c_mole | Some Basic Concepts of Chemistry | chemistry-some-basic-concepts-of-chemistry-pyq.json | 255 | 133 | missing-options:122 |
| c_atom | Structure of Atom | chemistry-structure-of-atom-pyq.json | 230 | 171 | missing-options:59 |
| c_thermo | Thermodynamics | chemistry-chemical-thermodynamics-pyq.json | 243 | 141 | missing-options:102 |
| ac | Alternating Current | physics-alternating-current-pyq.json | 204 | 143 | missing-options:61 |
| atoms | Atoms and Nuclei | **ambiguous** | 0 | 0 |  |
| cap | Capacitor | **unmapped** | 0 | 0 |  |
| com | Center of Mass and Collision | **unmapped** | 0 | 0 |  |
| curr | Current Electricity | physics-current-electricity-pyq.json | 406 | 296 | missing-options:109, answer-not-in-options:1 |
| dual | Dual Nature of Radiation & Matter | physics-dual-nature-of-radiation-and-matter-pyq.json | 221 | 204 | missing-options:17 |
| emi | Electromagnetic Induction | physics-electromagnetic-induction-pyq.json | 155 | 109 | missing-options:46 |
| emw | Electromagnetic Waves | physics-electromagnetic-waves-pyq.json | 186 | 164 | missing-options:22 |
| electro | Electrostatics | **unmapped** | 0 | 0 |  |
| geo_opt | Geometrical Optics | **unmapped** | 0 | 0 |  |
| grav | Gravitation | physics-gravitation-pyq.json | 218 | 139 | missing-options:79 |
| ktg | Kinetic Theory of Gases | physics-kinetic-theory-of-gases-pyq.json | 167 | 117 | missing-options:50 |
| lom | Laws of Motion | physics-laws-of-motion-pyq.json | 165 | 135 | numerical-answer-out-of-range:2, empty-option-no-image:3, missing-options:25 |
| mec | Magnetic Effect of Current | **unmapped** | 0 | 0 |  |
| mpm | Magnetic Properties of Matter | **unmapped** | 0 | 0 |  |
| fluids | Mechanical Properties of Fluids | physics-mechanical-properties-of-fluids-pyq.json | 197 | 120 | missing-options:77 |
| solids | Mechanical Properties of Solids | physics-mechanical-properties-of-solids-pyq.json | 130 | 65 | missing-options:65 |
| motion_plane | Motion in a Plane | physics-motion-in-a-plane-pyq.json | 103 | 80 | empty-option-no-image:2, answer-not-in-options:1, missing-options:20 |
| rot | Rotational Motion | physics-rotational-motion-pyq.json | 286 | 185 | empty-option-no-image:5, missing-options:96 |
| semi | Semiconductors & Electronic Devices | **unmapped** | 0 | 0 |  |
| shm | Simple Harmonic Motion | **unmapped** | 0 | 0 |  |
| thermal | Thermal Properties of Matter | physics-thermal-properties-of-matter-pyq.json | 120 | 82 | missing-options:38 |
| thermo | Thermodynamics | physics-thermodynamics-pyq.json | 231 | 162 | missing-options:67, empty-option-no-image:2 |
| units | Units and Measurements | physics-units-and-measurements-pyq.json | 281 | 254 | empty-option-no-image:3, missing-options:24 |
| vectors | Vector Algebra | physics-basic-mathematics-and-vectors-pyq.json | 44 | 29 | missing-options:15 |
| wave_opt | Wave Optics | physics-wave-optics-pyq.json | 203 | 150 | missing-options:53 |
| waves | Waves | physics-waves-pyq.json | 178 | 117 | missing-options:61 |
| wpe | Work, Power and Energy | physics-work-energy-and-power-pyq.json | 165 | 118 | numerical-answer-out-of-range:2, empty-option-no-image:3, missing-options:42 |
