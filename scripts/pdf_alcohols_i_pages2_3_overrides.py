"""Alcohols, Phenols and Ethers Exercise I, printed PDF pp.2–3.

One-based answer letters are checked against the complete p.6 printed grid.
The diagrams for Q17/Q20 are source-page crops in printed choice order, not
nearest-text guesses; Q2/Q6/Q8/Q9/Q11 are entirely representable as text.
"""
ALCOHOLS_I_PRINTED_KEY_ROWS = ('CACCCADCDDDCBDC', 'CDDCCBCDBDBABDC', 'DBDBACCAA')
ALCOHOLS_I_PAGE2 = {
    1: ('The compounds A, B and C in the reaction sequence '
        r'$\mathrm{CH_3CH_2OH}\xrightarrow{\mathrm{PBr_3}}A'
        r'\xrightarrow[\Delta]{\mathrm{alc.\ KOH}}B'
        r'\xrightarrow{\mathrm{Br_2}}C$ are given by the set',
        [r'$\mathrm{C_2H_5Br,\ CH_3CH_2OH,\ CH_3CHBr_2}$',
         r'$\mathrm{C_2H_5Br,\ CH{\equiv}CH,\ CH_2{=}CHBr}$',
         r'$\mathrm{C_2H_5Br,\ CH_2{=}CH_2,\ CH_2Br{-}CH_2Br}$',
         r'$\mathrm{C_2H_5Br,\ CH_3CH_2OH,\ BrCH_2{-}CH_2Br}$']),
    2: ('Which of the following alcohols gives a red colour in Victor Meyer test?',
        [r'$\mathrm{CH_3{-}CH_2{-}CH_2{-}OH}$',
         r'$\mathrm{CH_3{-}CH(OH){-}CH_3}$',
         r'$(\mathrm{CH_3})_3\mathrm{C{-}OH}$',
         r'$\mathrm{CH_3{-}CH(OH){-}CH_2{-}CH_3}$']),
    5: ('Consider the following reaction: '
        r'$\mathrm{C_2H_5OH+H_2SO_4\rightarrow Product}$. '
        'Among the following, which one cannot be formed as a product under any conditions?',
        [r'$\mathrm{C_2H_5OSO_3H}$', r'$\mathrm{H_2C{=}CH_2}$',
         r'$\mathrm{HC{\equiv}CH}$', r'$\mathrm{CH_3CH_2{-}O{-}CH_2CH_3}$']),
    6: ('Select the incorrect option for the following reaction: '
        r'$\mathrm{CH_3{-}CH{=}CH_2+H_2O}'
        r'\xrightarrow{\mathrm{H^+}}\mathrm{CH_3{-}CH(OH){-}CH_3}$',
        ['This is an example of NAR of alkene',
         'In the first step, protonation of alkene takes place to form carbocation',
         'In the second step, nucleophilic attack of water takes place on carbocation',
         'In the last step deprotonation takes place to form an alcohol']),
    8: ('Which of the following does not reduce carboxylic acids into alcohol?',
        [r'$\xrightarrow[2.\ \mathrm{H_3O^+}]{1.\ \mathrm{LiAlH_4/ether}}$',
         r'$\xrightarrow[2.\ \mathrm{H_3O^+}]{1.\ \mathrm{B_2H_6}}$',
         r'$\mathrm{NaBH_4}$',
         r'$\xrightarrow{\mathrm{ROH/H^+}}\xrightarrow{\mathrm{H_2/Catalyst}}$']),
    9: (r'$\mathrm{CH_3CH_2OH}\xrightarrow[443\,\mathrm K]{\mathrm{H_2SO_4}}A$; '
        r'$\mathrm{CH_3CH_2OH}\xrightarrow[413\,\mathrm K]{\mathrm{H_2SO_4}}B$. '
        'A and B are (respectively)',
        [r'$\mathrm{CH_3CH_2{-}O{-}CH_2CH_3}$, $\mathrm{CH_2{=}CH_2}$',
         r'$\mathrm{CH_3CH_2{-}O{-}CH_2CH_3}$, $\mathrm{CH_3CH_2{-}O{-}CH_2CH_3}$',
         r'$\mathrm{CH_2{=}CH_2}$, $\mathrm{CH_2{=}CH_2}$',
         r'$\mathrm{CH_2{=}CH_2}$, $\mathrm{CH_3CH_2{-}O{-}CH_2CH_3}$']),
}
ALCOHOLS_I_PAGE3 = {
    11: ('The correct reactivity order towards H–X will be: '
         r'(I) $\mathrm{C_6H_5OH}$; (II) $\mathrm{CH_2{=}CH{-}CH_2OH}$; '
         r'(III) $\mathrm{CH_3CH_2OH}$; (IV) $\mathrm{CH_3CH(OH)CH_3}$',
         ['II > I > III > IV', 'IV > III > II > I',
          'II > IV > I > III', 'II > IV > III > I']),
    13: ('For the reaction '
         r'$\mathrm{C_2H_5OH+HX\rightarrow C_2H_5X}$, the order of reactivity is',
         ['HI > HCl > HBr', 'HI > HBr > HCl',
          'HCl > HBr > HI', 'HBr > HI > HCl']),
    16: ('Alkyl halides can be obtained by all methods except',
         [r'$\mathrm{CH_3CH_2OH+HCl}\xrightarrow{\mathrm{ZnCl_2}}$',
          r'$\mathrm{CH_2{=}CH{-}CH_3+HBr\rightarrow}$',
          r'$\mathrm{C_2H_5OH+NaCl\rightarrow}$',
          r'$\mathrm{CH_3CH_2OH}\xrightarrow{\mathrm{PCl_3}}$']),
    17: ('Nitration of phenol with conc. $\\mathrm{H_2SO_4}$ followed by nitric acid gives:',
         ['', '', '', '']),
    19: ('Which of the following compounds shows intramolecular hydrogen bonding?',
         ['p-Nitrophenol', 'Ethanol', 'o-Nitrophenol', 'Methanamine']),
    20: (r'$\mathrm{C_6H_5O^-Na^+ + CH_3COCl\longrightarrow ?}$',
         ['', '', '', '']),
}
# Each rectangle contains exactly one complete printed structure, without a
# neighboring answer number/structure. Coordinates are PDF points, p.3.
ALCOHOLS_I_CHOICE_PANELS = {
    17: [(347, 120, 403, 178), (460, 120, 542, 178),
         (347, 178, 403, 255), (460, 178, 542, 255)],
    20: [(347, 513, 452, 582), (347, 583, 452, 637),
         (347, 639, 452, 709), (347, 710, 452, 761)],
}
ALCOHOLS_I_TEXT_ONLY = {2, 6, 8, 9, 11}
