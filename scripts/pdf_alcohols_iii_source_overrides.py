"""PDF-page-reviewed Alcohols, Phenols and Ethers Exercise III (pp. 11–13).

A panel is (x0,y0,x1,y1) in PDF points, *inside* the printed question
and option-number gutters. Crops are exclusively reaction/molecular artwork;
question wording and answer keys remain text. The option image maps below are
positional, not guessed from nearest PDF text markers.
"""

ALCOHOLS_III_TEXT = {
    1: ('The structures of the compounds / ions A, B and C in the reaction sequence are given by the set :-', ['', '', '', '']),
    2: ('In the reaction sequence shown below, A, B, C and D are given by the set :-', None),
    3: ("Which of the following ether can not be prepared by Williamson's method :-", None),
    5: ("Identify 'Z' in the following reaction series shown below:", ['Mixture of', '', '', '']),
    6: ('The reaction sequence is:\n'
        r'$\mathrm{CH_3CH_2OH}\xrightarrow{\mathrm{NaBr/H_2SO_4}}(A)$' '\n'
        r'$(A)\xrightarrow[\Delta]{\mathrm{alc.\ KOH}}(B)$' '\n'
        r'$(B)\xrightarrow{\mathrm{HBr}}(C)$' '\n'
        'A, B and C are respectively -',
        [r'$\mathrm{CH_3CH_2HSO_4}$, $\mathrm{CH_2{=}CH_2}$, $\mathrm{BrCH_2{-}CH_2Br}$',
         r'$\mathrm{CH_3{-}CH_2Br}$, $\mathrm{CH_2{=}CH_2}$, $\mathrm{CH_3{-}CH_2Br}$',
         r'$\mathrm{CH_3{-}CH_2{-}OCH_2{-}CH_3}$, $\mathrm{CH_2{=}CH_2}$, $\mathrm{CH_3{-}CH_2Br}$',
         r'$\mathrm{CH_2{=}CH_2}$, $\mathrm{CH_3{-}CH_2OH}$, $\mathrm{CH_3{-}CH_2Br}$']),
    7: ('Best method to convert alcohol into alkyl chloride is -',
        [r'$\mathrm{ROH+SOCl_2\rightarrow R{-}Cl+SO_2+HCl}$',
         r'$\mathrm{R{-}OH+PCl_3\rightarrow R{-}Cl}$',
         r'$\mathrm{R{-}OH+PCl_5\rightarrow R{-}Cl}$',
         r'$\mathrm{R{-}OH+HCl\rightarrow R{-}Cl+H_2O}$']),
    8: ('The cyclohexanol shown below reacts with HBr. Major product ?', ['', '', '', '']),
    9: ('The major organic products of reaction are $\mathrm{CH_3{-}O{-}CH(CH_3)_2+HI\rightarrow}$',
        [r'$\mathrm{CH_3OH+(CH_3)_2CHI}$', r'$\mathrm{ICH_2{-}O{-}CH(CH_3)_2}$', '',
         r'$\mathrm{CH_3I+(CH_3)_2CHOH}$']),
    10: ('In the reaction shown below, which of following compounds will be formed :', ['', '', '', '']),
    11: (r'$\mathrm{H_2COH{.}CH_2OH}$ on heating with periodic acid gives :-',
         [r'$2\mathrm{H_2C{=}O}$', r'$2\mathrm{CO_2}$', '2HCOOH', r'$\mathrm{CHO{-}CHO}$']),
    12: ('Consider the following reaction: '
         r'$\mathrm{ethanol}\xrightarrow{\mathrm{PBr_3}}X\xrightarrow{\mathrm{alc.\ KOH}}Y'
         r'\xrightarrow[\mathrm{(ii)\ H_2O}]{\mathrm{(i)\ H_2SO_4,\ room\ temperature}}Z$. '
         'The product Z is :-',
         [r'$\mathrm{CH_3CH_2OH}$', r'$\mathrm{CH_2{=}CH_2}$',
          r'$\mathrm{CH_3CH_2{-}O{-}CH_2CH_3}$', r'$\mathrm{CH_3{-}CH_2{-}O{-}SO_3H}$']),
    13: (r'Consider the following reaction: $\mathrm{Phenol}'
         r'\xrightarrow[\Delta]{\mathrm{Zn\ dust}}X'
         r'\xrightarrow[\mathrm{anhydrous\ AlCl_3}]{\mathrm{CH_3Cl}}Y'
         r'\xrightarrow[\Delta]{\mathrm{KMnO_4}}Z$. The product Z is :-', None),
    16: ('Among the following ethers, which one will produce methyl alcohol on treatement with hot concentrated HI ?',
         [r'$\mathrm{CH_3{-}CH(CH_3){-}CH_2{-}O{-}CH_3}$',
          r'$\mathrm{CH_3{-}CH_2{-}CH_2{-}CH_2{-}O{-}CH_3}$',
          r'$\mathrm{CH_3{-}CH_2{-}CH(CH_3){-}O{-}CH_3}$',
          r'$\mathrm{CH_3{-}C(CH_3)_2{-}O{-}CH_3}$']),
}

# One stem panel followed by four individually numbered option-art panels.
# For Q2 only the first is a stem; Q9 only the option (3) panel is needed.
ALCOHOLS_III_PANELS = {
    1: [(77, 153, 220, 215), (90, 220, 277, 252),
        (90, 257, 280, 300), (90, 303, 277, 346), (90, 350, 277, 386)],
    2: [(75, 445, 289, 480)],
    5: [(332, 514, 549, 566), (394, 573, 546, 614),
        (347, 620, 422, 661), (347, 665, 422, 707), (347, 711, 422, 752)],
    8: [(77, 397, 164, 447), (90, 445, 167, 498),
        (199, 445, 281, 498), (90, 500, 168, 550), (200, 500, 280, 550)],
    9: [(90, 673, 170, 708)],
    10: [(332, 89, 531, 126), (347, 141, 499, 176),
         (347, 177, 500, 211), (347, 214, 500, 248), (347, 250, 500, 285)],
}

ALCOHOLS_III_OPTION_IMAGES = {
    1: {'A': 2, 'B': 3, 'C': 4, 'D': 5},
    5: {'A': 2, 'B': 3, 'C': 4, 'D': 5},
    8: {'A': 2, 'B': 3, 'C': 4, 'D': 5},
    9: {'C': 1},
    10: {'A': 2, 'B': 3, 'C': 4, 'D': 5},
}

# Q4's original first/second figure assignment was separately checked against
# rows (b)/(e), not inferred from page text order. Q15 retains its previous
# complete PDF-checked reaction/answer row crops.
ALCOHOLS_III_SOURCE_KEYS = [2, 3, 1, 1, 2, 2, 1, 2, 4, 3, 1, 4, 4, 4, 2, 4]
