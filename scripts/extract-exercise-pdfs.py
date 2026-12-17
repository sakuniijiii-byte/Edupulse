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

# Keep PDF-page-reviewed vector transcriptions in a separate readable table.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pdf_vector_source_overrides import VECTOR_SOURCE_OVERRIDES
from pdf_atomic_source_overrides import ATOMIC_SOURCE_OVERRIDES
from pdf_atomic_i_spectra_overrides import ATOMIC_I_SPECTRA, ATOMIC_I_LEVEL_DIAGRAMS, ATOMIC_I_SPECTRA_KEYS
from pdf_atomic_i_quantum_symbols import ATOMIC_I_QUANTUM_SYMBOLS, ATOMIC_I_QUANTUM_KEYS
from pdf_atomic_i_remaining import ATOMIC_I_REMAINING, ATOMIC_I_REMAINING_KEYS, ATOMIC_I_PRINTED_KEY_ROWS
from pdf_atomic_quantum_overrides import ATOMIC_QUANTUM_OVERRIDES
from pdf_atomic_ii_page12_overrides import ATOMIC_II_PAGE12, ATOMIC_II_PAGE12_PRINTED_KEYS
from pdf_atomic_ii_page13_overrides import ATOMIC_II_PAGE13, ATOMIC_II_PAGE13_PRINTED_KEYS
from pdf_atomic_ii_page14_overrides import ATOMIC_II_PAGE14, ATOMIC_II_PAGE14_PRINTED_KEYS
from pdf_atomic_iii_page15_overrides import ATOMIC_III_PAGE15, ATOMIC_III_PAGE15_PRINTED_KEYS
from pdf_atomic_iii_page16_overrides import ATOMIC_III_PAGE16, ATOMIC_III_PAGE16_PRINTED_KEYS
from pdf_atomic_iii_page17_overrides import (ATOMIC_III_PAGE17, ATOMIC_III_PAGE17_PRINTED_KEYS,
                                             ATOMIC_III_Q35_CHOICE_PANELS)
from pdf_atomic_iii_page18_overrides import ATOMIC_III_PAGE18, ATOMIC_III_PAGE18_PRINTED_KEYS
from pdf_atomic_iii_page19_overrides import ATOMIC_III_PAGE19, ATOMIC_III_PAGE19_PRINTED_KEYS
from pdf_atomic_iii_page20_overrides import ATOMIC_III_PAGE20, ATOMIC_III_PAGE20_PRINTED_KEYS
from pdf_alcohols_i_pages2_3_overrides import (ALCOHOLS_I_PAGE2, ALCOHOLS_I_PAGE3,
    ALCOHOLS_I_PRINTED_KEY_ROWS, ALCOHOLS_I_CHOICE_PANELS, ALCOHOLS_I_TEXT_ONLY)
from pdf_alcohols_i_page4_overrides import ALCOHOLS_I_PAGE4, ALCOHOLS_I_PAGE4_PANELS
from pdf_alcohols_i_pages5_6_overrides import ALCOHOLS_I_PAGE5, ALCOHOLS_I_PAGE6, ALCOHOLS_I_Q34_STEM
from pdf_alcohols_ii_page7_overrides import ALCOHOLS_II_PRINTED_KEY_ROWS, ALCOHOLS_II_PAGE7, ALCOHOLS_II_PAGE7_PANELS
from pdf_alcohols_ii_page8_overrides import ALCOHOLS_II_PAGE8, ALCOHOLS_II_Q8_PANELS
from pdf_alcohols_ii_pages9_10_overrides import (ALCOHOLS_II_PAGE9, ALCOHOLS_II_PAGE10,
                                                 ALCOHOLS_II_PAGE10_PANELS)
from pdf_amines_i_page2_overrides import AMINES_I_PRINTED_KEY_ROWS, AMINES_I_PAGE2
from pdf_amines_i_page3_overrides import AMINES_I_PAGE3, AMINES_I_Q17_CHOICE_PANELS
from pdf_amines_i_page4_overrides import AMINES_I_PAGE4, AMINES_I_Q26_REACTION_PANEL, AMINES_I_Q29_PANELS
from pdf_amines_ii_page6_overrides import (AMINES_II_PRINTED_KEY_ROWS, AMINES_II_PAGE6,
    AMINES_II_Q1_PANELS, AMINES_II_Q4_REACTION_PANEL, AMINES_II_Q6_CHOICE_PANELS)
from pdf_amines_ii_page7_overrides import (AMINES_II_PAGE7, AMINES_II_Q9_PANELS,
    AMINES_II_Q10_CHOICE_PANELS, AMINES_II_Q11_CHOICE_PANELS)
from pdf_amines_ii_page8_overrides import (AMINES_II_PAGE8, AMINES_II_Q14_CHOICE_PANELS,
    AMINES_II_Q15_REACTION, AMINES_II_Q18_PANELS)
from pdf_amines_ii_page9_overrides import (AMINES_II_PAGE9, AMINES_II_Q19_CHOICE_PANELS,
    AMINES_II_Q21_REACTION)
from pdf_amines_ii_page10_overrides import (AMINES_II_PAGE10, AMINES_II_Q24_CHOICES,
    AMINES_II_Q25_PANELS, AMINES_II_Q26_CHOICES, AMINES_II_Q27_PANELS)
from pdf_amines_iii_page11_overrides import (AMINES_III_PRINTED_KEY_ROWS,
    AMINES_III_PAGE11, AMINES_III_Q1_REACTION, AMINES_III_Q2_PANELS,
    AMINES_III_Q3_REACTION, AMINES_III_Q5_REACTION,
    AMINES_III_Q8_CHOICE_PANELS)
from pdf_amines_iii_page12_overrides import AMINES_III_PAGE12, AMINES_III_Q15_PANELS
from pdf_amines_iii_pages13_16_overrides import AMINES_III_REPAIRS, AMINES_III_PANELS
from pdf_physics_i_page2_overrides import PHYSICS_I_PAGE2, PHYSICS_I_PAGE2_KEY, PHYSICS_I_Q5_GRAPH
from pdf_physics_i_page3_overrides import PHYSICS_I_PAGE3, PHYSICS_I_PAGE3_KEY, PHYSICS_I_Q14_MACHINE
from pdf_physics_i_page4_overrides import PHYSICS_I_PAGE4, PHYSICS_I_PAGE4_KEY
from pdf_physics_i_page5_overrides import PHYSICS_I_PAGE5, PHYSICS_I_PAGE5_KEY
from pdf_physics_i_page7_overrides import PHYSICS_I_PAGE7_KEY, PHYSICS_I_Q74_D
from pdf_physics_i_page8_overrides import PHYSICS_I_PAGE8_KEY, PHYSICS_I_Q87_STEM
from pdf_physics_iii_page10_overrides import PHYSICS_III_PRINTED_KEY, PHYSICS_III_Q2_STEM, PHYSICS_III_Q10_STEM
from pdf_classification_i_page2_overrides import (CLASSIFICATION_I_PAGE2_KEYS,
    CLASSIFICATION_I_PAGE2_TEXT, CLASSIFICATION_I_PAGE2_PANELS)
from pdf_classification_i_page3_overrides import (CLASSIFICATION_I_PAGE3_KEYS,
    CLASSIFICATION_I_PAGE3_TEXT, CLASSIFICATION_I_PAGE3_PANELS)
from pdf_classification_i_page4_overrides import (CLASSIFICATION_I_PAGE4_KEYS,
    CLASSIFICATION_I_PAGE4_STEMS, CLASSIFICATION_I_PAGE4_PANELS)
from pdf_classification_i_page5_overrides import (CLASSIFICATION_I_PAGE5_KEYS,
    CLASSIFICATION_I_PAGE5_TEXT, CLASSIFICATION_I_PAGE5_PANELS)
from pdf_classification_i_page6_overrides import (CLASSIFICATION_I_PAGE6_KEYS,
    CLASSIFICATION_I_PAGE6_STEMS, CLASSIFICATION_I_PAGE6_OPTIONS, CLASSIFICATION_I_PAGE6_PANELS)
from pdf_classification_ii_page7_overrides import (CLASSIFICATION_II_PAGE7_KEYS,
    CLASSIFICATION_II_PAGE7_TEXT, CLASSIFICATION_II_Q2_POLYENE)
from pdf_classification_ii_page8_overrides import (CLASSIFICATION_II_PAGE8_KEYS,
    CLASSIFICATION_II_PAGE8_TEXT, CLASSIFICATION_II_PAGE8_PANELS)
from pdf_classification_ii_page9_overrides import (CLASSIFICATION_II_PRINTED_KEY,
    CLASSIFICATION_II_Q17_COMPOUND, CLASSIFICATION_II_Q17_STEM)
from pdf_classification_iii_page10_overrides import (CLASSIFICATION_III_PAGE10_KEYS,
    CLASSIFICATION_III_PAGE10_STEMS, CLASSIFICATION_III_PAGE10_PANELS, CLASSIFICATION_III_Q6_D)
from pdf_classification_iii_page11_overrides import (CLASSIFICATION_III_PAGE11_KEYS,
    CLASSIFICATION_III_PAGE11_STEMS, CLASSIFICATION_III_PAGE11_OPTIONS, CLASSIFICATION_III_PAGE11_PANELS)
from pdf_classification_iii_page12_overrides import (CLASSIFICATION_III_PAGE12_KEYS,
    CLASSIFICATION_III_PAGE12_STEMS, CLASSIFICATION_III_PAGE12_OPTIONS, CLASSIFICATION_III_PAGE12_PANELS)
from pdf_classification_iii_page13_overrides import (CLASSIFICATION_III_PRINTED_KEY,
    CLASSIFICATION_III_PAGE13_PANELS, CLASSIFICATION_III_PAGE13_STEMS,
    CLASSIFICATION_III_PAGE13_OPTIONS)
from pdf_haloalkanes_i_page2_overrides import (HALOALKANES_I_PAGE2_KEYS,
    HALOALKANES_I_PAGE2_STEMS, HALOALKANES_I_Q12_D, HALOALKANES_I_Q13_PANEL)
from pdf_haloalkanes_i_page3_overrides import (HALOALKANES_I_PAGE3_Q14_19_KEYS,
    HALOALKANES_I_PAGE3_STEMS, HALOALKANES_I_Q14_REACTION,
    HALOALKANES_I_Q18_VISUAL_CHOICES)
from pdf_haloalkanes_i_page3b_overrides import (HALOALKANES_I_PAGE3_Q20_23_KEYS,
    HALOALKANES_I_Q21_CHOICE_PANELS, HALOALKANES_I_Q22_CHOICE_PANELS,
    HALOALKANES_I_PAGE3_STEMS as HALOALKANES_I_PAGE3B_STEMS,
    HALOALKANES_I_Q21_VISUAL_CHOICES, HALOALKANES_I_Q22_CHOICES)
from pdf_haloalkanes_i_page4a_overrides import HALOALKANES_I_PAGE4_Q24_27_KEYS, HALOALKANES_I_Q25_CHOICES
from pdf_haloalkanes_i_page4b_overrides import (HALOALKANES_I_LAST_KEYS, HALOALKANES_I_Q28_PANELS,
    HALOALKANES_I_Q30_PANELS, HALOALKANES_I_Q31_PANELS, HALOALKANES_I_LAST_STEMS,
    HALOALKANES_I_LAST_CHOICES)
from pdf_haloalkanes_ii_page6_overrides import (HALOALKANES_II_PAGE6_KEYS, HALOALKANES_II_PAGE6_STEMS,
    HALOALKANES_II_PAGE6_CHOICES, HALOALKANES_II_PAGE6_PANELS, HALOALKANES_II_PAGE6_IMAGE_CHOICES)
from pdf_haloalkanes_ii_pages7_8_overrides import (HALOALKANES_II_LAST_KEYS, HALOALKANES_II_LAST_STEMS,
    HALOALKANES_II_LAST_OPTIONS, HALOALKANES_II_LAST_PANELS)
from pdf_haloalkanes_iii_page9_overrides import (HALOALKANES_III_PAGE9_KEYS,
    HALOALKANES_III_Q2_PANEL, HALOALKANES_III_Q4_PANELS, HALOALKANES_III_PAGE9_STEMS,
    HALOALKANES_III_Q4_CHOICES)
from pdf_haloalkanes_iii_page10_overrides import (HALOALKANES_III_PAGE10_KEYS,
    HALOALKANES_III_Q14_PANELS, HALOALKANES_III_PAGE10_STEMS, HALOALKANES_III_PAGE10_CHOICES)
from pdf_haloalkanes_iii_pages11_12_overrides import (HALOALKANES_III_LAST_KEYS,
    HALOALKANES_III_LAST_PANELS, HALOALKANES_III_LAST_STEMS, HALOALKANES_III_LAST_OPTIONS)
from pdf_pblock_i_page2_overrides import (PBLOCK_I_PAGE2_KEYS, PBLOCK_I_PAGE2_STEMS,
    PBLOCK_I_PAGE2_OPTIONS)
from pdf_pblock_i_page3_overrides import (PBLOCK_I_PAGE3_KEYS, PBLOCK_I_PAGE3_STEMS,
    PBLOCK_I_PAGE3_OPTIONS)
from pdf_pblock_i_page4_overrides import (PBLOCK_I_PAGE4_KEYS, PBLOCK_I_PAGE4_STEMS,
    PBLOCK_I_PAGE4_OPTIONS)
from pdf_pblock_i_pages5_6_overrides import (PBLOCK_I_PAGE5_KEYS, PBLOCK_I_PAGE6_KEYS,
    PBLOCK_I_PAGES5_6_STEMS, PBLOCK_I_PAGES5_6_OPTIONS)
from pdf_pblock_ii_pages7_8_overrides import (PBLOCK_II_PAGE7_KEYS, PBLOCK_II_PAGE8_KEYS,
    PBLOCK_II_PAGES7_8_STEMS, PBLOCK_II_PAGES7_8_OPTIONS)
from pdf_pblock_ii_pages9_10_overrides import (PBLOCK_II_PAGE9_KEYS, PBLOCK_II_PAGE10_KEYS,
    PBLOCK_II_TABLES, PBLOCK_II_PAGES9_10_STEMS, PBLOCK_II_PAGES9_10_OPTIONS)
from pdf_pblock_iii_pages11_12_overrides import (PBLOCK_III_PAGE11_KEYS, PBLOCK_III_PAGE12_KEYS,
    PBLOCK_III_PAGE12_DIAGRAM, PBLOCK_III_STEMS, PBLOCK_III_OPTIONS)
from pdf_periodic_i_page2_overrides import (PERIODIC_I_PAGE2_KEYS, PERIODIC_I_PAGE2_STEMS,
    PERIODIC_I_PAGE2_OPTIONS)
from pdf_periodic_i_page3_overrides import (PERIODIC_I_PAGE3_KEYS, PERIODIC_I_PAGE3_STEMS,
    PERIODIC_I_PAGE3_OPTIONS)
from pdf_periodic_i_page4_overrides import (PERIODIC_I_PAGE4_KEYS, PERIODIC_I_PAGE4_STEMS,
    PERIODIC_I_PAGE4_OPTIONS)
from pdf_periodic_i_page5_overrides import (PERIODIC_I_PAGE5_KEYS, PERIODIC_I_PAGE5_STEMS,
    PERIODIC_I_PAGE5_OPTIONS)
from pdf_periodic_i_page6_overrides import (PERIODIC_I_PAGE6_KEYS, PERIODIC_I_PAGE6_STEMS,
    PERIODIC_I_PAGE6_OPTIONS)
from pdf_periodic_i_page7_overrides import (PERIODIC_I_PAGE7_KEYS, PERIODIC_I_PAGE7_STEMS,
    PERIODIC_I_PAGE7_OPTIONS)
from pdf_periodic_i_page8_overrides import (PERIODIC_I_PAGE8_KEYS, PERIODIC_I_PAGE8_STEMS,
    PERIODIC_I_PAGE8_OPTIONS)
from pdf_periodic_i_page9_overrides import (PERIODIC_I_PAGE9_KEYS, PERIODIC_I_PAGE9_STEMS,
    PERIODIC_I_PAGE9_OPTIONS)
from pdf_periodic_i_page10_overrides import (PERIODIC_I_PAGE10_KEYS, PERIODIC_I_PAGE10_OPTIONS)
from pdf_periodic_ii_page11_overrides import (PERIODIC_II_PAGE11_KEYS, PERIODIC_II_PAGE11_STEMS, PERIODIC_II_PAGE11_OPTIONS)
from pdf_periodic_ii_page12_overrides import (PERIODIC_II_PAGE12_KEYS, PERIODIC_II_PAGE12_STEMS, PERIODIC_II_PAGE12_OPTIONS)
from pdf_periodic_ii_page13_overrides import (PERIODIC_II_PAGE13_KEYS, PERIODIC_II_PAGE13_STEMS, PERIODIC_II_PAGE13_OPTIONS)
from pdf_periodic_ii_page14_overrides import (PERIODIC_II_PAGE14_KEYS, PERIODIC_II_PAGE14_STEMS, PERIODIC_II_PAGE14_OPTIONS)
from pdf_periodic_iii_page15_overrides import (PERIODIC_III_PAGE15_KEYS, PERIODIC_III_PAGE15_STEMS, PERIODIC_III_PAGE15_OPTIONS)
from pdf_periodic_iii_page16_overrides import (PERIODIC_III_PAGE16_KEYS, PERIODIC_III_PAGE16_STEMS, PERIODIC_III_PAGE16_OPTIONS)
from pdf_periodic_iii_page17_overrides import (PERIODIC_III_PAGE17_KEYS, PERIODIC_III_PAGE17_STEMS, PERIODIC_III_PAGE17_OPTIONS)
from pdf_coordination_i_page2_overrides import (COORDINATION_I_PAGE2_KEYS, COORDINATION_I_PAGE2_STEMS, COORDINATION_I_PAGE2_OPTIONS)
from pdf_coordination_i_page4_overrides import (COORDINATION_I_PAGE4_KEYS, COORDINATION_I_PAGE4_STEMS, COORDINATION_I_PAGE4_OPTIONS)
from pdf_coordination_i_page5_overrides import (COORDINATION_I_PAGE5_KEYS, COORDINATION_I_PAGE5_STEMS, COORDINATION_I_PAGE5_OPTIONS)
from pdf_coordination_i_page6_overrides import (COORDINATION_I_PAGE6_KEYS, COORDINATION_I_Q69_DIAGRAM, COORDINATION_I_PAGE6_STEMS, COORDINATION_I_PAGE6_OPTIONS)
from pdf_coordination_i_page7_overrides import (COORDINATION_I_PAGE7_KEYS, COORDINATION_I_PAGE7_STEMS, COORDINATION_I_PAGE7_OPTIONS)
from pdf_coordination_i_page8_overrides import (COORDINATION_I_PAGE8_KEYS, COORDINATION_I_PAGE8_STEMS, COORDINATION_I_PAGE8_OPTIONS)
from pdf_coordination_ii_page9_overrides import (COORDINATION_II_PAGE9_KEYS, COORDINATION_II_PAGE9_STEMS, COORDINATION_II_PAGE9_OPTIONS)
from pdf_coordination_ii_page10_overrides import (COORDINATION_II_PAGE10_KEYS, COORDINATION_II_PAGE10_STEMS, COORDINATION_II_PAGE10_OPTIONS)
from pdf_coordination_ii_page11_overrides import (COORDINATION_II_PAGE11_KEYS, COORDINATION_II_PAGE11_STEMS, COORDINATION_II_PAGE11_OPTIONS)
from pdf_coordination_ii_page12_overrides import (COORDINATION_II_PAGE12_KEYS, COORDINATION_II_PAGE12_STEMS)
from pdf_coordination_iii_page13_overrides import (COORDINATION_III_PAGE13_KEYS, COORDINATION_III_PAGE13_STEMS, COORDINATION_III_PAGE13_OPTIONS)
from pdf_coordination_iii_page14_overrides import (COORDINATION_III_PAGE14_KEYS, COORDINATION_III_PAGE14_STEMS, COORDINATION_III_PAGE14_OPTIONS)
from pdf_coordination_iii_page15_overrides import (COORDINATION_III_PAGE15_KEYS, COORDINATION_III_PAGE15_STEMS, COORDINATION_III_PAGE15_OPTIONS)
from pdf_coordination_iii_page16_17_overrides import (COORDINATION_III_PAGE16_KEYS, COORDINATION_III_PAGE16_STEMS, COORDINATION_III_PAGE16_OPTIONS, COORDINATION_III_PAGE17_KEYS, COORDINATION_III_PAGE17_STEMS, COORDINATION_III_PAGE17_OPTIONS)
from pdf_coordination_iii_page18_overrides import (COORDINATION_III_PRINTED_KEY, COORDINATION_III_PAGE18_KEYS, COORDINATION_III_PAGE18_STEMS, COORDINATION_III_PAGE18_OPTIONS)
from pdf_reaction_i_page2_overrides import (REACTION_I_PAGE2_KEYS, REACTION_I_PAGE2_STEMS, REACTION_I_PAGE2_OPTIONS)
from pdf_reaction_i_page3_overrides import (REACTION_I_PAGE3_KEYS, REACTION_I_PAGE3_STEMS, REACTION_I_PAGE3_OPTIONS, REACTION_I_Q22_PANELS)
from pdf_reaction_i_page4_overrides import (REACTION_I_PAGE4_KEYS, REACTION_I_PAGE4_STEMS, REACTION_I_PAGE4_OPTIONS, REACTION_I_PAGE4_PANELS)
from pdf_reaction_i_page5_overrides import (REACTION_I_PAGE5_KEYS, REACTION_I_PAGE5_STEMS, REACTION_I_PAGE5_OPTIONS, REACTION_I_PAGE5_PANELS, REACTION_I_Q35_B)
from pdf_reaction_i_page6_overrides import (REACTION_I_PAGE6_KEYS, REACTION_I_PAGE6_STEMS, REACTION_I_PAGE6_OPTIONS, REACTION_I_PAGE6_PANELS)
from pdf_reaction_i_page7_overrides import (REACTION_I_PRINTED_KEY, REACTION_I_PAGE7_KEYS, REACTION_I_PAGE7_STEMS, REACTION_I_PAGE7_OPTIONS, REACTION_I_PAGE7_PANELS)
from pdf_reaction_ii_pages8_9_overrides import (REACTION_II_PAGE8_9_KEYS, REACTION_II_PAGE8_9_STEMS, REACTION_II_PAGE8_9_OPTIONS, REACTION_II_PAGE8_9_PANELS)
from pdf_reaction_ii_pages10_12_overrides import (REACTION_II_PAGE10_12_KEYS, REACTION_II_PAGE10_12_STEMS, REACTION_II_PAGE10_12_OPTIONS, REACTION_II_PAGE10_12_PANELS)
from pdf_reaction_iii_pages13_16_overrides import (REACTION_III_KEY_CELLS, REACTION_III_STEMS, REACTION_III_OPTIONS, REACTION_III_PANELS)
from pdf_alcohols_iii_source_overrides import (ALCOHOLS_III_TEXT, ALCOHOLS_III_PANELS,
                                                ALCOHOLS_III_OPTION_IMAGES)
from pdf_kinetics_source_overrides import KINETICS_REVIEWED
from pdf_kinetics_i_page3_overrides import KINETICS_I_PAGE3, KINETICS_I_PAGE3_PRINTED_KEYS
from pdf_kinetics_i_page4_overrides import KINETICS_I_PAGE4, KINETICS_I_PAGE4_PRINTED_KEYS
from pdf_kinetics_i_page5_overrides import KINETICS_I_PAGE5, KINETICS_I_PAGE5_PRINTED_KEYS
from pdf_kinetics_i_page6_overrides import KINETICS_I_PAGE6, KINETICS_I_PAGE6_PRINTED_KEYS
from pdf_kinetics_i_page7_overrides import KINETICS_I_PAGE7, KINETICS_I_PAGE7_PRINTED_KEYS, KINETICS_I_Q65_CHOICE_PANELS
from pdf_kinetics_i_page8_overrides import KINETICS_I_PAGE8, KINETICS_I_PAGE8_PRINTED_KEYS
from pdf_kinetics_i_page9_overrides import KINETICS_I_PAGE9, KINETICS_I_PAGE9_PRINTED_KEYS
from pdf_kinetics_i_page10_overrides import KINETICS_I_PAGE10, KINETICS_I_PAGE10_PRINTED_KEYS
from pdf_kinetics_ii_page12_overrides import KINETICS_II_PAGE12, KINETICS_II_PAGE12_PRINTED_KEYS
from pdf_kinetics_ii_page13_overrides import KINETICS_II_PAGE13, KINETICS_II_PAGE13_PRINTED_KEYS, KINETICS_II_Q19_CHOICE_PANELS
from pdf_kinetics_ii_page14_overrides import KINETICS_II_PAGE14, KINETICS_II_PAGE14_PRINTED_KEYS, KINETICS_II_Q21_GRAPH_PANEL
from pdf_kinetics_ii_page15_overrides import KINETICS_II_PAGE15, KINETICS_II_PAGE15_PRINTED_KEYS
from pdf_kinetics_iii_page16_overrides import KINETICS_III_PAGE16, KINETICS_III_PAGE16_PRINTED_KEYS
from pdf_kinetics_iii_page17_overrides import KINETICS_III_PAGE17, KINETICS_III_PAGE17_PRINTED_KEYS
from pdf_kinetics_iii_page18_overrides import KINETICS_III_PAGE18, KINETICS_III_PAGE18_PRINTED_KEYS, KINETICS_III_Q21_CHOICE_PANELS
from pdf_kinetics_iii_page19_overrides import KINETICS_III_PAGE19, KINETICS_III_PAGE19_PRINTED_KEYS, KINETICS_III_Q31_TABLE
from pdf_mole_i_page2_overrides import MOLE_I_PAGE2_REPAIRS, MOLE_I_PAGE2_PRINTED_KEYS
from pdf_mole_i_page3_overrides import MOLE_I_PAGE3_REPAIRS, MOLE_I_PAGE3_PRINTED_KEYS
from pdf_mole_i_page4_overrides import MOLE_I_PAGE4_REPAIRS, MOLE_I_PAGE4_PRINTED_KEYS
from pdf_mole_i_page5_overrides import MOLE_I_PAGE5_REPAIRS, MOLE_I_PAGE5_PRINTED_KEYS
from pdf_mole_i_page6_overrides import MOLE_I_PAGE6_REPAIRS, MOLE_I_PAGE6_PRINTED_KEYS
from pdf_mole_ii_page7_overrides import MOLE_II_PAGE7_REPAIRS, MOLE_II_PAGE7_PRINTED_KEYS
from pdf_mole_ii_page8_overrides import MOLE_II_PAGE8_REPAIRS, MOLE_II_PAGE8_PRINTED_KEYS, MOLE_II_Q22_MATCHING_TABLE
from pdf_mole_ii_page9_overrides import MOLE_II_PAGE9, MOLE_II_PRINTED_KEY_ROWS
from pdf_mole_iii_page10_overrides import MOLE_III_PAGE10_REPAIRS, MOLE_III_PAGE10_PRINTED_KEYS
from pdf_mole_iii_page11_overrides import MOLE_III_PAGE11_REPAIRS, MOLE_III_PAGE11_PRINTED_KEYS
from pdf_mole_iii_page12_overrides import MOLE_III_PAGE12_REPAIRS, MOLE_III_PRINTED_KEY_ROWS
from pdf_redox_i_page2_overrides import REDOX_I_PAGE2_REPAIRS, REDOX_I_PAGE2_PRINTED_KEYS
from pdf_redox_i_page3_overrides import REDOX_I_PAGE3_REPAIRS, REDOX_I_PAGE3_PRINTED_KEYS, REDOX_I_Q22_MATCHING_LIST
from pdf_redox_i_page4_overrides import REDOX_I_PAGE4_REPAIRS, REDOX_I_PAGE4_PRINTED_KEYS
from pdf_redox_i_page5_overrides import REDOX_I_PAGE5_REPAIRS, REDOX_I_PAGE5_PRINTED_KEYS
from pdf_redox_i_page6_overrides import REDOX_I_PAGE6_REPAIRS, REDOX_I_PAGE6_PRINTED_KEYS
from pdf_redox_i_page7_overrides import REDOX_I_PAGE7_REPAIRS, REDOX_I_PRINTED_KEY_ROWS
from pdf_redox_ii_page8_overrides import REDOX_II_PAGE8_REPAIRS, REDOX_II_PAGE8_PRINTED_KEYS
from pdf_redox_ii_page9_overrides import REDOX_II_PAGE9_REPAIRS, REDOX_II_PRINTED_KEY
from pdf_redox_iii_page10_overrides import REDOX_III_PAGE10_REPAIRS, REDOX_III_PRINTED_KEY
from pdf_redox_iii_page11_overrides import REDOX_III_PAGE11_REPAIRS
from pdf_redox_iii_page12_overrides import REDOX_III_PAGE12_REPAIRS
from pdf_solutions_i_page2_overrides import SOLUTIONS_I_PAGE2_REPAIRS, SOLUTIONS_I_PAGE2_PRINTED_KEYS
from pdf_solutions_i_page3_overrides import SOLUTIONS_I_PAGE3_REPAIRS, SOLUTIONS_I_PAGE3_PRINTED_KEYS
from pdf_solutions_i_page4_overrides import SOLUTIONS_I_PAGE4_REPAIRS, SOLUTIONS_I_PAGE4_PRINTED_KEYS
from pdf_solutions_i_page5_overrides import SOLUTIONS_I_PAGE5_REPAIRS, SOLUTIONS_I_PAGE5_PRINTED_KEYS
from pdf_solutions_i_page6_overrides import SOLUTIONS_I_PAGE6_REPAIRS, SOLUTIONS_I_PAGE6_PRINTED_KEYS
from pdf_solutions_i_page7_overrides import SOLUTIONS_I_PAGE7_REPAIRS, SOLUTIONS_I_PAGE7_PRINTED_KEYS
from pdf_solutions_i_page8_overrides import SOLUTIONS_I_PAGE8_REPAIRS, SOLUTIONS_I_PAGE8_PRINTED_KEYS
from pdf_solutions_i_page9_overrides import SOLUTIONS_I_PAGE9_REPAIRS, SOLUTIONS_I_PAGE9_PRINTED_KEYS
from pdf_solutions_ii_page10_overrides import SOLUTIONS_II_PAGE10_REPAIRS, SOLUTIONS_II_PRINTED_KEY_ROWS
from pdf_solutions_ii_page11_overrides import SOLUTIONS_II_PAGE11_REPAIRS
from pdf_solutions_ii_page12_overrides import SOLUTIONS_II_PAGE12_REPAIRS
from pdf_solutions_iii_page13_overrides import SOLUTIONS_III_PAGE13_REPAIRS, SOLUTIONS_III_PRINTED_KEY_ROWS
from pdf_solutions_iii_page14_overrides import SOLUTIONS_III_PAGE14_REPAIRS
from pdf_solutions_iii_page15_overrides import SOLUTIONS_III_PAGE15_REPAIRS
from pdf_solutions_iii_page16_overrides import SOLUTIONS_III_PAGE16_REPAIRS
from pdf_solutions_iii_page17_overrides import SOLUTIONS_III_PAGE17_REPAIRS, SOLUTIONS_III_Q54_GRAPH
from pdf_solutions_iii_page18_overrides import SOLUTIONS_III_PAGE18_REPAIRS
from pdf_purification_source_overrides import (PURIFICATION_PRINTED_KEYS,
    PURIFICATION_REPAIRS, PURIFICATION_EX2_Q6_AZO_PANEL)
from pdf_df_i_page2_overrides import DF_I_PAGE2, DF_I_PRINTED_KEY_ROWS
from pdf_df_i_page3_overrides import DF_I_PAGE3
from pdf_df_i_page4_overrides import DF_I_PAGE4
from pdf_df_ii_page5_overrides import DF_II_PAGE5, DF_II_PRINTED_KEY_ROWS
from pdf_df_ii_page6_overrides import DF_II_PAGE6
from pdf_df_ii_page7_overrides import DF_II_PAGE7
from pdf_df_ii_page8_overrides import DF_II_PAGE8
from pdf_df_iii_page9_overrides import DF_III_PAGE9, DF_III_PRINTED_KEY_ROWS
from pdf_df_iii_page10_overrides import DF_III_PAGE10
from pdf_df_iii_page11_overrides import DF_III_PAGE11
from pdf_bonding_iii_source_overrides import BONDING_III_PAGE_22, BONDING_III_PRINTED_KEYS
from pdf_coordination_source_overrides import COORDINATION_REVIEWED
from pdf_cross_page_math_overrides import CROSS_PAGE_REVIEWED
from pdf_equilibrium_i_page2_overrides import EQUILIBRIUM_I_PAGE2, EQUILIBRIUM_I_PAGE2_PRINTED_KEYS
from pdf_equilibrium_i_page3_overrides import EQUILIBRIUM_I_PAGE3, EQUILIBRIUM_I_PAGE3_PRINTED_KEYS
from pdf_equilibrium_i_page4_overrides import EQUILIBRIUM_I_PAGE4, EQUILIBRIUM_I_PAGE4_PRINTED_KEYS
from pdf_equilibrium_i_page5_overrides import EQUILIBRIUM_I_PAGE5, EQUILIBRIUM_I_PAGE5_PRINTED_KEYS
from pdf_equilibrium_i_page7_overrides import EQUILIBRIUM_I_PAGE7, EQUILIBRIUM_I_PAGE7_PRINTED_KEYS
from pdf_equilibrium_i_page8_overrides import EQUILIBRIUM_I_PAGE8, EQUILIBRIUM_I_PAGE8_PRINTED_KEYS
from pdf_equilibrium_ii_page9_overrides import EQUILIBRIUM_II_PAGE9, EQUILIBRIUM_II_PAGE9_PRINTED_KEYS
from pdf_equilibrium_ii_page10_overrides import EQUILIBRIUM_II_PAGE10, EQUILIBRIUM_II_PAGE10_PRINTED_KEYS
from pdf_equilibrium_iii_page11_overrides import EQUILIBRIUM_III_PAGE11, EQUILIBRIUM_III_PAGE11_PRINTED_KEYS
from pdf_equilibrium_iii_page12_overrides import EQUILIBRIUM_III_PAGE12, EQUILIBRIUM_III_PAGE12_PRINTED_KEYS
from pdf_equilibrium_iii_page13_overrides import EQUILIBRIUM_III_PAGE13, EQUILIBRIUM_III_PAGE13_PRINTED_KEYS
from pdf_equilibrium_iii_page14_overrides import EQUILIBRIUM_III_PAGE14, EQUILIBRIUM_III_PAGE14_PRINTED_KEYS
from pdf_equilibrium_iii_page15_overrides import EQUILIBRIUM_III_PAGE15, EQUILIBRIUM_III_PAGE15_PRINTED_KEYS
from pdf_equilibrium_iii_page16_overrides import (EQUILIBRIUM_III_PAGE16, EQUILIBRIUM_III_PAGE16_PRINTED_KEYS,
                                                EQUILIBRIUM_III_Q49_CHART)
from pdf_equilibrium_iii_page17_overrides import EQUILIBRIUM_III_PAGE17, EQUILIBRIUM_III_PAGE17_PRINTED_KEYS
from pdf_ionic_i_page2_overrides import IONIC_I_PAGE2, IONIC_I_PAGE2_PRINTED_KEYS
from pdf_ionic_i_page3_overrides import IONIC_I_PAGE3, IONIC_I_PAGE3_PRINTED_KEYS
from pdf_ionic_i_page4_overrides import IONIC_I_PAGE4, IONIC_I_PAGE4_PRINTED_KEYS
from pdf_ionic_i_page5_overrides import IONIC_I_PAGE5, IONIC_I_PAGE5_PRINTED_KEYS
from pdf_ionic_i_page6_overrides import IONIC_I_PAGE6, IONIC_I_PAGE6_PRINTED_KEYS
from pdf_ionic_i_page7_overrides import IONIC_I_PAGE7, IONIC_I_PAGE7_PRINTED_KEYS
from pdf_ionic_i_page8_overrides import IONIC_I_PAGE8, IONIC_I_PAGE8_PRINTED_KEYS
from pdf_ionic_i_page9_overrides import IONIC_I_PAGE9, IONIC_I_PAGE9_PRINTED_KEYS
from pdf_ionic_i_page10_overrides import IONIC_I_PAGE10, IONIC_I_PAGE10_PRINTED_KEYS
from pdf_ionic_i_page11_overrides import IONIC_I_PAGE11, IONIC_I_PAGE11_PRINTED_KEYS
from pdf_ionic_ii_page12_overrides import IONIC_II_PAGE12, IONIC_II_PAGE12_PRINTED_KEYS
from pdf_ionic_ii_page13_overrides import IONIC_II_PAGE13, IONIC_II_PAGE13_PRINTED_KEYS
from pdf_ionic_ii_page14_overrides import IONIC_II_PAGE14, IONIC_II_PAGE14_PRINTED_KEYS
from pdf_ionic_iii_page15_overrides import IONIC_III_PAGE15, IONIC_III_PAGE15_PRINTED_KEYS
from pdf_ionic_iii_page16_overrides import IONIC_III_PAGE16, IONIC_III_PAGE16_PRINTED_KEYS
from pdf_ionic_iii_page17_overrides import IONIC_III_PAGE17, IONIC_III_PAGE17_PRINTED_KEYS
from pdf_ionic_iii_page18_overrides import IONIC_III_PAGE18, IONIC_III_PAGE18_PRINTED_KEYS
from pdf_ionic_iii_page19_overrides import IONIC_III_PAGE19, IONIC_III_PAGE19_PRINTED_KEYS
from pdf_bonding_i_page2_overrides import BONDING_I_PAGE2, BONDING_I_PAGE2_PRINTED_KEYS
from pdf_bonding_i_page3_overrides import BONDING_I_PAGE3, BONDING_I_PAGE3_PRINTED_KEYS
from pdf_bonding_i_page4_overrides import BONDING_I_PAGE4, BONDING_I_PAGE4_PRINTED_KEYS
from pdf_bonding_i_page6_overrides import BONDING_I_PAGE6, BONDING_I_PAGE6_PRINTED_KEYS
from pdf_bonding_i_page7_overrides import (BONDING_I_PAGE7, BONDING_I_PAGE7_PRINTED_KEYS,
                                          BONDING_I_Q89_PANELS)
from pdf_bonding_i_page8_overrides import BONDING_I_PAGE8, BONDING_I_PAGE8_PRINTED_KEYS
from pdf_bonding_i_page9_overrides import BONDING_I_PAGE9, BONDING_I_PAGE9_PRINTED_KEYS
from pdf_bonding_ii_page10_overrides import BONDING_II_PAGE10, BONDING_II_PAGE10_PRINTED_KEYS
from pdf_bonding_ii_page11_overrides import (BONDING_II_PAGE11, BONDING_II_PAGE11_PRINTED_KEYS,
                                            BONDING_II_PAGE11_TABLES)
from pdf_bonding_ii_page12_overrides import (BONDING_II_PAGE12, BONDING_II_PAGE12_PRINTED_KEYS,
                                            BONDING_II_Q34_TABLE)
from pdf_bonding_ii_page13_overrides import (BONDING_II_PAGE13, BONDING_II_PAGE13_PRINTED_KEYS,
                                            BONDING_II_PAGE13_TABLES)
from pdf_bonding_ii_page14_overrides import (BONDING_II_PAGE14, BONDING_II_PAGE14_PRINTED_KEYS,
                                            BONDING_II_PAGE14_PANELS)
from pdf_bonding_ii_page15_overrides import (BONDING_II_PAGE15, BONDING_II_PAGE15_PRINTED_KEYS,
                                            BONDING_II_Q59_TABLE)
from pdf_bonding_ii_page16_overrides import BONDING_II_PAGE16, BONDING_II_PAGE16_PRINTED_KEYS
from pdf_bonding_iii_page17_overrides import BONDING_III_PAGE17, BONDING_III_PAGE17_PRINTED_KEYS
from pdf_bonding_iii_page18_overrides import (BONDING_III_PAGE18, BONDING_III_PAGE18_PRINTED_KEYS,
                                             BONDING_III_Q19_PANELS)
from pdf_bonding_iii_page19_overrides import (BONDING_III_PAGE19, BONDING_III_PAGE19_PRINTED_KEYS,
                                             BONDING_III_Q35_TABLE)
from pdf_bonding_iii_page20_overrides import BONDING_III_PAGE20, BONDING_III_PAGE20_PRINTED_KEYS
from pdf_bonding_iii_page21_overrides import BONDING_III_PAGE21, BONDING_III_PAGE21_PRINTED_KEYS
from pdf_equilibrium_i_page6_overrides import EQUILIBRIUM_I_PAGE6, EQUILIBRIUM_I_PAGE6_PRINTED_KEYS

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
# Publisher indexing stamps vary by book: EM0028, NMC0210, PO113, etc.
# These are not formulae and must never become student-facing choice text.
CODE = re.compile(r'\b[A-Z]{2,3}\d{3,5}\b')
ARTIFACT = re.compile(r'\$//\s*\(\s*1\s*[®+]?|/\(\s*1\s*[®+]?|[\uf020-\uf0ff]|[\uf8e0-\uf8ff]')
# In these six printed rows the diagonal page watermark contributes a slash
# directly after a word/formula rather than on its own line. Each page/choice
# was checked against the source PDF (no slash printed in the answer).
INLINE_WATERMARK_SLASH = {
    ('chemistry-chemical-bonding', 3, 77, 'D'),
    ('chemistry-chemical-equilibrium', 3, 50, 'C'),
    ('chemistry-coordination-compounds', 1, 19, 'D'),
    ('chemistry-coordination-compounds', 3, 18, 'C'),
    ('chemistry-coordination-compounds', 3, 39, 'C'),
    ('chemistry-periodic-table', 1, 75, 'D'),
}
# Exam-year stamps, the next section heading, and a dangling next-question
# marker often follow choice (4) in the source PDF's reading order. Keep those
# in source_transcription, never in a student-facing answer choice.
CHOICE_FOOTER = re.compile(
    r'(?im)(?:^|\n)\s*(?:AIPMT/NEET|(?:RE[- ]?)?AIPMT[- ]?20\d{2}\b|/?\s*(?:Re[- ]?)?NEET\s*'
    r'(?:\(\s*UG\s*\)|[- ](?:UG|I|II)\b)|Odisha\s+NEET\s*\(\s*UG\s*\)'
    r'|EXERCISE[- ](?:I|II|III)\b)[\s\S]*$')
# A new subsection printed immediately after choice (4) is not part of that
# choice. These exact title lines were inspected in the supplied PDF text; do
# not generalize to uppercase chemistry formulae or diagram labels.
SUBSECTION_TITLES = (
    'ABNORMAL COLLIGATIVE PROPERTIES', 'ACID AND BASE',
    'ADDITION & SUBTRACTION, MULTIPLICATION', 'ALGEBRA', 'ANILINE',
    'APPLICATION OF COORDINATION CHEMISTRY', 'APPLICATIONS OF REDOX REACTIONS',
    'BALANCING OF REDOX REACTIONS',
    "BOHR'S ATOMIC MODEL", 'BORON AND CARBON FAMILY',
    'CFT, COLOUR OFTHE COMPLEX AND STABILITY',
    'COLLISION THEORY AND FACTORS', 'COLLIGATIVE PROPERTIES',
    'COMMON AND DERIVED NAME', 'COORDINATE BOND', 'COVALENT BOND :',
    'DIPOLE MOMENT',
    'CROSS PRODUCT', 'DE-BROGLIE CONCEPT AND',
    'DEFINITION & TYPES OF VECTOR', 'DEGREE OF DISSOCIATION AND',
    'ELECTRON AFFINITY', 'EMPIRICAL AND MOLECULAR FORMULA',
    'EQUILIBRIUM AND CHEMICAL PROCESS', 'ETHER', 'EXPLANATION OF WATER',
    'GEOMETRY', 'HALOGEN FAMILY AND INERT GASES', 'HYBRIDISATION',
    'IDEAL AND NON-IDEAL SOLUTIONS', 'ELECTRONEGATIVITY',
    'HYDROLYSIS OF SALTS', 'IONISATION POTENTIAL', 'ISOMERISM',
    'IUPAC - NOMENCLATURE', 'IUPAC NAME', 'LAW OF MASS ACTION',
    'LAWS OF CHEMICAL COMBINATION', "LE-CHATLIER'S PRINCIPLE",
    'MOLECULAR ORBITAL THEORY',
    'NITRO GROUP, CYANIDE & ISOCYANIDE', 'NITROGEN FAMILY',
    'ORGANOMETALLIC COMPOUNDS',
    "OSTWALD'S DILUTION LAW", 'OXYGEN FAMILY', 'PERIOD, GROUP AND BLOCK',
    'PHYSICAL EQUILIBRIUM', 'PSEUDO FIRST ORDER REACTION /',
    'QUANTUM NUMBERS', 'QUESTIONS BASED ON LIMITING REAGENT',
    'QUESTIONS BASED ON STOICHIOMETRY', 'R- OR M-EFFECT',
    'RATE LAW / ORDER / MOLECULARITY',
    'REACTION INTERMEDIATES', 'REDOX REACTIONS', 'RESOLUTION OF VECTOR',
    'SPECTRUM AND SPECTRAL LINES', 'HYPERCONJUGATION',
    'RULES FOR FILLING OF ORBITALS', 'SOLUBILITY (HENRY\'S LAW)',
    'VALENCE BOND THEORY', 'VAPOUR PRESSURE',
    'WEAK FORCES', "WERNER'S THEORY & EAN",
)
SUBSECTION_FOOTER = re.compile(
    r'\n\s*/?\s*(?:' + '|'.join(re.escape(title) for title in SUBSECTION_TITLES)
    + r')\s*(?:\n|$)[\s\S]*$')
MATH_TOKEN = re.compile(r'(?<![A-Za-z\\])(?:\d+(?:\.\d+)?\s*[×]\s*10\s*[−–-]?\s*\d+|(?:[A-Z][a-z]?\d*)+|⇌|→|→|×|Ω|θ|Δ|λ)(?![a-z])')
ELEMENTS = set('H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Ag Sn I Xe Pt Au Hg Pb'.split())
# Small vector arrows fall below the automatic drawing-size threshold. This
# geometry was checked against page 10 of the physics source (zero text outside).
MANUAL_FIGURES = {
 ('physics-basic-mathematics-and-vectors', 3, 3): [(135, 304, 204, 348)],
 # Exercise II Q3 triangle is vector-only artwork, absent from bitmap detection.
 ('physics-basic-mathematics-and-vectors', 2, 3): [(126, 406.5, 210, 487)],
 ('chemistry-atomic-structure', 1, 113): [(365,228,420,257),(365,263,420,292),(365,299,420,328),(365,334,420,364)],
 ('chemistry-classification-and-nomenclature', 2, 13): [(375,285,469,337)],
 ('chemistry-atomic-structure', 1, 117): [(438,661,514,679)],
 ('chemistry-haloalkanes-and-haloarenes', 2, 16): [(87,335,163,357),(184,331,261,357),(92,361,144,403)],
 ('chemistry-classification-and-nomenclature', 1, 37): [(168,412,270,438)],
 ('chemistry-alcohols-phenols-and-ethers',2,12): [(346,637,497,686)],
 ('chemistry-amines',3,4): [(330,103,538,143)],
 ('chemistry-classification-and-nomenclature',1,32): [(331,477,505,532)],
 ('chemistry-classification-and-nomenclature',2,3): [(75,455,270,501)],
 ('chemistry-classification-and-nomenclature',2,9): [(110,267,229,311)],
 ('chemistry-classification-and-nomenclature',3,13): [(76,397,151,443)],
 ('chemistry-coordination-compounds',3,7): [(345,128,415,175),(345,175,414,223),(345,224,414,271),(345,272,415,318)],
 ('chemistry-coordination-compounds',3,61): [(83,227,243,278)],
 ('chemistry-haloalkanes-and-haloarenes',3,19): [(330,548,516,692)],
 ('chemistry-reaction-mechanism',2,22): [(332,592,538,686)],
 ('chemistry-amines',3,38): [(140,74,264,157)],
 ('chemistry-atomic-structure',1,71): [ATOMIC_I_LEVEL_DIAGRAMS[71]],
 ('chemistry-atomic-structure',3,36): [(110,116,223,174)],
 ('chemistry-classification-and-nomenclature',1,10): [(409,468,456,523)],
 ('chemistry-classification-and-nomenclature',1,33): [(329,625,390,689)],
 ('chemistry-classification-and-nomenclature',1,34): [(160,75,238,127)],
 ('chemistry-classification-and-nomenclature',1,38): [(125,533,208,589)],
 ('chemistry-classification-and-nomenclature',1,41): [(425,210,482,247)],
 ('chemistry-classification-and-nomenclature',2,6): [(329,441,404,488)],
 ('chemistry-classification-and-nomenclature',2,14): [(350,490,458,537)],
 ('chemistry-classification-and-nomenclature',3,3): [(89,298,207,435)],
 ('chemistry-classification-and-nomenclature',3,7): [(428,227,494,268)],
 ('chemistry-classification-and-nomenclature',3,12): [(73,231,183,282)],
 ('chemistry-classification-and-nomenclature',3,14): [(169,564,223,634)],
 ('chemistry-classification-and-nomenclature',3,15): [(393,88,453,141)],
 ('chemistry-classification-and-nomenclature',3,17): [(403,389,502,445)],
 ('chemistry-haloalkanes-and-haloarenes',2,12): [(346,279,390,298),(346,295,415,320),(345,316,400,347)],
 ('chemistry-haloalkanes-and-haloarenes',3,10): [(66,75,145,112)],
 ('chemistry-periodic-table',1,71): [(99,120,242,197)],
 ('chemistry-classification-and-nomenclature',1,18): [(76,655,190,685)],
 ('chemistry-classification-and-nomenclature',1,26): [(76,386,223,421)],
 ('chemistry-classification-and-nomenclature',1,31): [(432,314,544,358)],
 ('chemistry-classification-and-nomenclature',1,45): [(331,659,381,689)],
 ('chemistry-classification-and-nomenclature',3,9): [(331,509,460,540)],
 ('chemistry-classification-and-nomenclature',3,10): [(425,653,501,687)],
 ('chemistry-reaction-mechanism',3,28): [(388,75,450,103)],
 ('chemistry-haloalkanes-and-haloarenes',1,24): [(68,75,165,137)],
 ('chemistry-haloalkanes-and-haloarenes',3,9): [(331,665,410,720)],
 ('chemistry-reaction-mechanism',1,10): [(332,590,473,628)],
 ('chemistry-reaction-mechanism',3,8): [(331,632,417,671)],
}
# Source-PDF visual review: these questions print letter-labelled compounds in
# the stem, with text-only numbered answer choices. Do not assign those figures
# to answers based on how close they happen to be to an option marker.
STEM_ONLY_LABELLED_FIGURES = {
 ('chemistry-chemical-bonding',1,14),  # numbered chain is in the stem, not choice (1)
 ('chemistry-classification-and-nomenclature',1,17),
 ('chemistry-classification-and-nomenclature',1,20),
 ('chemistry-classification-and-nomenclature',1,49),
 ('chemistry-haloalkanes-and-haloarenes',1,16),
 ('chemistry-haloalkanes-and-haloarenes',3,5),
 ('chemistry-reaction-mechanism',1,44),
 ('chemistry-reaction-mechanism',1,52),
}
# Individual bitmap fragments omit substituents or merge neighbouring molecules
# for these source-verified diagrams. Crop the entire labelled structure panel
# (not its question text or the numbered answers). Halo III Q5 continues at the
# top of the next column on the same PDF page; keep (a,b) before (c,d).
STEM_STRUCTURE_PANELS = {
 # Alcohols III Q15: the reaction occupies the stem; four separate product
 # pairs occupy answer rows. Each crop preserves its complete formula and Br.
 ('chemistry-alcohols-phenols-and-ethers',3,15): [
     (0, (63, 169.5, 280, 257)), (0, (90, 271, 285, 325)),
     (0, (90, 327, 285, 382)), (0, (90, 382, 285, 436)),
     (0, (90, 438, 285, 495))],
 # Exercise II p.13 Q13: the five printed orbital boxes belong together in
 # choice C. Automatic vector components each clip a different atom/arrow.
 ('chemistry-atomic-structure',2,13): [(0, (96, 186, 240, 225))],
 # Exercise III p.17 Q25: keep the three transition arrows and level labels
 # together in the stem, never on choice A's text card.
 ('chemistry-atomic-structure',3,25): [(0, (193, 104, 271, 154))],
 ('chemistry-classification-and-nomenclature',1,17): [(0, CLASSIFICATION_I_PAGE3_PANELS[17][0])],
 ('chemistry-classification-and-nomenclature',1,20): [(0, CLASSIFICATION_I_PAGE3_PANELS[20][0])],
 ('chemistry-classification-and-nomenclature',1,49): [(0, (62, 354, 267, 468))],
 ('chemistry-haloalkanes-and-haloarenes',3,5): [(0, (61, 718, 269, 773)), (0, (306, 98, 549, 176))],
 ('chemistry-reaction-mechanism',1,44): [(0, (326, 641, 548, 697))],
 ('chemistry-reaction-mechanism',1,52): [(0, (327, 675, 557, 723))],
}
# PDF-checked whole reaction/answer rows. Automatic sorted text interleaves
# substituents, charges, arrows and products across these layouts; vector
# detection emits incomplete fragments. Clip INSIDE the answer-number gutter
# (left edge 89/345), without neighbouring rows. Each row is one option image.
# Coordinates are PDF points on the recorded question page.
REACTION_ROW_PANELS = {
 ('chemistry-haloalkanes-and-haloarenes',1,20): [
     (345, 101, 554, 166), (345, 166, 554, 194),
     (345, 193, 554, 213), (345, 213, 554, 278)],
 ('chemistry-amines',2,23): [
     (347, 347, 550, 432), (345, 432, 550, 506),
     (345, 505, 550, 585), (345, 585, 550, 672),
     (345, 672, 550, 751)],
 ('chemistry-amines',3,30): [
     (328, 113, 551, 190), (345, 193, 551, 245),
     (345, 245, 551, 287), (345, 290, 551, 340),
     (345, 340, 551, 402)],
 ('chemistry-alcohols-phenols-and-ethers',2,15): [
     (331, 106, 551, 163), (345, 168, 551, 222),
     (345, 226, 551, 280), (345, 283, 551, 338),
     (345, 342, 551, 396)],
 ('chemistry-haloalkanes-and-haloarenes',3,12): [
     (88, 263, 285, 309), (88, 309, 285, 355),
     (88, 355, 285, 400), (88, 400, 285, 453)],
 ('chemistry-reaction-mechanism',1,21): [
     (345, 202, 429, 273), (459, 202, 550, 273),
     (345, 273, 429, 345), (459, 273, 550, 345)],
 ('chemistry-alcohols-phenols-and-ethers',1,32): [
     (89, 579, 281, 635), (89, 635, 281, 679),
     (89, 679, 281, 708), (89, 708, 281, 754)],
 ('chemistry-amines',3,26): [
     (65, 74, 278, 100), (89, 115, 246, 158),
     (89, 159, 246, 196), (89, 198, 246, 216),
     (89, 217, 246, 254)],
 ('chemistry-amines',3,12): [
     (88, 452, 287, 542), (88, 545, 287, 638),
     (88, 638, 297, 686), (88, 687, 287, 752)],
 ('chemistry-reaction-mechanism',1,29): [
     (345, 104, 440, 135), (459, 104, 550, 135),
     (345, 135, 440, 169), (459, 135, 550, 169)],
 ('chemistry-reaction-mechanism',1,54): [
     (88, 177.2, 188, 206), (202, 177.2, 290, 199),
     (88, 206, 188, 251), (202, 198, 290, 251)],
 ('chemistry-amines',3,14): [
     (345, 206, 550, 260), (345, 260, 550, 312),
     (345, 312, 550, 364), (345, 364, 500, 378)],
}
REACTION_ROW_STEMS = {
 ('chemistry-haloalkanes-and-haloarenes',1,20): 'Which reaction gives elimination as a major product?',
 ('chemistry-amines',2,23): 'The product formed from the following reaction sequence is',
 ('chemistry-amines',3,30): 'In a reaction of aniline a coloured product C was obtained.',
 ('chemistry-alcohols-phenols-and-ethers',2,15): 'The major products formed in the following reaction are',
 ('chemistry-haloalkanes-and-haloarenes',3,12): 'Which of the following $\\mathrm{S}_\\mathrm{N}2$ reactions is the slowest?',
 ('chemistry-reaction-mechanism',1,21): 'Most stable carbocation is :-',
 ('chemistry-alcohols-phenols-and-ethers',1,32): 'Oxonium ion of ether has the structure :-',
 ('chemistry-amines',3,26): "Product 'B' in the following reaction sequence is :-",
 ('chemistry-amines',3,12): 'Which of following is not correct match?',
 ('chemistry-reaction-mechanism',1,29): 'Which of the following is most stable carbocation:-',
 ('chemistry-reaction-mechanism',1,54): 'Which of the following is least stable :–',
 ('chemistry-amines',3,14): 'Which of following is insoluble in alkali?',
}

STEM_ONLY_MANUAL_FIGURES = {
 ('chemistry-solutions', 3, 54),
 ('chemistry-chemical-equilibrium', 3, 49),
 ('chemistry-atomic-structure', 3, 25),
 ('chemistry-classification-and-nomenclature', 2, 13),
 ('chemistry-alcohols-phenols-and-ethers', 3, 4),
 ('chemistry-atomic-structure', 1, 117),
 ('chemistry-haloalkanes-and-haloarenes', 2, 16),
 ('chemistry-classification-and-nomenclature', 1, 37),
 ('chemistry-amines',3,4),
 ('chemistry-classification-and-nomenclature',1,32),
 ('chemistry-classification-and-nomenclature',2,3),
 ('chemistry-classification-and-nomenclature',2,9),
 ('chemistry-classification-and-nomenclature',3,13),
 ('chemistry-coordination-compounds',3,61),
 ('chemistry-haloalkanes-and-haloarenes',3,19),
 ('chemistry-reaction-mechanism',2,22),
 ('chemistry-amines',3,38),
 ('chemistry-atomic-structure',1,71),
 ('chemistry-atomic-structure',3,36),
 ('chemistry-classification-and-nomenclature',1,10),
 ('chemistry-classification-and-nomenclature',1,33),
 ('chemistry-classification-and-nomenclature',1,34),
 ('chemistry-classification-and-nomenclature',1,38),
 ('chemistry-classification-and-nomenclature',1,41),
 ('chemistry-classification-and-nomenclature',2,6),
 ('chemistry-classification-and-nomenclature',2,14),
 ('chemistry-classification-and-nomenclature',3,3),
 ('chemistry-classification-and-nomenclature',3,7),
 ('chemistry-classification-and-nomenclature',3,12),
 ('chemistry-classification-and-nomenclature',3,14),
 ('chemistry-classification-and-nomenclature',3,15),
 ('chemistry-classification-and-nomenclature',3,17),
 ('chemistry-haloalkanes-and-haloarenes',3,10),
 ('chemistry-periodic-table',1,71),
 ('chemistry-classification-and-nomenclature',1,18),
 ('chemistry-classification-and-nomenclature',1,26),
 ('chemistry-classification-and-nomenclature',1,31),
 ('chemistry-classification-and-nomenclature',1,45),
 ('chemistry-classification-and-nomenclature',3,9),
 ('chemistry-classification-and-nomenclature',3,10),
 ('chemistry-reaction-mechanism',3,28),
 ('chemistry-haloalkanes-and-haloarenes',1,24),
 ('chemistry-haloalkanes-and-haloarenes',3,9),
 ('chemistry-reaction-mechanism',1,10),
 ('chemistry-reaction-mechanism',3,8),
}
# OCR raised two true-positive option-number intrusions. These tight page-space
# bounds were visually checked: retain structure labels, omit the option marker.
# Visual-only answer choices missed by the conservative vector-path classifier.
# Values are the top reach, in PDF points, of diagrams above their printed
# choice labels; each crop stops before the next choice and omits its marker.
VISUAL_OPTION_TOP = {
    ('chemistry-amines', 2, 16): 37,
    ('chemistry-amines', 2, 21): 37,
    ('chemistry-atomic-structure', 1, 32): 27,
    ('chemistry-atomic-structure', 1, 44): 18,
    ('chemistry-atomic-structure', 1, 112): 5,
    ('chemistry-periodic-table', 3, 8): 16,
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
 ('chemistry-alcohols-phenols-and-ethers',2,12): [None,'',None,'All of these'],
 ('chemistry-classification-and-nomenclature',1,32): [None,None,None,'3–Ethyl–2,5,5–trimethylhept-2-ene'],
 ('chemistry-classification-and-nomenclature',2,3): [None,None,None,'18 sigma bonds and 2 pi-bonds'],
 ('chemistry-classification-and-nomenclature',2,9): [None,None,None,'8, 5'],
 ('chemistry-classification-and-nomenclature',3,13): [None,None,None,'1–Keto–2–carbethoxycyclopentanone'],
 ('chemistry-coordination-compounds',3,7): ['','','',''],
 ('chemistry-haloalkanes-and-haloarenes',2,12): [None,'','',''],
 ('chemistry-reaction-mechanism',2,21): [None,None,None,'only (a)'],
 ('chemistry-purification-and-analysis',2,6): ['','','',''],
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
 # Source-page comparisons: sorted PDF text had collapsed neighboring fractions
 # and diagrams into the same choice. Keep original spelling, math and keys.
 ('chemistry-chemical-equilibrium',1,27): [r'$\frac K2$','$K$',r'$K^2$',r'$\frac1K$'],
 ('chemistry-chemical-equilibrium',1,50): ['$4$','$1$',r'$\sqrt2$',r'$\sqrt4$'],
 ('chemistry-chemical-equilibrium',2,4): ['$K$',r'$K^2$',r'$K^{1/2}$',r'$\frac12K$'],
 ('chemistry-chemical-equilibrium',3,25): ['$41$',r'$\sqrt{41}$','$20.5$',r'$\sqrt{\frac1{41}}$'],
 ('chemistry-chemical-kinetics',1,69): [r'$\frac K{2.303}\log\frac43$',r'$\frac{2.303}K\log 3$',r'$\frac{2.303}K\log\frac34$',r'$\frac{2.303}K\log\frac43$'],
 ('chemistry-chemical-kinetics',3,23): [r'$\frac{2000}{2.303}\,\mathrm K$','$2000 K$',r'$\frac{1000}{2.303}\,\mathrm K$','$1000 K$'],
 ('chemistry-chemical-kinetics',3,26): [r'$k=\frac{2.303}{10}\log\frac{120}{100}$',r'$k=\frac{2.303}{10}\log\frac{100}{20}$',r'$k=\frac{2.303}{10}\log\frac{100}{80}$',r'$k=\frac{2.303}{10}\log\frac{100}{120}$'],
 ('chemistry-periodic-table',3,8): ['', '', '', ''],
 ('chemistry-amines',1,22): [r'$[\mathrm{C}_6\mathrm{H}_5-\mathrm N=\overset{+}{\mathrm N}]\mathrm{Cl}^{-}$',r'$[\mathrm{C}_6\mathrm{H}_5\mathrm N_2]^{+}\mathrm{Cl}^{-}$',r'$[\mathrm{C}_6\mathrm{H}_5-\overset{+}{\mathrm N}\equiv\mathrm N]\mathrm{Cl}^{-}$',r'$[\mathrm{C}_6\mathrm{H}_5-\mathrm N\equiv\overset{+}{\mathrm N}]\mathrm{Cl}^{-}$'],
 ('chemistry-solutions',1,80): ['1','2','3',r'$\frac{1}{3}$'],  # p.7 reviewed stem/choices
 ('chemistry-solutions',2,8): [r'$\frac{d\ln G}{dT^2}=\frac{\Delta H_v}{RT^2}$',r'$\frac{d\ln P}{dT}=-\frac{\Delta H_v}{RT}$',r'$\frac{d\ln P}{dT^2}=-\frac{\Delta H_v}{T^2}$',r'$\frac{d\ln P}{dT}=\frac{\Delta H_v}{RT^2}$'],
 ('chemistry-solutions',3,40): [r'$\alpha=\frac{x+y-1}{i-1}$',r'$\alpha=\frac{x+y+1}{i-1}$',r'$\alpha=\frac{i-1}{x+y-1}$',r'$\alpha=\frac{i-1}{x+y+1}$'],
 ('chemistry-mole-concept',1,62): [r'$\frac n2\,\mathrm g$','$100 g$',r'$\frac{100}n\,\mathrm g$',r'$100n\,\mathrm g$'],
 ('chemistry-atomic-structure',1,44): ['', '', '', ''],
 ('chemistry-atomic-structure',1,65): [r'$\frac{5R}{36}\,\mathrm{cm}^{-1}$',r'$\frac{3R}{4}\,\mathrm{cm}^{-1}$',r'$\frac{7R}{144}\,\mathrm{cm}^{-1}$',r'$\frac{9R}{400}\,\mathrm{cm}^{-1}$'],
 ('chemistry-atomic-structure',1,112): ['', '', '', ''],
 ('chemistry-atomic-structure',1,113): ['[He]', '[He]', '[He]', '[He]'],
 ('chemistry-atomic-structure',1,117): [None,None,None,r'$(n+\ell)$ rule'],
 ('chemistry-classification-and-nomenclature',2,13): [None,None,None,'1-bromo-5-chloro-4-methylhexan-3-ol'],
 ('chemistry-atomic-structure',3,33): [r'$\ell=\frac{m+1}{2}$',r'$\ell=\frac{m-1}{2}$',r'$\ell=\frac{2m+1}{2}$',r'$\ell=\frac{2m-1}{2}$'],
 ('physics-basic-mathematics-and-vectors',1,39): [r'$\frac{\sqrt3}{2}|\vec A|$',r'$|\vec A|$',r'$\sqrt2|\vec A|$',r'$\sqrt3|\vec A|$'],
 ('physics-basic-mathematics-and-vectors',1,56): [r'$\cos^{-1}(5/12)$',r'$\cos^{-1}(5/13)$',r'$\cos^{-1}(12/13)$',r'$\cos^{-1}(2/13)$'],
 ('physics-basic-mathematics-and-vectors',1,61): [r'$\frac12(\hat j+\hat i)$',r'$\frac32(\hat j+\hat i)$',r'$\frac52(\hat j+\hat i)$',r'$\frac72(\hat j+\hat i)$'],
 ('physics-basic-mathematics-and-vectors',1,63): [r'$\vec A\cdot\vec B$',r'$\hat A\cdot\vec B$',r'$\vec B\cdot\hat A$',r'$\hat A\cdot\hat B$'],
 ('physics-basic-mathematics-and-vectors',2,1): [r'$t=0$',r'$t=\frac{\pi}{4\omega}$',r'$t=\frac{\pi}{2\omega}$',r'$t=\frac{\pi}{\omega}$'],
 ('physics-basic-mathematics-and-vectors',3,2): [r'$\frac72\,\mathrm{m/s}$',r'$\frac92\,\mathrm{m/s}$','$4 m/s$','$5 m/s$'],
 ('physics-basic-mathematics-and-vectors',3,11): [r'$\frac12\hat i+\frac{\sqrt3}2\hat j$',r'$\frac{\sqrt3}2\hat i+\frac12\hat j$',r'$\frac{\sqrt2}3\hat i+\frac1{\sqrt3}\hat j$','None of these'],
}
# Rate-law fractions on Chemical Kinetics I page 2 are laid out vertically.
# Sorted text strands numerator/denominator glyphs in the stem or a neighbour's
# choice. All nine rows are compared against the printed page and p.11 key,
# including the source's signs and coefficients (do not silently correct them).
KINETICS_PAGE2_PRINTED_KEYS = 'AACCADAAB'
KINETICS_SOURCE_MATH = {
    1: (
        'Consider the chemical reaction : $\\mathrm{N_2(g)+3H_2(g)\\rightarrow2NH_3(g)}$. '
        'The rate of this reaction can be expressed in terms of concentration of '
        '$\\mathrm{N_2(g)}$, $\\mathrm{H_2(g)}$ or $\\mathrm{NH_3(g)}$. '
        'Identify the correct relationship amongst the rate expressions.',
        [r'$\mathrm{Rate}=-\frac{d[\mathrm{N}_2]}{dt}=-\frac13\frac{d[\mathrm{H}_2]}{dt}=\frac12\frac{d[\mathrm{NH}_3]}{dt}$',
         r'$\mathrm{Rate}=-\frac{d[\mathrm{N}_2]}{dt}=-3\frac{d[\mathrm{H}_2]}{dt}=2\frac{d[\mathrm{NH}_3]}{dt}$',
         r'$\mathrm{Rate}=\frac{d[\mathrm{N}_2]}{dt}=\frac13\frac{d[\mathrm{H}_2]}{dt}=\frac12\frac{d[\mathrm{NH}_3]}{dt}$',
         r'$\mathrm{Rate}=-\frac{d[\mathrm{N}_2]}{dt}=-\frac{d[\mathrm{H}_2]}{dt}=\frac{d[\mathrm{NH}_3]}{dt}$'],
    ),
    2: (
        'In the formation of sulphur trioxide by the contact process '
        '$2\\mathrm{SO_2(g)}+\\mathrm{O_2(g)}\\rightarrow2\\mathrm{SO_3(g)}$; '
        'the rate of reaction is expressed as '
        '$-\\frac{d[\\mathrm{O}_2]}{dt}=2.5\\times10^{-4}\\,\\mathrm{mol\\,L^{-1}\\,s^{-1}}$. '
        'The rate of disappearance of $\\mathrm{SO_2}$ will be',
        [r'$5\times10^{-4}\,\mathrm{mol\,L^{-1}\,s^{-1}}$',
         r'$-2.25\times10^{-4}\,\mathrm{mol\,L^{-1}\,s^{-1}}$',
         r'$3.75\times10^{-4}\,\mathrm{mol\,L^{-1}\,s^{-1}}$',
         r'$50.0\times10^{-4}\,\mathrm{mol\,L^{-1}\,s^{-1}}$'],
    ),
    3: (
        "In a catalytic reaction involving the formation of ammonia by Haber's process "
        r'$\mathrm{N_2+3H_2\rightarrow2NH_3}$, the rate of appearance of '
        r'$\mathrm{NH_3}$ was measured as '
        r'$2.5\times10^{-4}\,\mathrm{mole\,L^{-1}\,s^{-1}}$. '
        'The rate of disappearance of $\mathrm{H_2}$ will be –',
        [r'$2.5\times10^{-4}\,\mathrm{mol\,L^{-1}\,s^{-1}}$',
         r'$1.25\times10^{-4}\,\mathrm{mol\,L^{-1}\,s^{-1}}$',
         r'$3.75\times10^{-4}\,\mathrm{mol\,L^{-1}\,s^{-1}}$',
         r'$5\times10^{-4}\,\mathrm{mol\,L^{-1}\,s^{-1}}$'],
    ),
    4: (
        'Which of the following statement is correct for a reaction '
        '$X+2Y\\rightarrow\\mathrm{Product\,(P)}$',
        ['The rate of disappearance of X = twice the rate of disappearance of Y.',
         'The rate of disappearance of X = $\\frac12$ rate of appearance of product (P)',
         'The rate of appearance of product (P) = $\\frac12$ the rate of disappearance of Y',
         'The rate of appearance of product (P) = $\\frac12$ the rate of disappearance of X'],
    ),
    5: (
        'For the reaction, $\\mathrm{N_2O_5}\\rightarrow2\\mathrm{NO_2}+\\frac12\\mathrm{O_2}$ '
        'Given $-\\frac{d[\\mathrm{N_2O_5}]}{dt}=K_1[\\mathrm{N_2O_5}]$, '
        '$\\frac{d[\\mathrm{NO_2}]}{dt}=K_2[\\mathrm{N_2O_5}]$, '
        '$\\frac{d[\\mathrm{O_2}]}{dt}=K_3[\\mathrm{N_2O_5}]$. '
        'The relation between $K_1$, $K_2$ and $K_3$ is –',
        [r'$2K_1=K_2=4K_3$', r'$K_1=K_2=K_3$', r'$2K_1=4K_2=K_3$', 'None'],
    ),
    6: (
        r'Rate of formation of $\mathrm{SO_3}$ according to the reaction '
        r'$2\mathrm{SO_2}+\mathrm{O_2}\rightarrow2\mathrm{SO_3}$ is '
        r'$1.6\times10^{-3}\,\mathrm{kg\,L^{-1}\,min^{-1}}$. '
        r'Hence rate of decomposition of $\mathrm{SO_2}$ is :–',
        [r'$1.6\times10^{-3}\,\mathrm{kg\,L^{-1}\,min^{-1}}$',
         r'$8.0\times10^{-4}\,\mathrm{kg\,L^{-1}\,min^{-1}}$',
         r'$3.2\times10^{-3}\,\mathrm{kg\,L^{-1}\,min^{-1}}$',
         r'$1.28\times10^{-3}\,\mathrm{kg\,L^{-1}\,min^{-1}}$'],
    ),
    7: (
        r'For a general chemical change $2A+3B\rightarrow$ products, '
        r'the rate of disappearance of A is $r_1$ and of B is $r_2$. '
        r'The rates $r_1$ and $r_2$ are related as :–',
        [r'$3r_1=2r_2$', r'$r_1=r_2$', r'$2r_1=3r_2$', r'$r_1^2=2r_2^2$'],
    ),
    8: (
        'For the reaction $2A+B\\rightarrow3C+D$. '
        'Which of the following does not express the reaction rate ?', None,
    ),
    9: (
        'Consider the reaction $\\mathrm{N_2(g)+3H_2(g)\\rightarrow2NH_3(g)}$. '
        'The correct equality relationship between '
        '$\\frac{d[\\mathrm{NH_3}]}{dt}$ and $-\\frac{d[\\mathrm{H_2}]}{dt}$ is :',
        [r'$\frac{d[\mathrm{NH_3}]}{dt}=-\frac13\frac{d[\mathrm{H_2}]}{dt}$',
         r'$+\frac{d[\mathrm{NH_3}]}{dt}=-\frac23\frac{d[\mathrm{H_2}]}{dt}$',
         r'$+\frac{d[\mathrm{NH_3}]}{dt}=-\frac32\frac{d[\mathrm{H_2}]}{dt}$',
         r'$\frac{d[\mathrm{NH_3}]}{dt}=-\frac{d[\mathrm{H_2}]}{dt}$'],
    ),
}
# PDF-coordinate y limits for four choice diagrams on pages where consecutive
# diagrams overlap the choice-label baselines. Each row was compared to page.
VISUAL_CHOICE_ROWS = {
 ('chemistry-amines',2,21): [(593,670),(593,670),(677,749),(677,749)],
 ('chemistry-haloalkanes-and-haloarenes',1,29): [(318,370),(318,370),(379,442),(379,442)],
 ('chemistry-reaction-mechanism',2,27): [(368,406),(368,406),(407,441),(407,441)],
 # Keep Q131's upper stem-descenders (ending at PDF y=86.1) out of choice A.
 ('chemistry-atomic-structure',1,131): [(88,129),(136,178),(187,229),(237,280)],
 ('chemistry-atomic-structure',1,44): [(654,702),(654,702),(707,755),(707,755)],
 ('chemistry-atomic-structure',1,112): [(124,143),(124,143),(147,166),(147,166)],
 ('chemistry-periodic-table',3,8): [(460,508),(460,508),(518,564),(518,564)],
 ('chemistry-chemical-bonding',3,66): [(107,151),(107,151),(154,207),(154,207)],
 ('chemistry-classification-and-nomenclature',1,51): [(280,328),(280,328),(329,378),(329,378)],
 ('chemistry-classification-and-nomenclature',2,5): [(160,194),(199,238),(241,323),(328,365)],
 ('chemistry-classification-and-nomenclature',3,28): [(123,164),(123,164),(166,209),(166,209)],
}
CROP_OVERRIDES = {
    # Keep all six atom labels above the bond chain and the C²—C³ suffix.
    ('chemistry-chemical-bonding', 1, 14, 1): (332, 685, 543, 708),
    ('chemistry-haloalkanes-and-haloarenes', 2, 17, 2): (345.3, 151, 426, 187),
    ('chemistry-reaction-mechanism', 3, 9, 1): (191, 113.5, 245, 136.5),
    # p.2 Q9 answer D: include the raised carbanion charge and lower methyl.
    ('chemistry-reaction-mechanism', 1, 9, 2): (461.5, 487.5, 536, 529),
    ('chemistry-reaction-mechanism', 1, 35, 2): REACTION_I_Q35_B,
    # Haloalkanes I Q16 (d): the narrow auto-bitmap crops off both methyl groups.
    ('chemistry-haloalkanes-and-haloarenes', 1, 16, 3): (204.8, 310.5, 277.2, 370.2),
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
    # GC0062 is fused to the last formula in Reaction Mechanism III Q19 by the
    # publisher's PDF text stream, so a word-boundary-only stamp filter misses it.
    text = text.replace('GC0062', '')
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
    # References to earlier numbered choices inside a choice are not new answer
    # labels: e.g. "(3) Both (1) and (2)". Mask only the internal pair while
    # finding offsets; slice the original text so its wording stays verbatim.
    masked = re.sub(r'\([1-4]\)\s*(?:and|&|or)\s*\([1-4]\)',
                    lambda m: re.sub(r'\(([1-4])\)', r'{\1}', m.group()), text, flags=re.I)
    matches = list(OPTION.finditer(masked))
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
            # Some numbered items are reaction-step annotations (Haloalkanes II
            # Q5) or a five-entry matching column (Alcohols III Q4), not the
            # four answer choices. Locate the actual answer block on its PDF page.
            if (slug, sec, num) == ('chemistry-haloalkanes-and-haloarenes', 2, 5):
                choice_source = raw[raw.index('X and Y are :'):]
            if (slug, sec, num) == ('chemistry-alcohols-phenols-and-ethers', 3, 4):
                choice_source = raw[raw.index('(5) Rearrangement reaction') + len('(5) Rearrangement reaction'):]
            stem, opts = split_options(choice_source)
            if (slug, sec, num) == ('chemistry-haloalkanes-and-haloarenes', 2, 5):
                stem = ('In the reaction '
                        '$\\mathrm{HC{\\equiv}CH}\\xrightarrow[(2)\\,\\mathrm{CH_3CH_2Br}]{(1)\\,\\mathrm{NaNH_2/liq.NH_3}} X '
                        '\\xrightarrow[(2)\\,\\mathrm{CH_3CH_2Br}]{(1)\\,\\mathrm{NaNH_2/liq.NH_3}} Y$. '
                        'X and Y are :')
            if (slug, sec, num) == ('chemistry-alcohols-phenols-and-ethers', 3, 4):
                stem = ('In following two columns :\nColumn-I\n'
                        '(a) CH3–CH2–Br + HS– → CH3–CH2–SH + Br–\n'
                        '(b) Reaction shown in the first figure below.\n'
                        '(c) CH3–CH2–Br + –OH → CH2=CH2+H2O + Br–\n'
                        '(d) (CH3)3C–CH2–OH + H–Br → (CH3)2CBrCH2–CH3 + H2O\n'
                        '(e) Reaction shown in the second figure below.\n'
                        'Column-II\n(1) Nucleophilic substitution\n(2) Elimination\n'
                        '(3) Electrophilic substitution\n(4) Electrophilic additon\n'
                        '(5) Rearrangement reaction')
            if slug == 'chemistry-solutions' and sec == 1 and num in SOLUTIONS_I_PAGE2_REPAIRS:
                assert pi + 1 == 2 and keys[sec][num] == SOLUTIONS_I_PAGE2_PRINTED_KEYS[num-1]
                stem, source_options = SOLUTIONS_I_PAGE2_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-solutions' and sec == 1 and num in SOLUTIONS_I_PAGE3_REPAIRS:
                assert pi + 1 == 3 and keys[sec][num] == SOLUTIONS_I_PAGE3_PRINTED_KEYS[num-19]
                stem, source_options = SOLUTIONS_I_PAGE3_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-solutions' and sec == 1 and num in SOLUTIONS_I_PAGE4_REPAIRS:
                assert pi + 1 == 4 and keys[sec][num] == SOLUTIONS_I_PAGE4_PRINTED_KEYS[num-32]
                stem, source_options = SOLUTIONS_I_PAGE4_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-solutions' and sec == 1 and num in SOLUTIONS_I_PAGE5_REPAIRS:
                assert pi + 1 == 5 and keys[sec][num] == SOLUTIONS_I_PAGE5_PRINTED_KEYS[num-45]
                stem, source_options = SOLUTIONS_I_PAGE5_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-solutions' and sec == 1 and num in SOLUTIONS_I_PAGE6_REPAIRS:
                assert pi + 1 == 6 and keys[sec][num] == SOLUTIONS_I_PAGE6_PRINTED_KEYS[num-59]
                stem, source_options = SOLUTIONS_I_PAGE6_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-solutions' and sec == 1 and num in SOLUTIONS_I_PAGE7_REPAIRS:
                assert pi + 1 == 7 and keys[sec][num] == SOLUTIONS_I_PAGE7_PRINTED_KEYS[num-73]
                stem, source_options = SOLUTIONS_I_PAGE7_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-solutions' and sec == 1 and num in SOLUTIONS_I_PAGE8_REPAIRS:
                assert pi + 1 == 8 and keys[sec][num] == SOLUTIONS_I_PAGE8_PRINTED_KEYS[num-88]
                stem, source_options = SOLUTIONS_I_PAGE8_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-solutions' and sec == 1 and num in SOLUTIONS_I_PAGE9_REPAIRS:
                assert pi + 1 == 9 and keys[sec][num] == SOLUTIONS_I_PAGE9_PRINTED_KEYS[num-103]
                stem, source_options = SOLUTIONS_I_PAGE9_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-solutions' and sec == 2 and num in SOLUTIONS_II_PAGE10_REPAIRS:
                assert pi + 1 == 10 and keys[sec][num] == ''.join(SOLUTIONS_II_PRINTED_KEY_ROWS)[num-1]
                stem, source_options = SOLUTIONS_II_PAGE10_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-solutions' and sec == 2 and num in SOLUTIONS_II_PAGE11_REPAIRS:
                assert pi + 1 == 11 and keys[sec][num] == ''.join(SOLUTIONS_II_PRINTED_KEY_ROWS)[num-1]
                stem, source_options = SOLUTIONS_II_PAGE11_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-solutions' and sec == 2 and num in SOLUTIONS_II_PAGE12_REPAIRS:
                assert pi + 1 == 12 and keys[sec][num] == ''.join(SOLUTIONS_II_PRINTED_KEY_ROWS)[num-1]
                stem, source_options = SOLUTIONS_II_PAGE12_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-solutions' and sec == 3 and num in SOLUTIONS_III_PAGE13_REPAIRS:
                assert pi + 1 == 13 and keys[sec][num] == ''.join(SOLUTIONS_III_PRINTED_KEY_ROWS)[num-1]
                stem, source_options = SOLUTIONS_III_PAGE13_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-solutions' and sec == 3 and num in SOLUTIONS_III_PAGE14_REPAIRS:
                assert pi + 1 == 14 and keys[sec][num] == ''.join(SOLUTIONS_III_PRINTED_KEY_ROWS)[num-1]
                stem, source_options = SOLUTIONS_III_PAGE14_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-d-and-f-block':
                printed = {1: DF_I_PRINTED_KEY_ROWS, 2: DF_II_PRINTED_KEY_ROWS,
                           3: DF_III_PRINTED_KEY_ROWS}[sec]
                assert keys[sec][num] == ''.join(printed)[num-1]
                reviewed = ({1: {2: DF_I_PAGE2, 3: DF_I_PAGE3, 4: DF_I_PAGE4},
                             2: {5: DF_II_PAGE5, 6: DF_II_PAGE6, 7: DF_II_PAGE7, 8: DF_II_PAGE8},
                             3: {9: DF_III_PAGE9, 10: DF_III_PAGE10, 11: DF_III_PAGE11}}[sec]
                            .get(pi+1, {}))
                if num in reviewed:
                    stem, source_options = reviewed[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-purification-and-analysis':
                assert keys[sec][num] == PURIFICATION_PRINTED_KEYS[sec][num-1]
                if num in PURIFICATION_REPAIRS.get(sec, {}).get(pi+1, {}):
                    stem, source_options = PURIFICATION_REPAIRS[sec][pi+1][num]
                    opts = dict(zip('ABCD', source_options))
            for reviewed_page, repairs in ((15, SOLUTIONS_III_PAGE15_REPAIRS),
                                           (16, SOLUTIONS_III_PAGE16_REPAIRS),
                                           (17, SOLUTIONS_III_PAGE17_REPAIRS),
                                           (18, SOLUTIONS_III_PAGE18_REPAIRS)):
                if slug == 'chemistry-solutions' and sec == 3 and num in repairs:
                    assert pi + 1 == reviewed_page and keys[sec][num] == ''.join(SOLUTIONS_III_PRINTED_KEY_ROWS)[num-1]
                    stem, source_options = repairs[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-solutions' and sec == 1 and num == 56:
                stem = raw.split('–1 (2)')[0].strip()
                opts = {'A':'207.8 g mol–1', 'B':'179.79 g mol–1',
                        'C':'209.6 g mol–1', 'D':'96.01 g mol–1'}
            figure_stems = {
                ('chemistry-amines',3,4): 'In the reaction sequence shown below, B and C are respectively:',
                ('chemistry-classification-and-nomenclature',1,32): 'The IUPAC name of the structure shown below is:',
                ('chemistry-classification-and-nomenclature',2,3): 'The enolic form of ethyl acetoacetate shown below has:',
                ('chemistry-classification-and-nomenclature',2,9): 'How many (i) $sp^2$ hybridised carbon atoms and (ii) $\\pi$ bonds are present in the following compound?',
                ('chemistry-classification-and-nomenclature',3,13): 'The compound shown below has the IUPAC name:',
                ('chemistry-coordination-compounds',3,7): 'Which of the following is considered to be an anticancer species?',
                ('chemistry-coordination-compounds',3,61): 'Red precipitate is obtained when ethanol solution of dimethylglyoxime is added to ammoniacal Ni(II). Which of the following statements is not true?',
                ('chemistry-haloalkanes-and-haloarenes',3,19): 'Which of the following statements is correct for the $\\mathrm{S_N2}$ mechanism shown below?',
                # Printed Q16 has three separately drawn structures, (b)–(d).
                # Their detached substituent text is not sentence text in the stem.
                # Q9 PDF places positive-charge glyphs above each option;
                # sorted text otherwise strands them in the stem/next choice.
                ('chemistry-haloalkanes-and-haloarenes',1,9): ('Most stable carbocation formed from '
                    '$(\\mathrm{CH}_3)_3\\mathrm{C{-}Br}$, '
                    '$(\\mathrm{C}_6\\mathrm{H}_5)_3\\mathrm{CBr}$, '
                    '$(\\mathrm{C}_6\\mathrm{H}_5)_2\\mathrm{CHBr}$ and '
                    '$\\mathrm{C}_6\\mathrm{H}_5\\mathrm{CH}_2\\mathrm{Br}$ would be'),
                ('chemistry-haloalkanes-and-haloarenes',1,16): ('Arrange the following compounds in decreasing '
                    'order of reactivity in $\\mathrm{S_N1}$ reaction :-\n(a) Ph–$\\mathrm{CH}_2$–Cl'),
                ('chemistry-classification-and-nomenclature',1,17): 'Which of the following are tertiary radicals :–',
                ('chemistry-classification-and-nomenclature',1,20): 'Which of the following are secondary radicals :–',
                ('chemistry-classification-and-nomenclature',1,49): 'Which is hetero alicyclic ? Correct choice is :',
                ('chemistry-reaction-mechanism',1,44): 'Four structures are given in (a) to (d). Examine them and select the aromatic structures.',
                ('chemistry-reaction-mechanism',1,52): 'Arrange the following in their acidic strength order.',
                ('chemistry-haloalkanes-and-haloarenes',3,5): 'Arrange the following compounds in increasing order of reactivity towards aromatic nucleophilic substitution reaction.',
                ('chemistry-alcohols-phenols-and-ethers',3,15): 'In the following reactions, the major products (A) and (C) are respectively:',
                ('chemistry-reaction-mechanism',2,22): 'For the compounds (P) and (Q) shown below, which statement is correct?',
                ('chemistry-amines',3,38): 'In the reaction shown below, reagent A is:',
                ('chemistry-atomic-structure',1,71): 'Four lowest energy levels of the H atom are shown in the figure. The number of emission lines could be:',
                ('chemistry-atomic-structure',3,36): 'For the H atom, the energy required to remove an electron from various subshells is shown below. What is the order of the energies?',
                ('chemistry-classification-and-nomenclature',1,10): 'How many hetero atoms are present in the following compound?',
                ('chemistry-classification-and-nomenclature',1,33): 'The displayed compound has the IUPAC name:',
                ('chemistry-classification-and-nomenclature',1,34): 'The IUPAC name of the displayed compound is:',
                ('chemistry-classification-and-nomenclature',1,38): 'The IUPAC name of the given compound is:',
                ('chemistry-classification-and-nomenclature',1,41): 'The IUPAC name of the displayed compound is:',
                ('chemistry-classification-and-nomenclature',2,6): 'The IUPAC name of the displayed compound is:',
                ('chemistry-classification-and-nomenclature',2,14): 'The correct IUPAC name of the following compound is:',
                ('chemistry-classification-and-nomenclature',3,3): 'Which of the following compounds (a)–(d) have only secondary hydrogen atoms? Select the correct code.',
                ('chemistry-classification-and-nomenclature',3,7): 'The IUPAC name of the displayed compound is:',
                ('chemistry-classification-and-nomenclature',3,12): 'The IUPAC name of the displayed structure is:',
                ('chemistry-classification-and-nomenclature',3,14): 'The IUPAC name of the displayed compound is:',
                ('chemistry-classification-and-nomenclature',3,15): 'The IUPAC name of the given compound is:',
                ('chemistry-classification-and-nomenclature',3,17): 'The IUPAC name of the displayed compound is:',
                ('chemistry-haloalkanes-and-haloarenes',3,10): 'For the monochlorination reaction shown below, how many monochloro derivatives are possible (excluding stereoisomers)?',
                ('chemistry-periodic-table',1,71): 'The graph shows the variation of ionisation potential with atomic number in the second period (Li–Ne). The value of the ionisation potential of Na (11) will be:',
                ('chemistry-classification-and-nomenclature',1,18): 'The common name of the displayed compound is:',
                ('chemistry-classification-and-nomenclature',1,26): 'The IUPAC names of the two displayed compounds are respectively:',
                ('chemistry-classification-and-nomenclature',1,31): 'The IUPAC name of the displayed compound is:',
                ('chemistry-classification-and-nomenclature',1,45): 'The IUPAC name of the displayed group is:',
                ('chemistry-classification-and-nomenclature',3,9): 'The IUPAC name of the displayed compound is:',
                ('chemistry-classification-and-nomenclature',3,10): 'The IUPAC name of the displayed compound is:',
                ('chemistry-reaction-mechanism',3,28): 'The displayed radical is aromatic because it has:',
                ('chemistry-amines',1,22): 'Aniline reacts with $\\mathrm{NaNO_2/HCl}$ at $0$–$5^\\circ\\mathrm{C}$ to form product A. Which is an incorrect structure of A?',
                ('chemistry-alcohols-phenols-and-ethers',3,6): 'The reaction sequence $\\mathrm{CH_3CH_2OH}\\xrightarrow{\\mathrm{NaBr/H_2SO_4}} A \\xrightarrow{\\mathrm{alc.\ KOH},\\,\\Delta} B \\xrightarrow{\\mathrm{HBr}} C$ is shown. What are A, B and C respectively?',
                ('chemistry-amines',3,24): 'Which intermediates form when $\\mathrm{RCONH_2}$ reacts with $\\mathrm{Br_2}$ and KOH?',
                ('chemistry-haloalkanes-and-haloarenes',1,24): 'For the reaction shown below, the rate is greatest when G is:',
                ('chemistry-haloalkanes-and-haloarenes',3,9): 'Order the rates of photobromination for (I) $\\mathrm{CH_3CH_3}$, (II) $\\mathrm{CD_3CD_3}$ and (III) the displayed compound:',
                ('chemistry-reaction-mechanism',1,10): 'What is the correct order of stability for the carbanions (I), (II) and (III) shown below?',
                ('chemistry-reaction-mechanism',1,57): 'Urea $\\mathrm{H_2N-C(=O)-NH_2}$ exhibits which type of isomerism?',
                ('chemistry-reaction-mechanism',2,21): ('Which statements are correct? (a) Singlet $\\overset{\\cdot\\cdot}{\\mathrm C}\\mathrm F_2$ is more stable than singlet $\\overset{\\cdot\\cdot}{\\mathrm C}\\mathrm{Cl}_2$. '
                    '(b) Singlet $\\overset{\\cdot\\cdot}{\\mathrm C}\\mathrm{Cl}_2$ is more stable than singlet $\\overset{\\cdot\\cdot}{\\mathrm C}\\mathrm{Br}_2$. '
                    '(c) Singlet $\\overset{\\cdot\\cdot}{\\mathrm C}\\mathrm H_2$ is more stable than triplet $\\overset{\\cdot}{\\mathrm C}\\mathrm H_2\\cdot$. '
                    '(d) Singlet $\\overset{\\cdot\\cdot}{\\mathrm C}\\mathrm H_2$ has planar geometry.'),
                ('chemistry-reaction-mechanism',3,8): 'Arrange the following compounds in decreasing order of acidic strength: (I) $\\mathrm{CH_3NO_2}$, (II) $\\mathrm{NO_2CH_2NO_2}$, (III) $\\mathrm{CH_3CH_2NO_2}$ and (IV) as shown below.',
                ('chemistry-purification-and-analysis',2,6): "Kjeldahl's method can be used to estimate nitrogen in which of the following compounds?",
            }
            stem = figure_stems.get((slug, sec, num), stem)
            stem = REACTION_ROW_STEMS.get((slug, sec, num), stem)
            if (slug, sec, num) == ('chemistry-reaction-mechanism',2,18):
                # The four positive charges are printed above CH/CH2, not in
                # the stem or after the previous choice (PDF page 10).
                stem = 'The most stable carbocation, among the following is :-'
                opts = {
                    'A': r'$(\mathrm{CH}_3)_3\mathrm C-\overset{+}{\mathrm{CH}}-\mathrm{CH}_3$',
                    'B': r'$\mathrm{CH}_3-\mathrm{CH}_2-\overset{+}{\mathrm{CH}}-\mathrm{CH}_2-\mathrm{CH}_3$',
                    'C': r'$\mathrm{CH}_3-\overset{+}{\mathrm{CH}}-\mathrm{CH}_2-\mathrm{CH}_2-\mathrm{CH}_3$',
                    'D': r'$\mathrm{CH}_3-\mathrm{CH}_2-\overset{+}{\mathrm{CH}_2}$',
                }
            if slug == 'chemistry-periodic-table' and sec == 1 and num == 21:
                # PDF page 3: the publisher's font flattens electron-configuration
                # exponents, and its unbroken extracted line clips on mobile.
                stem = ('Which of the following statement is not correct '
                        'for given electronic configuration\n'
                        '1s², 2s²2p⁶, 3s²3p⁶3d¹⁰,\n'
                        '4s²4p⁶4d¹⁰4f¹⁴,\n'
                        '5s²5p⁶5d¹⁰, 6s²')
            if slug == 'chemistry-atomic-structure' and sec == 3 and num == 33:
                stem = ('For the azimuthal quantum number $(\\ell)$, the total number of '
                        'magnetic quantum number is given by :-')
            if slug == 'chemistry-atomic-structure' and sec == 1 and num == 113:
                stem = "Which of the following configuration follows the Hund's rule :–"
            if slug == 'chemistry-classification-and-nomenclature' and sec == 1 and num == 37:
                stem = 'The IUPAC name of the displayed compound is :-'
            if slug == 'chemistry-classification-and-nomenclature' and sec == 2 and num == 13:
                stem = 'The correct IUPAC name of the following compound is :'
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 2 and num == 16:
                stem = 'The correct order for the rate of α, β-dehydrohalogenation for the following compounds is ____.'
            if slug == 'physics-basic-mathematics-and-vectors' and sec == 2 and num == 1:
                stem = ('If vectors $\\vec A=\\cos(\\omega t)\\hat i+\\sin(\\omega t)\\hat j$ and '
                        '$\\vec B=\\cos(\\omega t/2)\\hat i+\\sin(\\omega t/2)\\hat j$ '
                        'are functions of time, then the value of t at which they are orthogonal to each other is :')
            if slug == 'chemistry-chemical-kinetics' and sec == 3 and num == 23:
                stem = ('The rate constants $k_1$ and $k_2$ for two different reactions are '
                        '$10^{16}e^{-2000/T}$ and $10^{15}e^{-1000/T}$, respectively. '
                        'The temperature at which $k_1=k_2$ is')
            if slug == 'chemistry-chemical-kinetics' and sec == 3 and num == 26:
                stem = ('For $A(g)\\rightarrow B(g)+C(g)$ reaction the differential rate law expression '
                        'is given as $r=-\\frac{d[A]}{dt}=k[A]$. Initially the pressure is 100 mm of Hg '
                        '& after 10 minutes, total pressure is 120 mm of Hg. '
                        'Hence rate constant $(\\mathrm{min}^{-1})$ is')
            if slug == 'chemistry-solutions' and sec == 2 and num == 8:
                stem = ('Consider the following liquid-vapour equilibrium. '
                        'Liquid $\\rightleftharpoons$ Vapour. Which of the following relations is correct ?')
            if slug == 'chemistry-mole-concept' and sec == 1 and num == 62:
                stem = ('When 100 g of ethylene polymerizes to polythylene according to equation '
                        '$n\\mathrm{CH}_2=\\mathrm{CH}_2\\rightarrow-('
                        '\\mathrm{CH}_2-\\mathrm{CH}_2)_n-$. The weight of polyethylene produced will be:-')
            if slug == 'chemistry-chemical-equilibrium' and sec == 2 and num == 4:
                stem = ('If the equilibrium constant for $\\mathrm N_2(g)+\\mathrm O_2(g)'
                        '\\rightleftharpoons 2\\mathrm{NO}(g)$ is $K$, the equilibrium constant for '
                        '$\\frac12\\mathrm N_2(g)+\\frac12\\mathrm O_2(g)'
                        '\\rightleftharpoons\\mathrm{NO}(g)$ will be:-')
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
            if slug == 'chemistry-chemical-kinetics' and sec == 1 and num in KINETICS_SOURCE_MATH:
                assert pi + 1 == 2 and keys[sec][num] == KINETICS_PAGE2_PRINTED_KEYS[num-1]
                stem, source_options = KINETICS_SOURCE_MATH[num]
                if source_options is not None:
                    opts = dict(zip('ABCD', source_options))
            if slug == 'physics-basic-mathematics-and-vectors' and (sec, num) in VECTOR_SOURCE_OVERRIDES:
                stem, source_options = VECTOR_SOURCE_OVERRIDES[sec, num]
                if source_options is not None:
                    opts = dict(zip('ABCD', source_options))
            if slug == 'physics-basic-mathematics-and-vectors' and sec == 1 and pi + 1 in (2,3,4,5):
                source, printed, start = {2:(PHYSICS_I_PAGE2, PHYSICS_I_PAGE2_KEY, 1),
                                          3:(PHYSICS_I_PAGE3, PHYSICS_I_PAGE3_KEY, 12),
                                          4:(PHYSICS_I_PAGE4, PHYSICS_I_PAGE4_KEY, 23),
                                          5:(PHYSICS_I_PAGE5, PHYSICS_I_PAGE5_KEY, 39)}[pi+1]
                assert keys[sec][num] == printed[num-start]
                stem, source_options = source[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'physics-basic-mathematics-and-vectors' and sec == 1 and pi + 1 == 7:
                assert keys[sec][num] == PHYSICS_I_PAGE7_KEY[num-67]
                if num == 74:
                    opts['D'] = PHYSICS_I_Q74_D
            if slug == 'physics-basic-mathematics-and-vectors' and sec == 1 and pi + 1 == 8:
                assert keys[sec][num] == PHYSICS_I_PAGE8_KEY[num-80]
                if num == 87:
                    stem = PHYSICS_I_Q87_STEM
            if slug == 'chemistry-classification-and-nomenclature' and sec == 1 and pi + 1 in (2, 3, 4, 5):
                start, printed, reviewed = {
                    2: (1, CLASSIFICATION_I_PAGE2_KEYS, CLASSIFICATION_I_PAGE2_TEXT),
                    3: (13, CLASSIFICATION_I_PAGE3_KEYS, CLASSIFICATION_I_PAGE3_TEXT),
                    4: (24, CLASSIFICATION_I_PAGE4_KEYS, {}),
                    5: (34, CLASSIFICATION_I_PAGE5_KEYS, CLASSIFICATION_I_PAGE5_TEXT),
                }[pi + 1]
                assert start <= num < start + len(printed) and keys[sec][num] == printed[num-start]
                if num in reviewed:
                    source_stem, source_options = reviewed[num]
                    if source_stem is not None:
                        stem = source_stem
                    if source_options is not None:
                        opts = dict(zip('ABCD', source_options))
                if pi + 1 == 5 and num in (38,43):
                    assert opts['D'].endswith('/')
                    opts['D'] = opts['D'][:-1]
                if pi + 1 == 4 and num in CLASSIFICATION_I_PAGE4_STEMS:
                    stem = CLASSIFICATION_I_PAGE4_STEMS[num]
            if slug == 'chemistry-classification-and-nomenclature' and sec == 1 and pi + 1 == 6:
                assert 46 <= num <= 51 and keys[sec][num] == CLASSIFICATION_I_PAGE6_KEYS[num-46]
                stem = CLASSIFICATION_I_PAGE6_STEMS.get(num, stem)
                if num in CLASSIFICATION_I_PAGE6_OPTIONS:
                    opts = dict(zip('ABCD', CLASSIFICATION_I_PAGE6_OPTIONS[num]))
            if slug == 'chemistry-classification-and-nomenclature' and sec == 2 and pi + 1 in (7, 8, 9):
                start, printed, reviewed = {
                    7: (1, CLASSIFICATION_II_PAGE7_KEYS, CLASSIFICATION_II_PAGE7_TEXT),
                    8: (8, CLASSIFICATION_II_PAGE8_KEYS, CLASSIFICATION_II_PAGE8_TEXT),
                    9: (16, CLASSIFICATION_II_PRINTED_KEY[15:], {}),
                }[pi + 1]
                assert start <= num < start + len(printed) and keys[sec][num] == printed[num-start]
                if num in reviewed:
                    stem, source_options = reviewed[num]
                    opts = dict(zip('ABCD', source_options))
                if pi + 1 == 9 and num == 17:
                    stem = CLASSIFICATION_II_Q17_STEM
            if slug == 'chemistry-classification-and-nomenclature' and sec == 3 and pi + 1 == 10:
                assert 1 <= num <= 10 and keys[sec][num] == CLASSIFICATION_III_PAGE10_KEYS[num-1]
                stem = CLASSIFICATION_III_PAGE10_STEMS.get(num, stem)
                if num == 6:
                    opts['D'] = CLASSIFICATION_III_Q6_D
            if slug == 'chemistry-classification-and-nomenclature' and sec == 3 and pi + 1 == 11:
                assert 11 <= num <= 18 and keys[sec][num] == CLASSIFICATION_III_PAGE11_KEYS[num-11]
                stem = CLASSIFICATION_III_PAGE11_STEMS.get(num, stem)
                opts.update(CLASSIFICATION_III_PAGE11_OPTIONS.get(num, {}))
            if slug == 'chemistry-classification-and-nomenclature' and sec == 3 and pi + 1 == 12:
                assert 19 <= num <= 26 and keys[sec][num] == CLASSIFICATION_III_PAGE12_KEYS[num-19]
                stem = CLASSIFICATION_III_PAGE12_STEMS.get(num, stem)
                if num in CLASSIFICATION_III_PAGE12_OPTIONS:
                    opts = dict(zip('ABCD', CLASSIFICATION_III_PAGE12_OPTIONS[num]))
            if slug == 'chemistry-classification-and-nomenclature' and sec == 3 and pi + 1 == 13:
                assert num in (27, 28) and keys[sec][num] == CLASSIFICATION_III_PRINTED_KEY[num-1]
                stem = CLASSIFICATION_III_PAGE13_STEMS[num]
                opts = dict(zip('ABCD', CLASSIFICATION_III_PAGE13_OPTIONS[num]))
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 1 and pi + 1 == 2:
                assert 1 <= num <= 13 and keys[sec][num] == HALOALKANES_I_PAGE2_KEYS[num-1]
                stem = HALOALKANES_I_PAGE2_STEMS.get(num, stem)
                if num == 12:
                    opts['D'] = HALOALKANES_I_Q12_D
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 1 and pi + 1 == 3 and num <= 19:
                assert 14 <= num <= 19 and keys[sec][num] == HALOALKANES_I_PAGE3_Q14_19_KEYS[num-14]
                stem = HALOALKANES_I_PAGE3_STEMS.get(num, stem)
                if num == 18:
                    opts = dict(zip('ABCD', HALOALKANES_I_Q18_VISUAL_CHOICES))
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 1 and pi + 1 == 3 and 20 <= num <= 23:
                assert keys[sec][num] == HALOALKANES_I_PAGE3_Q20_23_KEYS[num-20]
                stem = HALOALKANES_I_PAGE3B_STEMS.get(num, stem)
                if num == 21:
                    opts = dict(zip('ABCD', HALOALKANES_I_Q21_VISUAL_CHOICES))
                elif num == 22:
                    opts.update({letter: text for letter, text in zip('ABCD', HALOALKANES_I_Q22_CHOICES)
                                 if text is not None})
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 1 and pi + 1 == 4 and 24 <= num <= 27:
                assert keys[sec][num] == HALOALKANES_I_PAGE4_Q24_27_KEYS[num-24]
                if num == 25:
                    opts = dict(zip('ABCD', HALOALKANES_I_Q25_CHOICES))
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 1 and 28 <= num <= 32:
                assert pi + 1 == (4 if num <= 30 else 5)
                assert keys[sec][num] == HALOALKANES_I_LAST_KEYS[num-28]
                stem = HALOALKANES_I_LAST_STEMS.get(num, stem)
                if num in HALOALKANES_I_LAST_CHOICES:
                    opts = dict(zip('ABCD', HALOALKANES_I_LAST_CHOICES[num]))
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 2 and pi + 1 == 6:
                assert 1 <= num <= 7 and keys[sec][num] == HALOALKANES_II_PAGE6_KEYS[num-1]
                stem = HALOALKANES_II_PAGE6_STEMS.get(num, stem)
                if num in HALOALKANES_II_PAGE6_CHOICES:
                    opts = dict(zip('ABCD', HALOALKANES_II_PAGE6_CHOICES[num]))
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 2 and 8 <= num <= 17:
                assert pi + 1 == (7 if num <= 14 else 8)
                assert keys[sec][num] == HALOALKANES_II_LAST_KEYS[num-8]
                stem = HALOALKANES_II_LAST_STEMS.get(num, stem)
                if num in HALOALKANES_II_LAST_OPTIONS:
                    opts.update({letter: text for letter, text in zip('ABCD', HALOALKANES_II_LAST_OPTIONS[num])
                                 if text is not None})
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 3 and pi + 1 == 9:
                assert 1 <= num <= 9 and keys[sec][num] == HALOALKANES_III_PAGE9_KEYS[num-1]
                stem = HALOALKANES_III_PAGE9_STEMS.get(num, stem)
                if num == 4:
                    opts = dict(zip('ABCD', HALOALKANES_III_Q4_CHOICES))
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 3 and pi + 1 == 10:
                assert 10 <= num <= 19 and keys[sec][num] == HALOALKANES_III_PAGE10_KEYS[num-10]
                stem = HALOALKANES_III_PAGE10_STEMS.get(num, stem)
                opts.update(HALOALKANES_III_PAGE10_CHOICES.get(num, {}))
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 3 and 20 <= num <= 31:
                assert pi + 1 == (11 if num <= 28 else 12)
                assert keys[sec][num] == HALOALKANES_III_LAST_KEYS[num-20]
                stem = HALOALKANES_III_LAST_STEMS.get(num, stem)
                opts.update(HALOALKANES_III_LAST_OPTIONS.get(num, {}))
            if slug == 'chemistry-p-block' and sec == 1 and pi + 1 == 2:
                assert 1 <= num <= 15 and keys[sec][num] == PBLOCK_I_PAGE2_KEYS[num-1]
                stem = PBLOCK_I_PAGE2_STEMS.get(num, stem)
                opts.update(PBLOCK_I_PAGE2_OPTIONS.get(num, {}))
            if slug == 'chemistry-p-block' and sec == 1 and pi + 1 == 3:
                assert 16 <= num <= 30 and keys[sec][num] == PBLOCK_I_PAGE3_KEYS[num-16]
                stem = PBLOCK_I_PAGE3_STEMS.get(num, stem)
                opts.update(PBLOCK_I_PAGE3_OPTIONS.get(num, {}))
            if slug == 'chemistry-p-block' and sec == 1 and pi + 1 == 4:
                assert 31 <= num <= 45 and keys[sec][num] == PBLOCK_I_PAGE4_KEYS[num-31]
                stem = PBLOCK_I_PAGE4_STEMS.get(num, stem)
                opts.update(PBLOCK_I_PAGE4_OPTIONS.get(num, {}))
            if slug == 'chemistry-p-block' and sec == 1 and pi + 1 in (5, 6):
                start, printed = (46, PBLOCK_I_PAGE5_KEYS) if pi + 1 == 5 else (58, PBLOCK_I_PAGE6_KEYS)
                assert start <= num < start + len(printed) and keys[sec][num] == printed[num-start]
                stem = PBLOCK_I_PAGES5_6_STEMS.get(num, stem)
                opts.update(PBLOCK_I_PAGES5_6_OPTIONS.get(num, {}))
            if slug == 'chemistry-p-block' and sec == 2 and pi + 1 in (7, 8):
                start, printed = (1, PBLOCK_II_PAGE7_KEYS) if pi + 1 == 7 else (13, PBLOCK_II_PAGE8_KEYS)
                assert start <= num < start + len(printed) and keys[sec][num] == printed[num-start]
                stem = PBLOCK_II_PAGES7_8_STEMS.get(num, stem)
                opts.update(PBLOCK_II_PAGES7_8_OPTIONS.get(num, {}))
            if slug == 'chemistry-p-block' and sec == 2 and pi + 1 in (9, 10):
                start, printed = (21, PBLOCK_II_PAGE9_KEYS) if pi + 1 == 9 else (29, PBLOCK_II_PAGE10_KEYS)
                assert start <= num < start + len(printed) and keys[sec][num] == printed[num-start]
                stem = PBLOCK_II_PAGES9_10_STEMS.get(num, stem)
                opts.update(PBLOCK_II_PAGES9_10_OPTIONS.get(num, {}))
            if slug == 'chemistry-p-block' and sec == 3 and pi + 1 in (11, 12):
                start, printed = (1, PBLOCK_III_PAGE11_KEYS) if pi + 1 == 11 else (15, PBLOCK_III_PAGE12_KEYS)
                assert start <= num < start + len(printed) and keys[sec][num] == printed[num-start], (pi+1, num, keys[sec].get(num), printed)
                stem = PBLOCK_III_STEMS.get(num, stem)
                opts.update(PBLOCK_III_OPTIONS.get(num, {}))
            if slug == 'chemistry-periodic-table' and sec == 1 and pi + 1 == 2:
                assert 1 <= num <= 14 and keys[sec][num] == PERIODIC_I_PAGE2_KEYS[num-1]
                stem = PERIODIC_I_PAGE2_STEMS.get(num, stem)
                opts.update(PERIODIC_I_PAGE2_OPTIONS.get(num, {}))
            if slug == 'chemistry-periodic-table' and sec == 1 and pi + 1 == 3:
                assert 15 <= num <= 25 and keys[sec][num] == PERIODIC_I_PAGE3_KEYS[num-15]
                stem = PERIODIC_I_PAGE3_STEMS.get(num, stem)
                opts.update(PERIODIC_I_PAGE3_OPTIONS.get(num, {}))
            if slug == 'chemistry-periodic-table' and sec == 1 and pi + 1 == 4:
                assert 26 <= num <= 40 and keys[sec][num] == PERIODIC_I_PAGE4_KEYS[num-26]
                stem = PERIODIC_I_PAGE4_STEMS.get(num, stem)
                opts.update(PERIODIC_I_PAGE4_OPTIONS.get(num, {}))
            if slug == 'chemistry-periodic-table' and sec == 1 and pi + 1 == 5:
                assert 41 <= num <= 54 and keys[sec][num] == PERIODIC_I_PAGE5_KEYS[num-41]
                stem = PERIODIC_I_PAGE5_STEMS.get(num, stem)
                opts.update(PERIODIC_I_PAGE5_OPTIONS.get(num, {}))
            if slug == 'chemistry-periodic-table' and sec == 1 and pi + 1 == 6:
                assert 55 <= num <= 70 and keys[sec][num] == PERIODIC_I_PAGE6_KEYS[num-55]
                stem = PERIODIC_I_PAGE6_STEMS.get(num, stem)
                opts.update(PERIODIC_I_PAGE6_OPTIONS.get(num, {}))
            if slug == 'chemistry-periodic-table' and sec == 1 and pi + 1 == 7:
                assert 71 <= num <= 81 and keys[sec][num] == PERIODIC_I_PAGE7_KEYS[num-71]
                stem = PERIODIC_I_PAGE7_STEMS.get(num, stem)
                opts.update(PERIODIC_I_PAGE7_OPTIONS.get(num, {}))
            if slug == 'chemistry-periodic-table' and sec == 1 and pi + 1 == 8:
                assert 82 <= num <= 92 and keys[sec][num] == PERIODIC_I_PAGE8_KEYS[num-82]
                stem = PERIODIC_I_PAGE8_STEMS.get(num, stem)
                opts.update(PERIODIC_I_PAGE8_OPTIONS.get(num, {}))
            if slug == 'chemistry-periodic-table' and sec == 1 and pi + 1 == 9:
                assert 93 <= num <= 106 and keys[sec][num] == PERIODIC_I_PAGE9_KEYS[num-93]
                stem = PERIODIC_I_PAGE9_STEMS.get(num, stem)
                opts.update(PERIODIC_I_PAGE9_OPTIONS.get(num, {}))
            if slug == 'chemistry-periodic-table' and sec == 1 and pi + 1 == 10:
                assert 107 <= num <= 110 and keys[sec][num] == PERIODIC_I_PAGE10_KEYS[num-107]
                opts.update(PERIODIC_I_PAGE10_OPTIONS.get(num, {}))
            if slug == 'chemistry-periodic-table' and sec == 2 and pi + 1 in (11, 12):
                if pi + 1 == 11:
                    assert 1 <= num <= 10 and keys[sec][num] == PERIODIC_II_PAGE11_KEYS[num-1]
                    stem = PERIODIC_II_PAGE11_STEMS.get(num, stem)
                    opts.update(PERIODIC_II_PAGE11_OPTIONS.get(num, {}))
                else:
                    assert 11 <= num <= 19 and keys[sec][num] == PERIODIC_II_PAGE12_KEYS[num-11]
                    stem = PERIODIC_II_PAGE12_STEMS.get(num, stem)
                    opts.update(PERIODIC_II_PAGE12_OPTIONS.get(num, {}))
            if slug == 'chemistry-periodic-table' and sec == 2 and pi + 1 in (13, 14):
                if pi + 1 == 13:
                    assert 20 <= num <= 27 and keys[sec][num] == PERIODIC_II_PAGE13_KEYS[num-20]
                    stem = PERIODIC_II_PAGE13_STEMS.get(num, stem)
                    opts.update(PERIODIC_II_PAGE13_OPTIONS.get(num, {}))
                else:
                    assert 28 <= num <= 33 and keys[sec][num] == PERIODIC_II_PAGE14_KEYS[num-28]
                    stem = PERIODIC_II_PAGE14_STEMS.get(num, stem)
                    opts.update(PERIODIC_II_PAGE14_OPTIONS.get(num, {}))
            if slug == 'chemistry-periodic-table' and sec == 3 and pi + 1 in (15, 16, 17, 18):
                if pi + 1 == 15:
                    start, printed, stems, options = 1, PERIODIC_III_PAGE15_KEYS, PERIODIC_III_PAGE15_STEMS, PERIODIC_III_PAGE15_OPTIONS
                elif pi + 1 == 16:
                    start, printed, stems, options = 11, PERIODIC_III_PAGE16_KEYS, PERIODIC_III_PAGE16_STEMS, PERIODIC_III_PAGE16_OPTIONS
                elif pi + 1 == 17:
                    start, printed, stems, options = 24, PERIODIC_III_PAGE17_KEYS, PERIODIC_III_PAGE17_STEMS, PERIODIC_III_PAGE17_OPTIONS
                else:
                    start, printed, stems, options = 38, 'C', {}, {}
                assert start <= num < start + len(printed) and keys[sec][num] == printed[num-start]
                stem = stems.get(num, stem)
                opts.update(options.get(num, {}))
            if slug == 'chemistry-coordination-compounds' and sec == 1 and pi + 1 == 2:
                assert 1 <= num <= 13 and keys[sec][num] == COORDINATION_I_PAGE2_KEYS[num-1]
                stem = COORDINATION_I_PAGE2_STEMS.get(num, stem)
                opts.update(COORDINATION_I_PAGE2_OPTIONS.get(num, {}))
            if slug == 'chemistry-coordination-compounds' and sec == 1 and pi + 1 == 4:
                assert 29 <= num <= 45 and keys[sec][num] == COORDINATION_I_PAGE4_KEYS[num-29]
                stem = COORDINATION_I_PAGE4_STEMS.get(num, stem)
                opts.update(COORDINATION_I_PAGE4_OPTIONS.get(num, {}))
            if slug == 'chemistry-coordination-compounds' and sec == 1 and pi + 1 == 5:
                assert 46 <= num <= 59 and keys[sec][num] == COORDINATION_I_PAGE5_KEYS[num-46]
                stem = COORDINATION_I_PAGE5_STEMS.get(num, stem)
                opts.update(COORDINATION_I_PAGE5_OPTIONS.get(num, {}))
            if slug == 'chemistry-coordination-compounds' and sec == 1 and pi + 1 == 6:
                assert 60 <= num <= 73 and keys[sec][num] == COORDINATION_I_PAGE6_KEYS[num-60]
                stem = COORDINATION_I_PAGE6_STEMS.get(num, stem)
                opts.update(COORDINATION_I_PAGE6_OPTIONS.get(num, {}))
            if slug == 'chemistry-coordination-compounds' and sec == 1 and pi + 1 in (7, 8):
                if pi + 1 == 7:
                    start, printed, stems, options = 74, COORDINATION_I_PAGE7_KEYS, COORDINATION_I_PAGE7_STEMS, COORDINATION_I_PAGE7_OPTIONS
                else:
                    start, printed, stems, options = 87, COORDINATION_I_PAGE8_KEYS, COORDINATION_I_PAGE8_STEMS, COORDINATION_I_PAGE8_OPTIONS
                assert start <= num < start + len(printed) and keys[sec][num] == printed[num-start]
                stem = stems.get(num, stem)
                opts.update(options.get(num, {}))
            if slug == 'chemistry-coordination-compounds' and sec == 2 and pi + 1 in (9, 10, 11, 12):
                if pi + 1 == 9:
                    start, printed, stems, options = 1, COORDINATION_II_PAGE9_KEYS, COORDINATION_II_PAGE9_STEMS, COORDINATION_II_PAGE9_OPTIONS
                elif pi + 1 == 10:
                    start, printed, stems, options = 13, COORDINATION_II_PAGE10_KEYS, COORDINATION_II_PAGE10_STEMS, COORDINATION_II_PAGE10_OPTIONS
                elif pi + 1 == 11:
                    start, printed, stems, options = 24, COORDINATION_II_PAGE11_KEYS, COORDINATION_II_PAGE11_STEMS, COORDINATION_II_PAGE11_OPTIONS
                else:
                    start, printed, stems, options = 31, COORDINATION_II_PAGE12_KEYS, COORDINATION_II_PAGE12_STEMS, {}
                assert start <= num < start + len(printed) and keys[sec][num] == printed[num-start]
                stem = stems.get(num, stem)
                opts.update(options.get(num, {}))
            if slug == 'chemistry-reaction-mechanism' and sec == 1 and pi + 1 in (2, 3, 4):
                if pi + 1 == 2:
                    start, printed, stems, options = 1, REACTION_I_PAGE2_KEYS, REACTION_I_PAGE2_STEMS, REACTION_I_PAGE2_OPTIONS
                elif pi + 1 == 3:
                    start, printed, stems, options = 12, REACTION_I_PAGE3_KEYS, REACTION_I_PAGE3_STEMS, REACTION_I_PAGE3_OPTIONS
                else:
                    start, printed, stems, options = 25, REACTION_I_PAGE4_KEYS, REACTION_I_PAGE4_STEMS, REACTION_I_PAGE4_OPTIONS
                assert start <= num < start + len(printed) and keys[sec][num] == printed[num-start]
                stem = stems.get(num, stem)
                opts.update(options.get(num, {}))
            if slug == 'chemistry-reaction-mechanism' and sec == 1 and pi + 1 == 5:
                assert 35 <= num <= 44 and keys[sec][num] == REACTION_I_PAGE5_KEYS[num-35]
                stem = REACTION_I_PAGE5_STEMS.get(num, stem)
                opts.update(REACTION_I_PAGE5_OPTIONS.get(num, {}))
            if slug == 'chemistry-reaction-mechanism' and sec == 1 and pi + 1 == 6:
                assert 45 <= num <= 52 and keys[sec][num] == REACTION_I_PAGE6_KEYS[num-45]
                stem = REACTION_I_PAGE6_STEMS.get(num, stem)
                opts.update(REACTION_I_PAGE6_OPTIONS.get(num, {}))
            if slug == 'chemistry-reaction-mechanism' and sec == 1 and pi + 1 == 7:
                assert 53 <= num <= 58 and keys[sec][num] == REACTION_I_PAGE7_KEYS[num-53]
                stem = REACTION_I_PAGE7_STEMS.get(num, stem)
                opts.update(REACTION_I_PAGE7_OPTIONS.get(num, {}))
            if slug == 'chemistry-reaction-mechanism' and sec == 2 and 8 <= pi + 1 <= 9:
                assert 1 <= num <= 14 and keys[sec][num] == REACTION_II_PAGE8_9_KEYS[num-1]
                stem = REACTION_II_PAGE8_9_STEMS.get(num, stem)
                opts.update(REACTION_II_PAGE8_9_OPTIONS.get(num, {}))
            if slug == 'chemistry-reaction-mechanism' and sec == 2 and 10 <= pi + 1 <= 12:
                assert 15 <= num <= 30 and keys[sec][num] == REACTION_II_PAGE10_12_KEYS[num-15]
                stem = REACTION_II_PAGE10_12_STEMS.get(num, stem)
                opts.update(REACTION_II_PAGE10_12_OPTIONS.get(num, {}))
            if slug == 'chemistry-reaction-mechanism' and sec == 3 and 13 <= pi + 1 <= 16:
                assert 1 <= num <= 29 and keys[sec][num] == REACTION_III_KEY_CELLS[num-1]
                stem = REACTION_III_STEMS.get(num, stem)
                opts.update(REACTION_III_OPTIONS.get(num, {}))
            if slug == 'chemistry-coordination-compounds' and sec == 3 and 13 <= pi + 1 <= 18:
                assert keys[sec][num] == COORDINATION_III_PRINTED_KEY[num-1]
                page_overrides = {
                    13: (1, COORDINATION_III_PAGE13_KEYS, COORDINATION_III_PAGE13_STEMS, COORDINATION_III_PAGE13_OPTIONS),
                    14: (13, COORDINATION_III_PAGE14_KEYS, COORDINATION_III_PAGE14_STEMS, COORDINATION_III_PAGE14_OPTIONS),
                    15: (27, COORDINATION_III_PAGE15_KEYS, COORDINATION_III_PAGE15_STEMS, COORDINATION_III_PAGE15_OPTIONS),
                    16: (36, COORDINATION_III_PAGE16_KEYS, COORDINATION_III_PAGE16_STEMS, COORDINATION_III_PAGE16_OPTIONS),
                    17: (46, COORDINATION_III_PAGE17_KEYS, COORDINATION_III_PAGE17_STEMS, COORDINATION_III_PAGE17_OPTIONS),
                    18: (60, COORDINATION_III_PAGE18_KEYS, COORDINATION_III_PAGE18_STEMS, COORDINATION_III_PAGE18_OPTIONS),
                }
                start, printed, stems, options = page_overrides[pi+1]
                assert start <= num < start + len(printed) and keys[sec][num] == printed[num-start]
                stem = stems.get(num, stem)
                opts.update(options.get(num, {}))
            if slug == 'physics-basic-mathematics-and-vectors' and sec == 3 and pi + 1 == 10:
                assert keys[sec][num] == PHYSICS_III_PRINTED_KEY[num-1]
                if num == 2:
                    stem = PHYSICS_III_Q2_STEM
                if num == 10:
                    stem = PHYSICS_III_Q10_STEM
            if slug == 'chemistry-atomic-structure' and sec == 2 and num in ATOMIC_II_PAGE12:
                assert pi + 1 == 12 and keys[sec][num] == ATOMIC_II_PAGE12_PRINTED_KEYS[num-1]
                stem, source_options = ATOMIC_II_PAGE12[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-atomic-structure' and sec == 2 and num in ATOMIC_II_PAGE13:
                assert pi + 1 == 13 and keys[sec][num] == ATOMIC_II_PAGE13_PRINTED_KEYS[num-13]
                stem, source_options = ATOMIC_II_PAGE13[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-atomic-structure' and sec == 2 and num in ATOMIC_II_PAGE14:
                assert pi + 1 == 14 and keys[sec][num] == ATOMIC_II_PAGE14_PRINTED_KEYS[num-24]
                stem, source_options = ATOMIC_II_PAGE14[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-atomic-structure' and sec == 3 and num in ATOMIC_III_PAGE20:
                assert pi + 1 == 20 and keys[sec][num] == ATOMIC_III_PAGE20_PRINTED_KEYS[num-51]
                stem, source_options = ATOMIC_III_PAGE20[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-atomic-structure' and sec == 3 and num in ATOMIC_III_PAGE19:
                assert pi + 1 == 19 and keys[sec][num] == ATOMIC_III_PAGE19_PRINTED_KEYS[num-45]
                stem, source_options = ATOMIC_III_PAGE19[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-atomic-structure' and sec == 3 and num in ATOMIC_III_PAGE18:
                assert pi + 1 == 18 and keys[sec][num] == ATOMIC_III_PAGE18_PRINTED_KEYS[num-36]
                stem, source_options = ATOMIC_III_PAGE18[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-atomic-structure' and sec == 3 and num in ATOMIC_III_PAGE17:
                assert pi + 1 == 17 and keys[sec][num] == ATOMIC_III_PAGE17_PRINTED_KEYS[num-25]
                stem, source_options = ATOMIC_III_PAGE17[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-atomic-structure' and sec == 3 and num in ATOMIC_III_PAGE16:
                assert pi + 1 == 16 and keys[sec][num] == ATOMIC_III_PAGE16_PRINTED_KEYS[num-14]
                stem, source_options = ATOMIC_III_PAGE16[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-atomic-structure' and sec == 3 and num in ATOMIC_III_PAGE15:
                assert pi + 1 == 15 and keys[sec][num] == ATOMIC_III_PAGE15_PRINTED_KEYS[num-1]
                stem, source_options = ATOMIC_III_PAGE15[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-atomic-structure' and sec == 1:
                assert keys[sec][num] == 'ABCD'[int(''.join(ATOMIC_I_PRINTED_KEY_ROWS)[num-1])-1]
                atomic_override = (ATOMIC_I_REMAINING.get(num)
                                   or ATOMIC_I_SPECTRA.get(num)
                                   or ATOMIC_I_QUANTUM_SYMBOLS.get(num)
                                   or ATOMIC_SOURCE_OVERRIDES.get(num)
                                   or ATOMIC_QUANTUM_OVERRIDES.get(num))
                if num in ATOMIC_I_REMAINING_KEYS:
                    assert pi + 1 == {6:2, 14:2, 15:3, 31:4, 51:5, 66:6, 108:9}[num]
                    assert keys[sec][num] == ATOMIC_I_REMAINING_KEYS[num]
                if num in ATOMIC_I_QUANTUM_KEYS:
                    assert pi + 1 == (7 if num == 90 else 8 if num < 107 else 9)
                    assert keys[sec][num] == ATOMIC_I_QUANTUM_KEYS[num]
                if num in ATOMIC_I_SPECTRA_KEYS:
                    assert pi + 1 == (5 if num == 57 else 6 if num <= 71 else 7)
                    assert keys[sec][num] == ATOMIC_I_SPECTRA_KEYS[num]
                if atomic_override:
                    stem, source_options = atomic_override
                    if source_options is not None:
                        opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 1 and num in KINETICS_I_PAGE3:
                assert pi + 1 == 3 and keys[sec][num] == KINETICS_I_PAGE3_PRINTED_KEYS[num-10]
                stem, source_options = KINETICS_I_PAGE3[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 1 and num in KINETICS_I_PAGE4:
                assert pi + 1 == 4 and keys[sec][num] == KINETICS_I_PAGE4_PRINTED_KEYS[num-20]
                stem, source_options = KINETICS_I_PAGE4[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and (sec, num) in KINETICS_REVIEWED:
                stem, source_options, printed_key, source_page = KINETICS_REVIEWED[sec, num]
                assert keys[sec][num] == printed_key and pi + 1 == source_page
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 1 and num in KINETICS_I_PAGE5:
                assert pi + 1 == 5 and keys[sec][num] == KINETICS_I_PAGE5_PRINTED_KEYS[num-32]
                if num == 36:
                    assert KINETICS_REVIEWED[1, 36][:2] == KINETICS_I_PAGE5[36]
                stem, source_options = KINETICS_I_PAGE5[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 1 and num in KINETICS_I_PAGE6:
                assert pi + 1 == 6 and keys[sec][num] == KINETICS_I_PAGE6_PRINTED_KEYS[num-44]
                stem, source_options = KINETICS_I_PAGE6[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 1 and num in KINETICS_I_PAGE7:
                assert pi + 1 == 7 and keys[sec][num] == KINETICS_I_PAGE7_PRINTED_KEYS[num-58]
                stem, source_options = KINETICS_I_PAGE7[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 1 and num in KINETICS_I_PAGE8:
                assert pi + 1 == 8 and keys[sec][num] == KINETICS_I_PAGE8_PRINTED_KEYS[num-69]
                stem, source_options = KINETICS_I_PAGE8[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 1 and num in KINETICS_I_PAGE9:
                assert pi + 1 == 9 and keys[sec][num] == KINETICS_I_PAGE9_PRINTED_KEYS[num-80]
                stem, source_options = KINETICS_I_PAGE9[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 1 and num in KINETICS_I_PAGE10:
                assert pi + 1 == 10 and keys[sec][num] == KINETICS_I_PAGE10_PRINTED_KEYS[num-94]
                stem, source_options = KINETICS_I_PAGE10[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 2 and num in KINETICS_II_PAGE12:
                assert pi + 1 == 12 and keys[sec][num] == KINETICS_II_PAGE12_PRINTED_KEYS[num-1]
                stem, source_options = KINETICS_II_PAGE12[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 2 and num in KINETICS_II_PAGE13:
                assert pi + 1 == 13 and keys[sec][num] == KINETICS_II_PAGE13_PRINTED_KEYS[num-12]
                stem, source_options = KINETICS_II_PAGE13[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 2 and num in KINETICS_II_PAGE14:
                assert pi + 1 == 14 and keys[sec][num] == KINETICS_II_PAGE14_PRINTED_KEYS[num-20]
                stem, source_options = KINETICS_II_PAGE14[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 2 and num in KINETICS_II_PAGE15:
                assert pi + 1 == 15 and keys[sec][num] == KINETICS_II_PAGE15_PRINTED_KEYS[num-27]
                stem, source_options = KINETICS_II_PAGE15[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 3 and num in KINETICS_III_PAGE16:
                assert pi + 1 == 16 and keys[sec][num] == KINETICS_III_PAGE16_PRINTED_KEYS[num-1]
                stem, source_options = KINETICS_III_PAGE16[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 3 and num in KINETICS_III_PAGE17:
                assert pi + 1 == 17 and keys[sec][num] == KINETICS_III_PAGE17_PRINTED_KEYS[num-8]
                stem, source_options = KINETICS_III_PAGE17[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 3 and num in KINETICS_III_PAGE18:
                assert pi + 1 == 18 and keys[sec][num] == KINETICS_III_PAGE18_PRINTED_KEYS[num-19]
                stem, source_options = KINETICS_III_PAGE18[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-kinetics' and sec == 3 and num in KINETICS_III_PAGE19:
                assert pi + 1 == 19 and keys[sec][num] == KINETICS_III_PAGE19_PRINTED_KEYS[num-28]
                stem, source_options = KINETICS_III_PAGE19[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-mole-concept' and sec == 1 and 1 <= num <= 16:
                assert pi + 1 == 2 and keys[sec][num] == MOLE_I_PAGE2_PRINTED_KEYS[num-1]
                if num in MOLE_I_PAGE2_REPAIRS:
                    stem, source_options = MOLE_I_PAGE2_REPAIRS[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-mole-concept' and sec == 1 and 17 <= num <= 32:
                assert pi + 1 == 3 and keys[sec][num] == MOLE_I_PAGE3_PRINTED_KEYS[num-17]
                if num in MOLE_I_PAGE3_REPAIRS:
                    stem, source_options = MOLE_I_PAGE3_REPAIRS[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-mole-concept' and sec == 1 and 33 <= num <= 44:
                assert pi + 1 == 4 and keys[sec][num] == MOLE_I_PAGE4_PRINTED_KEYS[num-33]
                if num in MOLE_I_PAGE4_REPAIRS:
                    stem, source_options = MOLE_I_PAGE4_REPAIRS[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-mole-concept' and sec == 1 and 45 <= num <= 59:
                assert pi + 1 == 5 and keys[sec][num] == MOLE_I_PAGE5_PRINTED_KEYS[num-45]
                if num in MOLE_I_PAGE5_REPAIRS:
                    stem, source_options = MOLE_I_PAGE5_REPAIRS[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-mole-concept' and sec == 1 and 60 <= num <= 65:
                assert pi + 1 == 6 and keys[sec][num] == MOLE_I_PAGE6_PRINTED_KEYS[num-60]
                if num in MOLE_I_PAGE6_REPAIRS:
                    stem, source_options = MOLE_I_PAGE6_REPAIRS[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-mole-concept' and sec == 2 and 1 <= num <= 12:
                assert pi + 1 == 7 and keys[sec][num] == MOLE_II_PAGE7_PRINTED_KEYS[num-1]
                if num in MOLE_II_PAGE7_REPAIRS:
                    stem, source_options = MOLE_II_PAGE7_REPAIRS[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-mole-concept' and sec == 2 and 13 <= num <= 22:
                assert pi + 1 == 8 and keys[sec][num] == MOLE_II_PAGE8_PRINTED_KEYS[num-13]
                if num in MOLE_II_PAGE8_REPAIRS:
                    stem, source_options = MOLE_II_PAGE8_REPAIRS[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-mole-concept' and sec == 2 and num in MOLE_II_PAGE9:
                assert pi + 1 == 9 and keys[sec][num] == MOLE_II_PRINTED_KEY_ROWS[1][num-16]
                stem, source_options = MOLE_II_PAGE9[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-mole-concept' and sec == 3 and 1 <= num <= 12:
                assert pi + 1 == 10 and keys[sec][num] == MOLE_III_PAGE10_PRINTED_KEYS[num-1]
                if num in MOLE_III_PAGE10_REPAIRS:
                    stem, source_options = MOLE_III_PAGE10_REPAIRS[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-mole-concept' and sec == 3 and 13 <= num <= 24:
                assert pi + 1 == 11 and keys[sec][num] == MOLE_III_PAGE11_PRINTED_KEYS[num-13]
                if num in MOLE_III_PAGE11_REPAIRS:
                    stem, source_options = MOLE_III_PAGE11_REPAIRS[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-mole-concept' and sec == 3 and 25 <= num <= 27:
                assert pi + 1 == 12 and keys[sec][num] == ''.join(MOLE_III_PRINTED_KEY_ROWS)[num-1]
                if num in MOLE_III_PAGE12_REPAIRS:
                    stem, source_options = MOLE_III_PAGE12_REPAIRS[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-redox-reactions' and sec == 1 and 1 <= num <= 18:
                assert pi + 1 == 2 and keys[sec][num] == REDOX_I_PAGE2_PRINTED_KEYS[num-1]
                if num in REDOX_I_PAGE2_REPAIRS:
                    stem, source_options = REDOX_I_PAGE2_REPAIRS[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-redox-reactions' and sec == 1 and 19 <= num <= 36:
                assert pi + 1 == 3 and keys[sec][num] == REDOX_I_PAGE3_PRINTED_KEYS[num-19]
                if num in REDOX_I_PAGE3_REPAIRS:
                    stem, source_options = REDOX_I_PAGE3_REPAIRS[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-redox-reactions' and sec == 1 and 37 <= num <= 52:
                assert pi + 1 == 4 and keys[sec][num] == REDOX_I_PAGE4_PRINTED_KEYS[num-37]
                if num in REDOX_I_PAGE4_REPAIRS:
                    stem, source_options = REDOX_I_PAGE4_REPAIRS[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-redox-reactions' and sec == 1 and 53 <= num <= 66:
                assert pi + 1 == 5 and keys[sec][num] == REDOX_I_PAGE5_PRINTED_KEYS[num-53]
                if num in REDOX_I_PAGE5_REPAIRS:
                    stem, source_options = REDOX_I_PAGE5_REPAIRS[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-redox-reactions' and sec == 1 and 67 <= num <= 79:
                assert pi + 1 == 6 and keys[sec][num] == REDOX_I_PAGE6_PRINTED_KEYS[num-67]
                if num in REDOX_I_PAGE6_REPAIRS:
                    stem, source_options = REDOX_I_PAGE6_REPAIRS[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-redox-reactions' and sec == 1 and 80 <= num <= 89:
                assert pi + 1 == 7 and keys[sec][num] == ''.join(REDOX_I_PRINTED_KEY_ROWS)[num-1]
                stem, source_options = REDOX_I_PAGE7_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-redox-reactions' and sec == 2 and 1 <= num <= 10:
                assert pi + 1 == 8 and keys[sec][num] == REDOX_II_PAGE8_PRINTED_KEYS[num-1]
                stem, source_options = REDOX_II_PAGE8_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-redox-reactions' and sec == 2 and 11 <= num <= 12:
                assert pi + 1 == 9 and keys[sec][num] == REDOX_II_PRINTED_KEY[num-1]
                stem, source_options = REDOX_II_PAGE9_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-redox-reactions' and sec == 3 and 1 <= num <= 11:
                assert pi + 1 == 10 and keys[sec][num] == REDOX_III_PRINTED_KEY[num-1]
                stem, source_options = REDOX_III_PAGE10_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-redox-reactions' and sec == 3 and 12 <= num <= 20:
                assert pi + 1 == 11 and keys[sec][num] == REDOX_III_PRINTED_KEY[num-1]
                stem, source_options = REDOX_III_PAGE11_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-redox-reactions' and sec == 3 and 21 <= num <= 23:
                assert pi + 1 == 12 and keys[sec][num] == REDOX_III_PRINTED_KEY[num-1]
                stem, source_options = REDOX_III_PAGE12_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-alcohols-phenols-and-ethers' and sec == 1 and pi + 1 in (2, 3):
                assert keys[sec][num] == ''.join(ALCOHOLS_I_PRINTED_KEY_ROWS)[num-1]
                repairs = ALCOHOLS_I_PAGE2 if pi + 1 == 2 else ALCOHOLS_I_PAGE3
                if num in repairs:
                    stem, source_options = repairs[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-alcohols-phenols-and-ethers' and sec == 1 and pi + 1 == 4:
                assert keys[sec][num] == ''.join(ALCOHOLS_I_PRINTED_KEY_ROWS)[num-1]
                if num in ALCOHOLS_I_PAGE4:
                    stem, source_options = ALCOHOLS_I_PAGE4[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-alcohols-phenols-and-ethers' and sec == 1 and pi + 1 in (5, 6):
                assert keys[sec][num] == ''.join(ALCOHOLS_I_PRINTED_KEY_ROWS)[num-1]
                repairs = ALCOHOLS_I_PAGE5 if pi + 1 == 5 else ALCOHOLS_I_PAGE6
                if num in repairs:
                    stem, source_options = repairs[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-alcohols-phenols-and-ethers' and sec == 2 and pi + 1 == 7:
                assert keys[sec][num] == ''.join(ALCOHOLS_II_PRINTED_KEY_ROWS)[num-1]
                if num in ALCOHOLS_II_PAGE7:
                    stem, source_options = ALCOHOLS_II_PAGE7[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-alcohols-phenols-and-ethers' and sec == 2 and pi + 1 == 8:
                assert keys[sec][num] == ''.join(ALCOHOLS_II_PRINTED_KEY_ROWS)[num-1]
                if num in ALCOHOLS_II_PAGE8:
                    stem, source_options = ALCOHOLS_II_PAGE8[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-alcohols-phenols-and-ethers' and sec == 2 and pi + 1 in (9, 10):
                assert keys[sec][num] == ''.join(ALCOHOLS_II_PRINTED_KEY_ROWS)[num-1]
                repairs = ALCOHOLS_II_PAGE9 if pi + 1 == 9 else ALCOHOLS_II_PAGE10
                if num in repairs:
                    stem, source_options = repairs[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-amines' and sec == 1 and pi + 1 == 2:
                assert keys[sec][num] == ''.join(AMINES_I_PRINTED_KEY_ROWS)[num-1]
                if num in AMINES_I_PAGE2:
                    stem, source_options = AMINES_I_PAGE2[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-amines' and sec == 1 and pi + 1 in (3, 4):
                assert keys[sec][num] == ''.join(AMINES_I_PRINTED_KEY_ROWS)[num-1]
                repairs = AMINES_I_PAGE3 if pi + 1 == 3 else AMINES_I_PAGE4
                if num in repairs:
                    stem, source_options = repairs[num]
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-amines' and sec == 2 and pi + 1 in (6, 7, 8, 9, 10):
                assert keys[sec][num] == ''.join(AMINES_II_PRINTED_KEY_ROWS)[num-1]
                repairs = {6:AMINES_II_PAGE6, 7:AMINES_II_PAGE7,
                           8:AMINES_II_PAGE8, 9:AMINES_II_PAGE9,
                           10:AMINES_II_PAGE10}[pi+1]
                stem, source_options = repairs[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-amines' and sec == 3 and pi + 1 in (11, 12):
                assert keys[sec][num] == ''.join(AMINES_III_PRINTED_KEY_ROWS)[num-1]
                stem, source_options = {11: AMINES_III_PAGE11,
                                        12: AMINES_III_PAGE12}[pi+1][num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-amines' and sec == 3 and 13 <= pi + 1 <= 16:
                assert keys[sec][num] == ''.join(AMINES_III_PRINTED_KEY_ROWS)[num-1]
                stem, source_options = AMINES_III_REPAIRS[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-alcohols-phenols-and-ethers' and sec == 3 and num in ALCOHOLS_III_TEXT:
                stem, source_options = ALCOHOLS_III_TEXT[num]
                if source_options is not None:
                    opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-alcohols-phenols-and-ethers' and sec == 3 and num == 4:
                # Printed Column-II (4) is "Electrophilic addition", not OCR's "additon".
                assert 'Electrophilic additon' in stem
                stem = stem.replace('Electrophilic additon', 'Electrophilic addition')
            if slug == 'chemistry-chemical-bonding' and sec == 3 and num in BONDING_III_PAGE_22:
                assert pi + 1 == 22 and keys[sec][num] == BONDING_III_PRINTED_KEYS[num-66]
                stem, source_options = BONDING_III_PAGE_22[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-coordination-compounds' and (sec, num) in COORDINATION_REVIEWED:
                checked_stem, checked_options, source_page = COORDINATION_REVIEWED[sec, num]
                assert pi + 1 == source_page
                if checked_stem is not None:
                    stem = checked_stem
                if checked_options is not None:
                    opts = {label: (checked_options[index] if checked_options[index] is not None else opts[label])
                            for index, label in enumerate('ABCD')}
            if slug == 'chemistry-ionic-equilibrium' and sec == 1 and num in IONIC_I_PAGE2:
                assert pi + 1 == 2 and keys[sec][num] == IONIC_I_PAGE2_PRINTED_KEYS[num-1]
                stem, source_options = IONIC_I_PAGE2[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 1 and num in IONIC_I_PAGE3:
                assert pi + 1 == 3 and keys[sec][num] == IONIC_I_PAGE3_PRINTED_KEYS[num-16]
                stem, source_options = IONIC_I_PAGE3[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 1 and num in IONIC_I_PAGE4:
                assert pi + 1 == 4 and keys[sec][num] == IONIC_I_PAGE4_PRINTED_KEYS[num-32]
                stem, source_options = IONIC_I_PAGE4[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 1 and num in IONIC_I_PAGE5:
                assert pi + 1 == 5 and keys[sec][num] == IONIC_I_PAGE5_PRINTED_KEYS[num-46]
                stem, source_options = IONIC_I_PAGE5[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 1 and num in IONIC_I_PAGE6:
                assert pi + 1 == 6 and keys[sec][num] == IONIC_I_PAGE6_PRINTED_KEYS[num-61]
                stem, source_options = IONIC_I_PAGE6[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 1 and num in IONIC_I_PAGE7:
                assert pi + 1 == 7 and keys[sec][num] == IONIC_I_PAGE7_PRINTED_KEYS[num-76]
                stem, source_options = IONIC_I_PAGE7[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 1 and num in IONIC_I_PAGE8:
                assert pi + 1 == 8 and keys[sec][num] == IONIC_I_PAGE8_PRINTED_KEYS[num-92]
                stem, source_options = IONIC_I_PAGE8[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 1 and num in IONIC_I_PAGE9:
                assert pi + 1 == 9 and keys[sec][num] == IONIC_I_PAGE9_PRINTED_KEYS[num-106]
                stem, source_options = IONIC_I_PAGE9[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 1 and num in IONIC_I_PAGE10:
                assert pi + 1 == 10 and keys[sec][num] == IONIC_I_PAGE10_PRINTED_KEYS[num-118]
                stem, source_options = IONIC_I_PAGE10[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 1 and num in IONIC_I_PAGE11:
                assert pi + 1 == 11 and keys[sec][num] == IONIC_I_PAGE11_PRINTED_KEYS[num-136]
                stem, source_options = IONIC_I_PAGE11[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 2 and num in IONIC_II_PAGE12:
                assert pi + 1 == 12 and keys[sec][num] == IONIC_II_PAGE12_PRINTED_KEYS[num-1]
                stem, source_options = IONIC_II_PAGE12[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 2 and num in IONIC_II_PAGE13:
                assert pi + 1 == 13 and keys[sec][num] == IONIC_II_PAGE13_PRINTED_KEYS[num-10]
                stem, source_options = IONIC_II_PAGE13[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 2 and num in IONIC_II_PAGE14:
                assert pi + 1 == 14 and keys[sec][num] == IONIC_II_PAGE14_PRINTED_KEYS[num-22]
                stem, source_options = IONIC_II_PAGE14[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 3 and num in IONIC_III_PAGE15:
                assert pi + 1 == 15 and keys[sec][num] == IONIC_III_PAGE15_PRINTED_KEYS[num-1]
                stem, source_options = IONIC_III_PAGE15[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 3 and num in IONIC_III_PAGE16:
                assert pi + 1 == 16 and keys[sec][num] == IONIC_III_PAGE16_PRINTED_KEYS[num-14]
                stem, source_options = IONIC_III_PAGE16[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 3 and num in IONIC_III_PAGE17:
                assert pi + 1 == 17 and keys[sec][num] == IONIC_III_PAGE17_PRINTED_KEYS[num-28]
                stem, source_options = IONIC_III_PAGE17[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 3 and num in IONIC_III_PAGE18:
                assert pi + 1 == 18 and keys[sec][num] == IONIC_III_PAGE18_PRINTED_KEYS[num-40]
                stem, source_options = IONIC_III_PAGE18[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-ionic-equilibrium' and sec == 3 and num in IONIC_III_PAGE19:
                assert pi + 1 == 19 and keys[sec][num] == IONIC_III_PAGE19_PRINTED_KEYS[num-52]
                stem, source_options = IONIC_III_PAGE19[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 3 and num in EQUILIBRIUM_III_PAGE17:
                assert pi + 1 == 17 and keys[sec][num] == EQUILIBRIUM_III_PAGE17_PRINTED_KEYS[num-55]
                stem, source_options = EQUILIBRIUM_III_PAGE17[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 3 and num in EQUILIBRIUM_III_PAGE16:
                assert pi + 1 == 16 and keys[sec][num] == EQUILIBRIUM_III_PAGE16_PRINTED_KEYS[num-48]
                stem, source_options = EQUILIBRIUM_III_PAGE16[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 3 and num in EQUILIBRIUM_III_PAGE15:
                assert pi + 1 == 15 and keys[sec][num] == EQUILIBRIUM_III_PAGE15_PRINTED_KEYS[num-42]
                stem, source_options = EQUILIBRIUM_III_PAGE15[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 3 and num in EQUILIBRIUM_III_PAGE14:
                assert pi + 1 == 14 and keys[sec][num] == EQUILIBRIUM_III_PAGE14_PRINTED_KEYS[num-30]
                stem, source_options = EQUILIBRIUM_III_PAGE14[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 3 and num in EQUILIBRIUM_III_PAGE13:
                assert pi + 1 == 13 and keys[sec][num] == EQUILIBRIUM_III_PAGE13_PRINTED_KEYS[num-17]
                stem, source_options = EQUILIBRIUM_III_PAGE13[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 3 and num in EQUILIBRIUM_III_PAGE12:
                assert pi + 1 == 12 and keys[sec][num] == EQUILIBRIUM_III_PAGE12_PRINTED_KEYS[num-8]
                stem, source_options = EQUILIBRIUM_III_PAGE12[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 3 and num in EQUILIBRIUM_III_PAGE11:
                assert pi + 1 == 11 and keys[sec][num] == EQUILIBRIUM_III_PAGE11_PRINTED_KEYS[num-1]
                stem, source_options = EQUILIBRIUM_III_PAGE11[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 2 and num in EQUILIBRIUM_II_PAGE9:
                assert pi + 1 == 9 and keys[sec][num] == EQUILIBRIUM_II_PAGE9_PRINTED_KEYS[num-1]
                stem, source_options = EQUILIBRIUM_II_PAGE9[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 2 and num in EQUILIBRIUM_II_PAGE10:
                assert pi + 1 == 10 and keys[sec][num] == EQUILIBRIUM_II_PAGE10_PRINTED_KEYS[num-9]
                stem, source_options = EQUILIBRIUM_II_PAGE10[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 1 and num in EQUILIBRIUM_I_PAGE8:
                assert pi + 1 == 8 and keys[sec][num] == EQUILIBRIUM_I_PAGE8_PRINTED_KEYS[num-63]
                stem, source_options = EQUILIBRIUM_I_PAGE8[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 1 and num in EQUILIBRIUM_I_PAGE7:
                assert pi + 1 == 7 and keys[sec][num] == EQUILIBRIUM_I_PAGE7_PRINTED_KEYS[num-53]
                stem, source_options = EQUILIBRIUM_I_PAGE7[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 1 and num in EQUILIBRIUM_I_PAGE2:
                assert pi + 1 == 2 and keys[sec][num] == EQUILIBRIUM_I_PAGE2_PRINTED_KEYS[num-1]
                stem, source_options = EQUILIBRIUM_I_PAGE2[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 1 and num in EQUILIBRIUM_I_PAGE5:
                assert pi + 1 == 5 and keys[sec][num] == EQUILIBRIUM_I_PAGE5_PRINTED_KEYS[num-32]
                stem, source_options = EQUILIBRIUM_I_PAGE5[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 1 and num in EQUILIBRIUM_I_PAGE4:
                assert pi + 1 == 4 and keys[sec][num] == EQUILIBRIUM_I_PAGE4_PRINTED_KEYS[num-22]
                stem, source_options = EQUILIBRIUM_I_PAGE4[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 1 and num in EQUILIBRIUM_I_PAGE3:
                assert pi + 1 == 3 and keys[sec][num] == EQUILIBRIUM_I_PAGE3_PRINTED_KEYS[num-11]
                stem, source_options = EQUILIBRIUM_I_PAGE3[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-equilibrium' and sec == 1 and num in EQUILIBRIUM_I_PAGE6:
                assert pi + 1 == 6 and keys[sec][num] == 'ABCD'[int(EQUILIBRIUM_I_PAGE6_PRINTED_KEYS[num-41])-1]
                stem, source_options = EQUILIBRIUM_I_PAGE6[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 1 and num in BONDING_I_PAGE2:
                assert pi + 1 == 2 and keys[sec][num] == BONDING_I_PAGE2_PRINTED_KEYS[num-1]
                stem, source_options = BONDING_I_PAGE2[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 1 and num in BONDING_I_PAGE3:
                assert pi + 1 == 3 and keys[sec][num] == BONDING_I_PAGE3_PRINTED_KEYS[num-15]
                stem, source_options = BONDING_I_PAGE3[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 1 and num in BONDING_I_PAGE4:
                assert pi + 1 == 4 and keys[sec][num] == BONDING_I_PAGE4_PRINTED_KEYS[num-29]
                stem, source_options = BONDING_I_PAGE4[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 1 and num in BONDING_I_PAGE6:
                assert pi + 1 == 6 and keys[sec][num] == BONDING_I_PAGE6_PRINTED_KEYS[num-58]
                stem, source_options = BONDING_I_PAGE6[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 1 and num in BONDING_I_PAGE7:
                assert pi + 1 == 7 and keys[sec][num] == BONDING_I_PAGE7_PRINTED_KEYS[num-77]
                stem, source_options = BONDING_I_PAGE7[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 1 and num in BONDING_I_PAGE8:
                assert pi + 1 == 8 and keys[sec][num] == BONDING_I_PAGE8_PRINTED_KEYS[num-91]
                stem, source_options = BONDING_I_PAGE8[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 1 and num in BONDING_I_PAGE9:
                assert pi + 1 == 9 and keys[sec][num] == BONDING_I_PAGE9_PRINTED_KEYS[num-107]
                stem, source_options = BONDING_I_PAGE9[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 2 and num in BONDING_II_PAGE10:
                assert pi + 1 == 10 and keys[sec][num] == BONDING_II_PAGE10_PRINTED_KEYS[num-1]
                stem, source_options = BONDING_II_PAGE10[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 2 and num in BONDING_II_PAGE11:
                assert pi + 1 == 11 and keys[sec][num] == BONDING_II_PAGE11_PRINTED_KEYS[num]
                stem, source_options = BONDING_II_PAGE11[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 2 and num in BONDING_II_PAGE12:
                assert pi + 1 == 12 and keys[sec][num] == BONDING_II_PAGE12_PRINTED_KEYS[num-23]
                stem, source_options = BONDING_II_PAGE12[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 2 and num in BONDING_II_PAGE13:
                assert pi + 1 == 13 and keys[sec][num] == BONDING_II_PAGE13_PRINTED_KEYS[num-36]
                stem, source_options = BONDING_II_PAGE13[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 2 and num in BONDING_II_PAGE14:
                assert pi + 1 == 14 and keys[sec][num] == BONDING_II_PAGE14_PRINTED_KEYS[num-45]
                stem, source_options = BONDING_II_PAGE14[num]
                opts = dict(zip('ABCD', source_options))
                if num == 53:
                    assert CROSS_PAGE_REVIEWED[slug, sec, num][:2] == (stem, source_options)
            if slug == 'chemistry-chemical-bonding' and sec == 2 and num in BONDING_II_PAGE15:
                assert pi + 1 == 15 and keys[sec][num] == BONDING_II_PAGE15_PRINTED_KEYS[num-55]
                stem, source_options = BONDING_II_PAGE15[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 2 and num in BONDING_II_PAGE16:
                assert pi + 1 == 16 and keys[sec][num] == BONDING_II_PAGE16_PRINTED_KEYS[num-64]
                stem, source_options = BONDING_II_PAGE16[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 3 and num in BONDING_III_PAGE17:
                assert pi + 1 == 17 and keys[sec][num] == BONDING_III_PAGE17_PRINTED_KEYS[num-1]
                stem, source_options = BONDING_III_PAGE17[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 3 and num in BONDING_III_PAGE18:
                assert pi + 1 == 18 and keys[sec][num] == BONDING_III_PAGE18_PRINTED_KEYS[num-15]
                stem, source_options = BONDING_III_PAGE18[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 3 and num in BONDING_III_PAGE19:
                assert pi + 1 == 19 and keys[sec][num] == BONDING_III_PAGE19_PRINTED_KEYS[num-29]
                stem, source_options = BONDING_III_PAGE19[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 3 and num in BONDING_III_PAGE20:
                assert pi + 1 == 20 and keys[sec][num] == BONDING_III_PAGE20_PRINTED_KEYS[num-43]
                stem, source_options = BONDING_III_PAGE20[num]
                opts = dict(zip('ABCD', source_options))
            if slug == 'chemistry-chemical-bonding' and sec == 3 and num in BONDING_III_PAGE21:
                assert pi + 1 == 21 and keys[sec][num] == BONDING_III_PAGE21_PRINTED_KEYS[num-54]
                stem, source_options = BONDING_III_PAGE21[num]
                opts = dict(zip('ABCD', source_options))
            if (slug, sec, num) in CROSS_PAGE_REVIEWED:
                stem, source_options, source_page, printed_key = CROSS_PAGE_REVIEWED[slug, sec, num]
                assert pi + 1 == source_page and keys[sec][num] == printed_key
                opts = dict(zip('ABCD', source_options))
            if (slug, sec, num) == ('chemistry-amines', 1, 36):
                # PDF p.5: the custom triple-bond glyph becomes a stray vector arrow.
                opts['A'] = r'$\mathrm{Ph{-}N{\equiv}C}$ (Phenyl isocyanide)'
            if (slug, sec, num) == ('chemistry-haloalkanes-and-haloarenes',1,9):
                opts = {
                    'A': '$\\mathrm{C}_6\\mathrm{H}_5\\mathrm{CH}_2^{+}$',
                    'B': '$(\\mathrm{CH}_3)_3\\mathrm{C}^{+}$',
                    'C': '$(\\mathrm{C}_6\\mathrm{H}_5)_3\\mathrm{C}^{+}$',
                    'D': '$(\\mathrm{C}_6\\mathrm{H}_5)_2\\mathrm{CH}^{+}$',
                }
            if '$' not in stem: stem = latexize(stem)
            if opts: opts = {label: latexize(value) for label, value in opts.items()}
            if opts:
                for label in 'ABCD':
                    if (slug, sec, num, label) in INLINE_WATERMARK_SLASH and opts[label].endswith('/'):
                        opts[label] = opts[label][:-1]
            if (slug, sec, num) == ('chemistry-alcohols-phenols-and-ethers',3,15) or (slug, sec, num) in REACTION_ROW_PANELS:
                # Complete source formulae occupy PDF-checked answer row PNGs;
                # duplicating sorted extraction interleaves their substituents.
                opts = {label: '' for label in 'ABCD'}
            if (slug, sec, num) == ('chemistry-reaction-mechanism',2,27):
                # Four complete charged structures are already mapped to A-D.
                # Their raised + glyphs must not also be stray stem/choice text.
                stem = 'Which of the following is the most stable carbocation?'
                opts = {label: '' for label in 'ABCD'}
            if opts:
                last = SUBSECTION_FOOTER.sub('', CHOICE_FOOTER.sub('', opts['D']))
                # This subsection starts directly after the final choice on the
                # same PDF page, without the blank line used by other headings.
                last = re.sub(r'\n\s*HYPERCONJUGATION\s*$', '', last)
                # The diagonal publisher watermark contributes an isolated '/'
                # after choice (4) in 62 two-column question boxes. It is not
                # a printed answer or division sign (checked against source
                # pages for Chemistry Alcohols I Q15 and Physics I Q5).
                last = re.sub(r'\n\s*/\s*$', '', last)
                opts['D'] = re.sub(r'\n\s*\(\s*(?:[1-4])?\s*$', '', last).strip()
            figure_names = []
            figure_locations = []
            regions = figure_rects(doc[pi], box)
            if slug == 'chemistry-reaction-mechanism' and sec == 1 and num in REACTION_I_PAGE4_PANELS:
                regions = [pymupdf.Rect(bounds) for bounds in REACTION_I_PAGE4_PANELS[num]]
            if slug == 'chemistry-reaction-mechanism' and sec == 1 and num in REACTION_I_PAGE5_PANELS:
                regions = [pymupdf.Rect(bounds) for bounds in REACTION_I_PAGE5_PANELS[num]]
            if slug == 'chemistry-reaction-mechanism' and sec == 1 and num in REACTION_I_PAGE6_PANELS:
                regions = [pymupdf.Rect(bounds) for bounds in REACTION_I_PAGE6_PANELS[num]]
            if slug == 'chemistry-reaction-mechanism' and sec == 1 and num in REACTION_I_PAGE7_PANELS:
                regions = [pymupdf.Rect(bounds) for bounds in REACTION_I_PAGE7_PANELS[num]]
            if slug == 'chemistry-reaction-mechanism' and sec == 2 and num in REACTION_II_PAGE8_9_PANELS:
                regions = [pymupdf.Rect(bounds) for bounds in REACTION_II_PAGE8_9_PANELS[num]]
            if slug == 'chemistry-reaction-mechanism' and sec == 2 and num in REACTION_II_PAGE10_12_PANELS:
                regions = [pymupdf.Rect(bounds) for bounds in REACTION_II_PAGE10_12_PANELS[num]]
            if slug == 'chemistry-reaction-mechanism' and sec == 3 and num in REACTION_III_PANELS:
                regions = [pymupdf.Rect(bounds) for bounds in REACTION_III_PANELS[num]]
            if (slug, sec, num) == ('chemistry-reaction-mechanism', 1, 18):
                # The sole vertical Cl bond is now faithfully typeset in choice A.
                regions = []
            if (slug, sec, num) == ('chemistry-reaction-mechanism', 1, 22):
                regions = [pymupdf.Rect(bounds) for bounds in REACTION_I_Q22_PANELS]
            if slug == 'chemistry-classification-and-nomenclature' and sec == 1 and pi + 1 in (2, 3):
                panels = CLASSIFICATION_I_PAGE2_PANELS if pi + 1 == 2 else CLASSIFICATION_I_PAGE3_PANELS
                if num in panels and (pi + 1 == 2 or num == 22):
                    # Q17/Q20 grids and p.4 structures instead use source-panel
                    # bounds below, after automatic fragment collection.
                    regions = [pymupdf.Rect(r) for r in panels[num]]
            if (slug, sec, num) == ('chemistry-solutions', 3, 54):
                # PDF p.17: the three automatic crops divide one labelled graph
                # into a vertical axis, bare line and horizontal axis. Keep one
                # complete source figure in the stem, never on answer choice A.
                regions = [pymupdf.Rect(SOLUTIONS_III_Q54_GRAPH)]
            if (slug, sec, num) == ('chemistry-alcohols-phenols-and-ethers', 3, 4):
                # The two existing auto crops show only the products: the first
                # omits the reactants and the second even omits chlorobenzene.
                # Keep each entire (b)/(e) reaction inside its stem row; leave
                # the letter labels in the text, not in the diagram image.
                regions = [pymupdf.Rect(345, 151, 546, 189),
                           pymupdf.Rect(345, 243, 459, 294)]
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
            # Two printed reaction diagrams begin above their question-number baseline.
            # Extend the clipping box only for their explicitly reviewed crops.
            crop_box = box
            if (slug, sec, num) in {('chemistry-amines',3,4), ('chemistry-reaction-mechanism',2,22),
                                    ('chemistry-classification-and-nomenclature',3,13),
                                    ('chemistry-classification-and-nomenclature',1,33),
                                    ('chemistry-classification-and-nomenclature',1,34),
                                    ('chemistry-classification-and-nomenclature',1,41),
                                    ('chemistry-classification-and-nomenclature',3,7),
                                    ('chemistry-classification-and-nomenclature',3,14),
                                    ('chemistry-classification-and-nomenclature',3,17),
                                    ('chemistry-amines',3,38),
                                    ('chemistry-haloalkanes-and-haloarenes',3,10),
                                    ('chemistry-reaction-mechanism',3,28),
                                    ('chemistry-haloalkanes-and-haloarenes',1,24)}:
                crop_box = pymupdf.Rect(box.x0, box.y0-55, box.x1, box.y1)
            parts = [(pi, crop_box, regions)] + [
                (other_pi, other_box, figure_rects(doc[other_pi], other_box))
                for other_pi, other_box in continuations[i]
            ]
            if (slug, sec, num) == ('chemistry-purification-and-analysis', 2, 6):
                # PDF p.4: complete azobenzene option (3) spans two vector
                # fragments on the continuing right column. Crop its whole
                # molecule once, without the neighbouring (3)/(4) markers.
                assert len(parts) == 2 and len(parts[0][2]) == 2 and len(parts[1][2]) == 3
                continued_pi, continued_box, right = parts[1]
                parts[1] = (continued_pi, continued_box,
                            [right[0], pymupdf.Rect(PURIFICATION_EX2_Q6_AZO_PANEL)])
            if (slug, sec, num) in STEM_STRUCTURE_PANELS:
                parts = [(pi + page_offset, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for page_offset, bounds in STEM_STRUCTURE_PANELS[slug, sec, num]]
            if slug == 'chemistry-classification-and-nomenclature' and sec == 1 and num in (CLASSIFICATION_I_PAGE4_PANELS | CLASSIFICATION_I_PAGE5_PANELS):
                panel = pymupdf.Rect((CLASSIFICATION_I_PAGE4_PANELS | CLASSIFICATION_I_PAGE5_PANELS)[num])
                parts = [(pi, panel, [panel])]  # one complete source compound, not fragments
            if slug == 'chemistry-classification-and-nomenclature' and sec == 1 and num in CLASSIFICATION_I_PAGE6_PANELS:
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in CLASSIFICATION_I_PAGE6_PANELS[num]]
            if (slug, sec, num) == ('chemistry-classification-and-nomenclature', 2, 2):
                panel = pymupdf.Rect(CLASSIFICATION_II_Q2_POLYENE)
                parts = [(pi, panel, [panel])]  # full methyl/hydrogen/polyene skeleton
            if slug == 'chemistry-classification-and-nomenclature' and sec == 2 and num in CLASSIFICATION_II_PAGE8_PANELS:
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in CLASSIFICATION_II_PAGE8_PANELS[num]]
            if (slug, sec, num) == ('chemistry-classification-and-nomenclature', 2, 17):
                panel = pymupdf.Rect(CLASSIFICATION_II_Q17_COMPOUND)
                parts = [(pi, panel, [panel])]  # aryl substituent, alkene and X in one stem
            if slug == 'chemistry-classification-and-nomenclature' and sec == 3 and num in CLASSIFICATION_III_PAGE10_PANELS:
                panel = pymupdf.Rect(CLASSIFICATION_III_PAGE10_PANELS[num])
                parts = [(pi, panel, [panel])]  # all substituents and labels in one stem
            if slug == 'chemistry-classification-and-nomenclature' and sec == 3 and num in (16, 17):
                panel = pymupdf.Rect(CLASSIFICATION_III_PAGE11_PANELS[num])
                parts = [(pi, panel, [panel])]
            if (slug, sec, num) == ('chemistry-classification-and-nomenclature', 3, 18):
                # Keep B and C, replacing only D's clip that omitted the carbonyl O.
                assert len(parts) == 1 and len(parts[0][2]) == 3
                d_panel = pymupdf.Rect(CLASSIFICATION_III_PAGE11_PANELS[18])
                parts = [(pi, parts[0][1], parts[0][2][:2]), (pi, d_panel, [d_panel])]
            if slug == 'chemistry-classification-and-nomenclature' and sec == 3 and num in CLASSIFICATION_III_PAGE12_PANELS:
                panel = pymupdf.Rect(CLASSIFICATION_III_PAGE12_PANELS[num])
                parts = [(pi, panel, [panel])]  # full matching table or whole molecule
            if (slug, sec, num) == ('chemistry-classification-and-nomenclature', 3, 27):
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in CLASSIFICATION_III_PAGE13_PANELS[27]]
            if (slug, sec, num) == ('chemistry-haloalkanes-and-haloarenes', 1, 13):
                panel = pymupdf.Rect(HALOALKANES_I_Q13_PANEL)
                parts = [(pi, panel, [panel])]  # labelled tertiary/secondary/primary/methyl halides
            if (slug, sec, num) == ('chemistry-haloalkanes-and-haloarenes', 1, 14):
                panel = pymupdf.Rect(HALOALKANES_I_Q14_REACTION)
                parts = [(pi, panel, [panel])]  # both reagent arrows, A(gas), B and C
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 1 and num in (21, 22):
                panels = (HALOALKANES_I_Q21_CHOICE_PANELS if num == 21
                          else HALOALKANES_I_Q22_CHOICE_PANELS)
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in panels]  # complete choice molecules/reactions
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 1 and num in (28, 30, 31):
                panels = {28: HALOALKANES_I_Q28_PANELS, 30: HALOALKANES_I_Q30_PANELS,
                          31: HALOALKANES_I_Q31_PANELS}[num]
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in panels]
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 2 and num in HALOALKANES_II_PAGE6_PANELS:
                panels = HALOALKANES_II_PAGE6_PANELS[num]
                crop_parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)]) for bounds in panels]
                parts = parts + crop_parts if num == 1 else crop_parts
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 2 and num in HALOALKANES_II_LAST_PANELS:
                crop_parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                              for bounds in HALOALKANES_II_LAST_PANELS[num]]
                parts = (crop_parts + [(pi, rect, [rect]) for rect in parts[0][2][1:]]
                         if num in (8, 17) else crop_parts)
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 3 and num in (2, 4):
                panels = ([HALOALKANES_III_Q2_PANEL] if num == 2 else HALOALKANES_III_Q4_PANELS)
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)]) for bounds in panels]
            if (slug, sec, num) == ('chemistry-haloalkanes-and-haloarenes', 3, 14):
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in HALOALKANES_III_Q14_PANELS]
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 3 and num in HALOALKANES_III_LAST_PANELS:
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in HALOALKANES_III_LAST_PANELS[num]]
            if (slug, sec, num) == ('chemistry-haloalkanes-and-haloarenes', 3, 24):
                parts = []  # fully typeset CH3 branches on each answer, no stray structure fragments
            if slug == 'chemistry-atomic-structure' and sec == 1 and num in ATOMIC_I_LEVEL_DIAGRAMS:
                # Q69's arrow chart was entirely missed by automatic vector detection.
                # Q71's earlier crop included wording above its top energy level.
                panel = pymupdf.Rect(ATOMIC_I_LEVEL_DIAGRAMS[num])
                parts = [(pi, panel, [panel])]
            if (slug, sec, num) == ('chemistry-coordination-compounds', 1, 69):
                panel = pymupdf.Rect(COORDINATION_I_Q69_DIAGRAM)
                parts = [(pi, panel, [panel])]
            if slug == 'chemistry-p-block' and sec == 3 and num in PBLOCK_III_PAGE12_DIAGRAM:
                panel = pymupdf.Rect(PBLOCK_III_PAGE12_DIAGRAM[num])
                parts = [(pi, panel, [panel])]
            if slug == 'chemistry-p-block' and sec == 2 and num in PBLOCK_II_TABLES:
                panel = pymupdf.Rect(PBLOCK_II_TABLES[num])
                parts = [(pi, panel, [panel])]  # source matching table, not a numbered answer
            if (slug, sec, num) in REACTION_ROW_PANELS:
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in REACTION_ROW_PANELS[slug, sec, num]]
            if (slug, sec, num) == ('chemistry-chemical-equilibrium', 3, 49):
                # Keep the entire labelled Kc arrow as one diagram-only stem
                # crop: four auto-extracted overlapping text/vector fragments
                # are not independently meaningful images.
                panel = pymupdf.Rect(EQUILIBRIUM_III_Q49_CHART)
                parts = [(pi, panel, [panel])]
            if (slug, sec, num) == ('chemistry-atomic-structure', 3, 35):
                # Complete printed choice tables replace the one auto-vector
                # fragment which contained only the middle of choice (2).
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in ATOMIC_III_Q35_CHOICE_PANELS]
            if (slug, sec, num) == ('chemistry-chemical-bonding', 1, 89):
                # One whole hydrogen-bond structure per answer; auto-vector
                # detection found only two fragments and misassigned both.
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in BONDING_I_Q89_PANELS]
            if (slug, sec, num) == ('chemistry-chemical-bonding', 3, 19):
                # Printed CO2/H2O diagrams, one complete structure pair per
                # choice. Text extraction loses their bond and angle geometry.
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in BONDING_III_Q19_PANELS]
            if (slug, sec, num) == ('chemistry-chemical-bonding', 3, 35):
                # Restore BOTH source matching columns including the full
                # ketone/carbonyl bonds, not just their extracted fragment.
                panel = pymupdf.Rect(BONDING_III_Q35_TABLE)
                parts = [(pi, panel, [panel])]
            if (slug, sec, num) == ('chemistry-chemical-kinetics', 1, 65):
                # The auto-detected fragment covered only printed choice (2).
                # Crop all three complete printed graphs in numbered choice order.
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in KINETICS_I_Q65_CHOICE_PANELS]
            if (slug, sec, num) == ('chemistry-chemical-kinetics', 2, 19):
                # Seven incomplete auto-components include duplicated axis text;
                # keep one entire labelled energy profile per printed option.
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in KINETICS_II_Q19_CHOICE_PANELS]
            if (slug, sec, num) == ('chemistry-chemical-kinetics', 2, 21):
                # The auto-component saw the heading but omitted the actual graph.
                box = pymupdf.Rect(KINETICS_II_Q21_GRAPH_PANEL)
                parts = [(pi, box, [box])]
            if (slug, sec, num) == ('chemistry-chemical-kinetics', 3, 21):
                # Automated components clipped both labelled axes from every
                # printed endothermic/exothermic energy-profile choice.
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in KINETICS_III_Q21_CHOICE_PANELS]
            if (slug, sec, num) == ('chemistry-chemical-kinetics', 3, 31):
                # Text sorting interleaves the two matching columns; preserve
                # their complete aligned rows and exponent from the PDF.
                box = pymupdf.Rect(KINETICS_III_Q31_TABLE)
                parts = [(pi, box, [box])]
            if (slug, sec, num) == ('chemistry-mole-concept', 2, 22):
                # Both numbered lists and the printed instructions; the four
                # (a)–(d) answer codes follow separately as text options.
                box = pymupdf.Rect(MOLE_II_Q22_MATCHING_TABLE)
                parts = [(pi, box, [box])]
            if (slug, sec, num) == ('chemistry-redox-reactions', 1, 22):
                # Keep List I and List II horizontally aligned, including the
                # fifth state and A–D code header; answer rows stay as text.
                panel = pymupdf.Rect(REDOX_I_Q22_MATCHING_LIST)
                parts = [(pi, panel, [panel])]
            if slug == 'chemistry-chemical-bonding' and sec == 2 and num in BONDING_II_PAGE11_TABLES:
                # These are *stem* tables: PDF text sorting loses their two
                # matching columns; leave the four code choices as text.
                panel = pymupdf.Rect(BONDING_II_PAGE11_TABLES[num])
                parts = [(pi, panel, [panel])]
            if (slug, sec, num) == ('chemistry-chemical-bonding', 2, 34):
                # Preserve both printed columns and their code header in the
                # stem; the four rankings below remain separate text choices.
                panel = pymupdf.Rect(BONDING_II_Q34_TABLE)
                parts = [(pi, panel, [panel])]
            if slug == 'chemistry-chemical-bonding' and sec == 2 and num in BONDING_II_PAGE13_TABLES:
                # Both printed matching columns precede the four text answers.
                # Q43's panel also retains the 'Select the correct option' line.
                panel = pymupdf.Rect(BONDING_II_PAGE13_TABLES[num])
                parts = [(pi, panel, [panel])]
            if slug == 'chemistry-chemical-bonding' and sec == 2 and num in BONDING_II_PAGE14_PANELS:
                # Replace the clipped Q45 curve; preserve Q47/Q50 lists as
                # intact stem panels. None of these panels contain answer rows.
                panel = pymupdf.Rect(BONDING_II_PAGE14_PANELS[num])
                parts = [(pi, panel, [panel])]
            if (slug, sec, num) == ('chemistry-chemical-bonding', 2, 59):
                # Keep both columns, the two-line shape, and selection prompt.
                panel = pymupdf.Rect(BONDING_II_Q59_TABLE)
                parts = [(pi, panel, [panel])]
            if slug == 'chemistry-alcohols-phenols-and-ethers' and sec == 1:
                if num in ALCOHOLS_I_TEXT_ONLY:
                    # Misassigned bitmap fragments (including reagents on answer
                    # cards) are fully represented by the printed text above.
                    parts = []
                elif num in ALCOHOLS_I_CHOICE_PANELS or num in ALCOHOLS_I_PAGE4_PANELS:
                    panels = (ALCOHOLS_I_CHOICE_PANELS.get(num)
                              or ALCOHOLS_I_PAGE4_PANELS[num])
                    parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                             for bounds in panels]
                elif num == 34:
                    panel = pymupdf.Rect(ALCOHOLS_I_Q34_STEM)
                    parts = [(pi, panel, [panel])]
            if slug == 'chemistry-alcohols-phenols-and-ethers' and sec == 2 and num in ALCOHOLS_II_PAGE7_PANELS:
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in ALCOHOLS_II_PAGE7_PANELS[num]]
            if (slug, sec, num) == ('chemistry-alcohols-phenols-and-ethers', 2, 8):
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in ALCOHOLS_II_Q8_PANELS]
            if (slug, sec, num) == ('chemistry-alcohols-phenols-and-ethers', 2, 16):
                parts = []  # all four printed structures are typeset in the options
            if slug == 'chemistry-alcohols-phenols-and-ethers' and sec == 2 and num in ALCOHOLS_II_PAGE10_PANELS:
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in ALCOHOLS_II_PAGE10_PANELS[num]]
            if (slug, sec, num) == ('chemistry-amines', 1, 15):
                parts = []  # complete ionic salt is now in the checked stem
            if (slug, sec, num) == ('chemistry-amines', 1, 17):
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in AMINES_I_Q17_CHOICE_PANELS]
            if (slug, sec, num) == ('chemistry-amines', 1, 26):
                panel = pymupdf.Rect(AMINES_I_Q26_REACTION_PANEL)
                parts = [(pi, panel, [panel])]
            if (slug, sec, num) == ('chemistry-amines', 1, 29):
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in AMINES_I_Q29_PANELS]
            if (slug, sec, num) == ('chemistry-amines', 2, 1):
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in AMINES_II_Q1_PANELS]
            if (slug, sec, num) == ('chemistry-amines', 2, 4):
                panel = pymupdf.Rect(AMINES_II_Q4_REACTION_PANEL)
                parts = [(pi, panel, [panel])]
            if (slug, sec, num) == ('chemistry-amines', 2, 6):
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in AMINES_II_Q6_CHOICE_PANELS]
            if (slug, sec, num) == ('chemistry-amines', 2, 14):
                # One whole molecule per option, including D's second ethyl.
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in AMINES_II_Q14_CHOICE_PANELS]
            if (slug, sec, num) == ('chemistry-amines', 2, 15):
                panel = pymupdf.Rect(AMINES_II_Q15_REACTION)
                parts = [(pi, panel, [panel])]
            if (slug, sec, num) == ('chemistry-amines', 2, 18):
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in AMINES_II_Q18_PANELS]
            if (slug, sec, num) == ('chemistry-amines', 2, 19):
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in AMINES_II_Q19_CHOICE_PANELS]
            if (slug, sec, num) == ('chemistry-amines', 2, 21):
                # Preserve the four existing, source-complete product crops;
                # add the missing nitrobenzene reaction as their stem image.
                panel = pymupdf.Rect(AMINES_II_Q21_REACTION)
                parts = [(pi, panel, [panel])] + parts
            if slug == 'chemistry-amines' and sec == 2 and num in (24, 25, 26, 27):
                panels = {24: AMINES_II_Q24_CHOICES, 25: AMINES_II_Q25_PANELS,
                          26: AMINES_II_Q26_CHOICES, 27: AMINES_II_Q27_PANELS}[num]
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in panels]
            if slug == 'physics-basic-mathematics-and-vectors' and sec == 1 and num in (5, 14):
                panel = pymupdf.Rect(PHYSICS_I_Q5_GRAPH if num == 5 else PHYSICS_I_Q14_MACHINE)
                parts = [(pi, panel, [panel])]
            if (slug, sec, num) == ('chemistry-amines', 3, 1):
                panel = pymupdf.Rect(AMINES_III_Q1_REACTION)
                parts = [(pi, panel, [panel])] + parts
            if (slug, sec, num) == ('chemistry-amines', 3, 2):
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in AMINES_III_Q2_PANELS]
            if (slug, sec, num) == ('chemistry-amines', 3, 3):
                panel = pymupdf.Rect(AMINES_III_Q3_REACTION)
                parts = [(pi, panel, [panel])]
            if (slug, sec, num) == ('chemistry-amines', 3, 5):
                panel = pymupdf.Rect(AMINES_III_Q5_REACTION)
                parts = [(pi, panel, [panel])]
            if (slug, sec, num) == ('chemistry-amines', 3, 8):
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in AMINES_III_Q8_CHOICE_PANELS]
            if (slug, sec, num) == ('chemistry-amines', 3, 15):
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in AMINES_III_Q15_PANELS]
            if slug == 'chemistry-amines' and sec == 3 and num in AMINES_III_PANELS:
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in AMINES_III_PANELS[num]]
            if slug == 'chemistry-amines' and sec == 3 and num in (36,37):
                parts = []  # Complete source structure is typeset in each option.
            if (slug, sec, num) in {('chemistry-amines', 2, 9),
                                    ('chemistry-amines', 2, 10),
                                    ('chemistry-amines', 2, 11)}:
                panels = {9:AMINES_II_Q9_PANELS, 10:AMINES_II_Q10_CHOICE_PANELS,
                          11:AMINES_II_Q11_CHOICE_PANELS}[num]
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in panels]
            if slug == 'chemistry-alcohols-phenols-and-ethers' and sec == 3:
                # Printed exercise III pp. 11–13: use complete molecular/reaction
                # panels instead of bitmap fragments and sorted substituent text.
                if num in ALCOHOLS_III_PANELS:
                    parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                             for bounds in ALCOHOLS_III_PANELS[num]]
                elif num in (11, 13, 16):
                    # These rows are fully represented in checked LaTeX; the
                    # detected fragments duplicate or omit important symbols.
                    parts = []
            if slug == 'chemistry-reaction-mechanism' and sec == 3 and num in REACTION_III_PANELS:
                parts = [(pi, pymupdf.Rect(bounds), [pymupdf.Rect(bounds)])
                         for bounds in REACTION_III_PANELS[num]]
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
            if opts and figure_locations and (slug, sec, num) not in (STEM_ONLY_MANUAL_FIGURES | STEM_ONLY_LABELLED_FIGURES):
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
            if slug == 'chemistry-reaction-mechanism' and sec == 1 and num in REACTION_I_PAGE4_PANELS:
                assert len(figure_names) == len(REACTION_I_PAGE4_PANELS[num])
                option_figures = ({label:[figure_names[i]] for i,label in enumerate('ABCD')}
                                  if num in (28,34) else {})
            if slug == 'chemistry-reaction-mechanism' and sec == 1 and num in REACTION_I_PAGE5_PANELS:
                assert len(figure_names) == len(REACTION_I_PAGE5_PANELS[num])
                option_figures = ({label:[figure_names[i]] for i,label in enumerate('ABCD' if num == 37 else 'ABC')}
                                  if num != 36 else {})
            if slug == 'chemistry-reaction-mechanism' and sec == 1 and num in REACTION_I_PAGE6_PANELS:
                assert len(figure_names) == len(REACTION_I_PAGE6_PANELS[num])
                option_figures = ({label:[figure_names[i]] for i,label in enumerate('ABCD')}
                                  if num in (49,51) else {})
            if slug == 'chemistry-reaction-mechanism' and sec == 1 and num in REACTION_I_PAGE7_PANELS:
                assert len(figure_names) == 3
                option_figures = {label:[figure_names[i]] for i,label in enumerate('BCD')}
            if slug == 'chemistry-reaction-mechanism' and sec == 2 and num in REACTION_II_PAGE8_9_PANELS:
                assert len(figure_names) == len(REACTION_II_PAGE8_9_PANELS[num])
                option_figures = ({label:[figure_names[i]] for i,label in enumerate('ABCD')}
                                  if num in (1,12) else {})
            if slug == 'chemistry-reaction-mechanism' and sec == 2 and num in REACTION_II_PAGE10_12_PANELS:
                assert len(figure_names) == len(REACTION_II_PAGE10_12_PANELS[num])
                option_figures = ({label:[figure_names[i]] for i,label in enumerate('ABCD')}
                                  if num in (20,23,24,26) else {})
            if slug == 'chemistry-reaction-mechanism' and sec == 3 and num in REACTION_III_PANELS:
                assert len(figure_names) == len(REACTION_III_PANELS[num]), (num, len(figure_names), len(REACTION_III_PANELS[num]))
                option_figures = ({label:[figure_names[i]] for i,label in enumerate('ABCD')}
                                  if num in (4,5,6,13,17,22) else {})
            if slug == 'chemistry-classification-and-nomenclature' and sec == 3 and num in CLASSIFICATION_III_PAGE10_PANELS:
                assert len(figure_names) == 1
                option_figures = {}  # source drawing precedes the text-only choices
            if slug == 'chemistry-classification-and-nomenclature' and sec == 3 and num in (16, 17):
                assert len(figure_names) == 1
                option_figures = {}  # printed branched molecule is part of the question
            if (slug, sec, num) == ('chemistry-classification-and-nomenclature', 3, 18):
                assert len(figure_names) == 3
                option_figures = {letter: [figure_names[i]] for i, letter in enumerate('BCD')}
            if slug == 'chemistry-classification-and-nomenclature' and sec == 3 and num in CLASSIFICATION_III_PAGE12_PANELS:
                assert len(figure_names) == 1
                option_figures = {}  # table/molecule appears before four text-only codes/names
            if (slug, sec, num) == ('chemistry-classification-and-nomenclature', 3, 27):
                assert len(figure_names) == 4
                option_figures = {letter: [figure_names[i]] for i, letter in enumerate('ABCD')}
            if (slug, sec, num) == ('chemistry-haloalkanes-and-haloarenes', 1, 13):
                assert len(figure_names) == 1
                option_figures = {}  # (a)–(d) are in the stem, codes are the four choices
            if (slug, sec, num) == ('chemistry-haloalkanes-and-haloarenes', 1, 14):
                assert len(figure_names) == 1
                option_figures = {}  # two-step reaction precedes four text-only products
            if (slug, sec, num) == ('chemistry-haloalkanes-and-haloarenes', 1, 21):
                assert len(figure_names) == 4
                option_figures = {letter: [figure_names[i]] for i, letter in enumerate('ABCD')}
            if (slug, sec, num) == ('chemistry-haloalkanes-and-haloarenes', 1, 22):
                assert len(figure_names) == 3
                option_figures = {letter: [figure_names[i]] for i, letter in enumerate('BCD')}
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 1 and num in (28, 29, 30, 31):
                assert len(figure_names) == {28: 4, 29: 4, 30: 3, 31: 2}[num]
                labels = {28: 'ABCD', 29: 'ABCD', 30: 'ABC', 31: 'BC'}[num]
                option_figures = {label: [figure_names[i]] for i, label in enumerate(labels)}
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 2 and pi + 1 == 6 and num in (1, 2, 3, 6):
                assert len(figure_names) == {1: 3, 2: 1, 3: 4, 6: 1}[num]
                labels = HALOALKANES_II_PAGE6_IMAGE_CHOICES.get(num, '')
                option_figures = {label: [figure_names[i]] for i, label in enumerate(labels)}
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 2 and num in (8, 9, 15, 16, 17):
                assert len(figure_names) == {8: 5, 9: 4, 15: 1, 16: 1, 17: 5}[num], (num, len(figure_names))
                option_figures = ({label: [figure_names[i]] for i, label in enumerate('ABCD')}
                                  if num == 9 else
                                  {label: [figure_names[i+1]] for i, label in enumerate('ABCD')}
                                  if num in (8, 17) else {})
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 3 and num in (2, 4):
                assert len(figure_names) == (1 if num == 2 else 4)
                option_figures = ({label:[figure_names[i]] for i,label in enumerate('ABCD')}
                                  if num == 4 else {})
            if (slug, sec, num) == ('chemistry-haloalkanes-and-haloarenes', 3, 14):
                assert len(figure_names) == 4
                option_figures = {label:[figure_names[i]] for i,label in enumerate('ABCD')}
            if slug == 'chemistry-haloalkanes-and-haloarenes' and sec == 3 and num in (20, 21, 24, 25, 29, 30, 31):
                assert len(figure_names) == {20:1,21:1,24:0,25:4,29:1,30:4,31:1}[num]
                option_figures = ({label:[figure_names[i]] for i,label in enumerate('ABCD')}
                                  if num in (25, 30) else {})
            if (slug, sec, num) == ('chemistry-coordination-compounds', 1, 69):
                assert len(figure_names) == 1
                option_figures = {}
            if slug == 'chemistry-p-block' and sec == 3 and num in PBLOCK_III_PAGE12_DIAGRAM:
                assert len(figure_names) == 1
                option_figures = {}
            if slug == 'chemistry-p-block' and sec == 2 and num in PBLOCK_II_TABLES:
                assert len(figure_names) == 1
                option_figures = {}
            if (slug, sec, num) == ('chemistry-chemical-kinetics', 1, 65):
                assert len(figure_names) == 3
                option_figures = {label: [figure_names[index]] for index, label in enumerate('ABC')}
            if (slug, sec, num) in (('chemistry-chemical-kinetics', 2, 19),
                                    ('chemistry-chemical-kinetics', 3, 21)):
                assert len(figure_names) == 4
                option_figures = {label: [figure_names[index]] for index, label in enumerate('ABCD')}
            if (slug, sec, num) == ('chemistry-alcohols-phenols-and-ethers',3,15) or (slug, sec, num) in REACTION_ROW_PANELS:
                assert len(figure_names) == (len(REACTION_ROW_PANELS[slug, sec, num]) if (slug, sec, num) in REACTION_ROW_PANELS else 5)
                first_answer = 0 if len(figure_names) == 4 else 1
                option_figures = {label: [figure_names[j+first_answer]] for j, label in enumerate('ABCD')}
            if (slug, sec, num) in {('chemistry-alcohols-phenols-and-ethers', 1, 21),
                                    ('chemistry-alcohols-phenols-and-ethers', 1, 34)}:
                assert len(figure_names) == 1
                option_figures = {}  # intact reaction is the stem, not answer A
            if slug == 'chemistry-alcohols-phenols-and-ethers' and sec == 1 and (num in ALCOHOLS_I_CHOICE_PANELS or num == 27):
                assert len(figure_names) == 4
                option_figures = {label: [figure_names[j]] for j, label in enumerate('ABCD')}
            if slug == 'chemistry-alcohols-phenols-and-ethers' and sec == 1 and num in ALCOHOLS_I_TEXT_ONLY:
                assert not figure_names
                option_figures = {}
            if (slug, sec, num) == ('chemistry-alcohols-phenols-and-ethers', 2, 4):
                assert len(figure_names) == 1
                option_figures = {}  # complete Williamson reaction in stem
            if (slug, sec, num) == ('chemistry-alcohols-phenols-and-ethers', 2, 7):
                assert len(figure_names) == 4
                option_figures = {label:[figure_names[j]] for j,label in enumerate('ABCD')}
            if (slug, sec, num) == ('chemistry-alcohols-phenols-and-ethers', 2, 8):
                assert len(figure_names) == 5
                option_figures = {label:[figure_names[j+1]] for j,label in enumerate('ABCD')}
            if (slug, sec, num) == ('chemistry-alcohols-phenols-and-ethers', 2, 16):
                assert not figure_names
                option_figures = {}
            if (slug, sec, num) == ('chemistry-amines', 1, 15):
                assert not figure_names
                option_figures = {}
            if (slug, sec, num) == ('chemistry-amines', 1, 17):
                assert len(figure_names) == 4
                option_figures = {label:[figure_names[j]] for j,label in enumerate('ABCD')}
            if (slug, sec, num) == ('chemistry-amines', 1, 26):
                assert len(figure_names) == 1
                option_figures = {}  # complete two-row reaction belongs to stem
            if (slug, sec, num) == ('chemistry-amines', 1, 29):
                assert len(figure_names) == 3
                option_figures = {label:[figure_names[j]] for j,label in enumerate('ABC')}
            if (slug, sec, num) == ('chemistry-amines', 2, 1):
                assert len(figure_names) == 5
                option_figures = {label:[figure_names[j+1]] for j,label in enumerate('ABCD')}
            if (slug, sec, num) == ('chemistry-amines', 2, 4):
                assert len(figure_names) == 1
                option_figures = {}  # the reaction is one stem diagram
            if (slug, sec, num) == ('chemistry-amines', 2, 6):
                assert len(figure_names) == 4
                option_figures = {label:[figure_names[j]] for j,label in enumerate('ABCD')}
            if (slug, sec, num) == ('chemistry-amines', 2, 9):
                assert len(figure_names) == 5
                option_figures = {label:[figure_names[j+1]] for j,label in enumerate('ABCD')}
            if (slug, sec, num) in {('chemistry-amines', 2, 10),
                                    ('chemistry-amines', 2, 11),
                                    ('chemistry-amines', 2, 14),
                                    ('chemistry-amines', 2, 16)}:
                assert len(figure_names) == 4
                option_figures = {label:[figure_names[j]] for j,label in enumerate('ABCD')}
            if (slug, sec, num) == ('chemistry-amines', 2, 15):
                assert len(figure_names) == 1
                option_figures = {}  # all three printed reaction steps are one stem
            if (slug, sec, num) == ('chemistry-amines', 2, 18):
                assert len(figure_names) == 5
                option_figures = {label:[figure_names[j+1]] for j,label in enumerate('ABCD')}
            if (slug, sec, num) == ('chemistry-amines', 2, 19):
                assert len(figure_names) == 2
                option_figures = {'B':[figure_names[0]], 'C':[figure_names[1]]}
            if (slug, sec, num) == ('chemistry-amines', 2, 21):
                assert len(figure_names) == 5
                option_figures = {label:[figure_names[j+1]] for j,label in enumerate('ABCD')}
            if slug == 'chemistry-amines' and sec == 2 and num in (24, 25, 26, 27):
                size = {24:2,25:5,26:4,27:5}[num]
                assert len(figure_names) == size
                offset = 1 if num in (25,27) else 0
                letters = 'CD' if num == 24 else 'ABCD'
                option_figures = {letter:[figure_names[index+offset]]
                                  for index, letter in enumerate(letters)}
            if slug == 'chemistry-classification-and-nomenclature' and sec == 1 and num in (6,7,9):
                assert len(figure_names) == (2 if num == 9 else 1)
                option_figures = ({'A': [figure_names[0]], 'D': [figure_names[1]]}
                                  if num == 9 else {})  # Q6/7 molecule belongs to stem
            if slug == 'chemistry-classification-and-nomenclature' and sec == 1 and num in (CLASSIFICATION_I_PAGE4_PANELS | CLASSIFICATION_I_PAGE5_PANELS):
                assert figure_names == [f'Q{num}_fig1.png']
                option_figures = ({'C': figure_names} if num == 40 else {})
                # Except Q40's named choice C, all printed structures are stems.
            if slug == 'chemistry-classification-and-nomenclature' and sec == 1 and num in CLASSIFICATION_I_PAGE6_PANELS:
                assert figure_names == [f'Q{num}_fig{i}.png' for i in range(1, len(CLASSIFICATION_I_PAGE6_PANELS[num])+1)]
                option_figures = ({'A': [figure_names[0]], 'C': [figure_names[1]]}
                                  if num == 50 else {})
            if slug == 'chemistry-classification-and-nomenclature' and sec == 2 and num in CLASSIFICATION_II_PAGE8_PANELS:
                assert figure_names == [f'Q{num}_fig{i}.png' for i in range(1, len(CLASSIFICATION_II_PAGE8_PANELS[num])+1)]
                option_figures = ({label:[figure_names[i]] for i,label in enumerate('ABCD')}
                                  if num == 10 else {})
            if (slug, sec, num) == ('chemistry-classification-and-nomenclature', 2, 17):
                assert figure_names == ['Q17_fig1.png']
                option_figures = {}
            if slug == 'physics-basic-mathematics-and-vectors' and (sec,num) in ((1,5),(1,14),(3,3)):
                assert figure_names == [f'Q{num}_fig1.png']
                option_figures = {}  # complete graph/function machine/vector set belongs in stem
            if (slug, sec, num) == ('chemistry-amines', 3, 1):
                assert len(figure_names) == 2
                option_figures = {'C':[figure_names[1]]}
            if (slug, sec, num) == ('chemistry-amines', 3, 2):
                assert len(figure_names) == 5
                option_figures = {letter:[figure_names[index+1]]
                                  for index, letter in enumerate('ABCD')}
            if (slug, sec, num) in {('chemistry-amines', 3, 3),
                                    ('chemistry-amines', 3, 5)}:
                assert len(figure_names) == 1
                option_figures = {}
            if slug == 'chemistry-amines' and sec == 3 and num in AMINES_III_PANELS:
                if num in (23,38):
                    assert len(figure_names) == 1
                    option_figures = {'D':[figure_names[0]]} if num == 23 else {}
                else:
                    first_answer = 1 if len(figure_names) == 5 else 0
                    assert len(figure_names) == first_answer + 4
                    option_figures = {label:[figure_names[i+first_answer]] for i,label in enumerate('ABCD')}
            if slug == 'chemistry-amines' and sec == 3 and num in (8, 12, 14, 15):
                assert len(figure_names) == 4
                option_figures = {letter:[figure_names[index]]
                                  for index, letter in enumerate('ABCD')}
            if (slug, sec, num) in {('chemistry-alcohols-phenols-and-ethers', 2, 17),
                                    ('chemistry-alcohols-phenols-and-ethers', 2, 18)}:
                first = 1 if num == 17 else 0
                assert len(figure_names) == first + 4
                option_figures = {label:[figure_names[j+first]] for j,label in enumerate('ABCD')}
            if slug == 'chemistry-alcohols-phenols-and-ethers' and sec == 3 and num in ALCOHOLS_III_PANELS:
                # The answer panels are ordered by their *printed* row, not
                # by proximity to a PDF word block or image component.
                option_figures = {label: [figure_names[index - 1]]
                                  for label, index in ALCOHOLS_III_OPTION_IMAGES.get(num, {}).items()}
            if (slug, sec, num) == ('chemistry-atomic-structure',3,35):
                assert len(figure_names) == 4
                option_figures = {label: [figure_names[j]] for j, label in enumerate('ABCD')}
            if (slug, sec, num) == ('chemistry-chemical-bonding',1,89):
                assert len(figure_names) == 4
                option_figures = {label: [figure_names[j]] for j, label in enumerate('ABCD')}
            if (slug, sec, num) == ('chemistry-chemical-bonding',3,19):
                assert len(figure_names) == 4
                option_figures = {label: [figure_names[j]] for j, label in enumerate('ABCD')}
            if (slug, sec, num) == ('chemistry-chemical-bonding',3,35):
                assert len(figure_names) == 1
                option_figures = {}  # matching columns belong to the stem
            if slug == 'chemistry-chemical-bonding' and sec == 2 and num in BONDING_II_PAGE11_TABLES:
                assert len(figure_names) == 1
                option_figures = {}  # labelled matching tables precede the code answers
            if (slug, sec, num) == ('chemistry-chemical-kinetics', 3, 31):
                assert len(figure_names) == 1
                option_figures = {}  # two matching columns precede the text answers
            if (slug, sec, num) == ('chemistry-mole-concept', 2, 22):
                assert len(figure_names) == 1
                option_figures = {}  # matching columns belong to the stem, not answer codes
            if (slug, sec, num) == ('chemistry-redox-reactions', 1, 22):
                assert len(figure_names) == 1
                option_figures = {}  # source-aligned lists and code header precede answer rows
            if (slug, sec, num) in (('chemistry-chemical-bonding', 2, 34),
                                    ('chemistry-chemical-bonding', 2, 59)) or (
                    slug == 'chemistry-chemical-bonding' and sec == 2 and
                    num in (BONDING_II_PAGE13_TABLES | BONDING_II_PAGE14_PANELS)):
                assert len(figure_names) == 1
                option_figures = {}  # source panels belong to stem, not answers
            if (slug, sec, num) == ('chemistry-purification-and-analysis',2,6):
                assert len(figure_names) == 4
                option_figures = {label: [figure_names[index]]
                                  for label, index in {'A':1,'B':0,'C':3,'D':2}.items()}
            if (slug, sec, num) == ('chemistry-atomic-structure',2,13):
                assert len(figure_names) == 1
                option_figures = {'C': [figure_names[0]]}
            if (slug, sec, num) == ('chemistry-coordination-compounds',3,7):
                option_figures = {label: [figure_names[j]] for j, label in enumerate('ABCD')}
            if (slug, sec, num) == ('chemistry-alcohols-phenols-and-ethers',2,12):
                option_figures = {'B': [figure_names[0]]}
            if (slug, sec, num) == ('chemistry-haloalkanes-and-haloarenes',2,12):
                option_figures = {label: [figure_names[j]] for j, label in enumerate('BCD')}
            q = {'question_number': num, 'section': SECTIONS[sec], 'page': pi+1,
                 'question_text': stem, 'source_transcription': raw,
                 'has_figure': bool(figure_names),
                 'figures': figure_names or None, 'options': opts,
                 **({'figure_labels': ['(b)', '(c)', '(d)']}
                    if (slug, sec, num) == ('chemistry-haloalkanes-and-haloarenes',1,16) else {}),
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
