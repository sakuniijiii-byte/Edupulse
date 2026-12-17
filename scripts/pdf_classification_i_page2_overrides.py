"""Classification & Nomenclature Exercise I PDF p.2 Q1–12 and p.6 printed key.

Coordinates are PDF points, not the enlarged page-preview pixel coordinates.
The carbonyl oxygens in Q6/Q7 and the branch in Q9(4) are included.
"""
CLASSIFICATION_I_PAGE2_KEYS = 'AADCCACBDACC'
CLASSIFICATION_I_PAGE2_PANELS = {
    6: [(76, 705, 201, 740)],   # complete olefinic/carbonyl/nitrile chain, stem
    7: [(332, 132, 444, 168)],  # complete acetylinic/carbonyl/nitrile chain, stem
    9: [(347, 309, 410, 344), (347, 374.8, 467, 411)],  # answers (1) and (4)
}
CLASSIFICATION_I_PAGE2_TEXT = {
    1: ('The hybrid state of C-atoms which are attached to a single bond with each other in the following structure are: '
        r'$\mathrm{CH_2{=}CH{-}C{\equiv}CH}$',
        [r'$sp^2,\ sp$', r'$sp^3,\ sp$', r'$sp^2,\ sp^2$', r'$sp^2,\ sp^3$']),
    4: ('The higher homologue of dimethylamine '
        r'$(\mathrm{CH_3{-}NH{-}CH_3})$ has the structure:',
        ['', r'$\mathrm{CH_3{-}CH_2{-}CH_2{-}NH_2}$',
         r'$\mathrm{CH_3{-}NH{-}CH_2{-}CH_3}$', '']),
    6: ('The number of olefinic bonds in the compound shown below is/are:', ['2', '3', '1', '4']),
    7: ('The number of acetylenic bonds in the compound shown below is/are:', ['2', '3', '1', '4']),
    9: ('Which of the following is an example of symmetrical or simple ether:',
        ['', r'$\mathrm{CH_3{-}O{-}CH_2{-}CH_3}$',
         r'$\mathrm{CH_3{-}CH_2{-}O{-}CH_2{-}CH_2{-}CH_3}$', '']),
    10: ('How many hetero atoms are present in the compound shown below?', ['2', '3', '1', '4']),
    11: ('Which of the following compounds has an $sp$-hybridised carbon atom?',
         [r'$\mathrm{CH_3COOH}$', r'$\mathrm{CH_3COCH_3}$',
          r'$\mathrm{CH_3CH_2CN}$', r'$\mathrm{CH_2{=}CH{-}CH{=}CH_2}$']),
    12: (r'In $\mathrm{HC{\equiv}C{-}CH_2{-}CH{=}CH{-}CH_3}$, the '
         r'$\mathrm{C_2{-}C_3}$ bond is of the type:',
         [r'$sp-sp^2$', r'$sp^3-sp^3$', r'$sp-sp^3$', r'$sp^2-sp^2$']),
}
