"""Reviewed Haloalkanes Exercise III PDF pp.11–12 Q20–31 and p.12 key."""
HALOALKANES_III_LAST_KEYS = 'DCCACABBDBBD'
HALOALKANES_III_LAST_PANELS = {
    20: [(76, 98, 288, 151)],
    21: [(76, 190, 286, 238)],
    25: [(347, 121, 551, 169), (347, 169, 551, 224),
         (347, 225, 551, 314), (347, 314, 551, 369)],
    29: [(70, 113, 283, 219)],
    30: [(89, 298, 184, 345), (203, 298, 283, 345),
         (89, 346, 184, 418), (203, 346, 282, 418)],
    31: [(328, 91, 551, 169)],
}
HALOALKANES_III_LAST_STEMS = {
    20: 'The following reaction is an example of which mechanism?',
    21: 'In the reaction shown, from which side of C₁ would the nucleophile attack?',
    23: 'For the nucleophiles (a) I⁻, (b) Cl⁻ and (c) Br⁻, what is the increasing order of nucleophilicity?',
    24: ('In an $\\mathrm{S_N2}$ substitution reaction $\\mathrm{R{-}Br+Cl^-}'
         '\\xrightarrow{\\mathrm{DMF}}\\mathrm{R{-}Cl+Br^-}$, which has the highest relative rate?'),
    27: ('In the reaction $\\mathrm{C_6H_5CH_2Br}\\xrightarrow[(2)\\,\\mathrm{H_3O^+}]'
         '{(1)\\,\\mathrm{Mg,ether}} X$, identify X.'),
    29: 'The correct order of increasing C–X bond reactivity towards nucleophiles for compounds (I)–(IV) is:',
    30: 'Which of the following compounds undergoes nucleophilic substitution most easily?',
    31: 'For the reactions (i) and (ii) shown, what are their respective mechanisms?',
}
HALOALKANES_III_LAST_OPTIONS = {
    20: {'D': '$\\mathrm{S}\\mathrm{N}_{2}$'},
    23: {'A': 'Cl⁻ < Br⁻ < I⁻', 'B': 'I⁻ < Cl⁻ < Br⁻',
         'C': 'Br⁻ < Cl⁻ < I⁻', 'D': 'I⁻ < Br⁻ < Cl⁻'},
    24: {'A': '$(\\mathrm{CH_3})_2\\mathrm{CHCH_2Br}$',
         'B': '$(\\mathrm{CH_3})_3\\mathrm{CCH_2Br}$',
         'C': '$\\mathrm{CH_3CH_2Br}$', 'D': '$\\mathrm{CH_3CH_2CH_2Br}$'},
    25: dict(zip('ABCD', ('', '', '', ''))),
    30: dict(zip('ABCD', ('', '', '', ''))),
}
