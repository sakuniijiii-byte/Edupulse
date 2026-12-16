"""Source-checked Classification Exercise III PDF p.11 Q11–18, p.13 key."""
CLASSIFICATION_III_PAGE11_KEYS = 'CBAAADBC'
CLASSIFICATION_III_PAGE11_PANELS = {
    16: (427, 249, 462, 285),  # full Et/Me-branched carbon skeleton
    17: (404, 384, 499, 445),  # intact keto/formyl/COOH ring, omit prose at sides
    18: (346, 686, 445, 741),  # option D with entire carbonyl O and lower methyl
}
CLASSIFICATION_III_PAGE11_STEMS = {
    16: 'The IUPAC name of the structure shown below is:',
    18: 'Which of the following compounds has the wrong IUPAC name?',
}
CLASSIFICATION_III_PAGE11_OPTIONS = {
    15: {'D': '2–Oxo–6–methylcyclohexene'},
    16: {'D': '2,4–Dimethylhexane'},
    18: {
        'A': '$\\mathrm{CH_3CH_2CH_2COOCH_2CH_3}$ → Ethylbutanoate',
        'B': '→ 3-Methylbutanal',
        'C': '→ 2-Methyl-3-butanol',
        'D': '→ 2-Methyl-3-Pentanone',
    },
}
