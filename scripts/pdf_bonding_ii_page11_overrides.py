"""Chemical Bonding Exercise II PDF p.11 Q13–22; p.16 printed key grid.

Q14 and Q21 have source-cropped two-column stem tables (not answer images).
"""
BONDING_II_PAGE11 = {
    13: ('Predict the correct order of repulsions among the following :-',
         ['lone pair - lone pair > lone pair - bond pair > bond pair - bond pair',
          'lone pair - lone pair > bond pair - bond pair > lone pair - bond pair',
          'bond pair - bond pair > lone pair - bond pair > lone pair - lone pair',
          'lone pair - bond pair > bond pair - bond pair > lone pair - lone pair']),
    14: ('Match the compounds given in column I with the hybridisation and shape '
         'given in column II and mark the correct option.\n'
         'Code :- (a) (b) (c) (d)',
         ['(i) (iii) (iv) (ii)', '(i) (ii) (iv) (iii)',
          '(iv) (iii) (i) (ii)', '(iv) (i) (ii) (iii)']),
    15: (r'The correct geometry and hybridization for $\mathrm{XeF_4}$ are:',
         [r'Planar triangle, $sp^3d^3$', r'square planar, $sp^3d^2$',
          r'octahedral, $sp^3d^2$', r'trigonal bipyramidal, $sp^3d$']),
    16: ('Among the following which one is a wrong statement?',
         [r'$\mathrm{SeF_4}$ and $\mathrm{CH_4}$ have same shape',
          r'$\mathrm{I_3}^{+}$ has bent geometry',
          r'$\mathrm{PH_5}$ and $\mathrm{BiCl_5}$ do not exist',
          r'$p\pi$–$d\pi$ bonds are present in $\mathrm{SO_2}$']),
    17: ('The hybridizations of atomic orbitals of nitrogen in '
         r'$\mathrm{NO_2}^{+}$, $\mathrm{NO_3}^{-}$ and $\mathrm{NH_4}^{+}$ respectively are',
         [r'$sp$, $sp^2$ and $sp^3$', r'$sp^2$, $sp$ and $sp^3$',
          r'$sp$, $sp^3$ and $sp^2$', r'$sp^2$, $sp^3$ and $sp$']),
    18: ('Which of the following fluoro-compounds is most likely to behave as a Lewis base ?',
         [r'$\mathrm{CF_4}$', r'$\mathrm{SiF_4}$',
          r'$\mathrm{BF_3}$', r'$\mathrm{PF_3}$']),
    19: ('Which of the following pairs of ions is isoelectronic and isostructural ?',
         [r'$\mathrm{SO_3}^{2-}$, $\mathrm{NO_3}^{-}$',
          r'$\mathrm{ClO_3}^{-}$, $\mathrm{SO_3}^{2-}$',
          r'$\mathrm{CO_3}^{2-}$, $\mathrm{NO_3}^{-}$',
          r'$\mathrm{ClO_3}^{-}$, $\mathrm{CO_3}^{2-}$']),
    20: ('Ionic mobility of which of the following alkali metal ions is lowest '
         'when aqueous solution of their salts are put under an electric field ?',
         ['K', 'Rb', 'Li', 'Na']),
    21: ('Match the interhalogen compounds of column-I with the geometry '
         'in column II and assign the correct code.\nCode : (a) (b) (c) (d)',
         ['(iii) (i) (iv) (ii)', '(v) (iv) (iii) (ii)',
          '(iv) (iii) (ii) (i)', '(iii) (iv) (i) (ii)']),
    22: ('Which of the following pairs of compounds is isoelectronic and isostructural ?',
         [r'$\mathrm{TeI_2}$, $\mathrm{XeF_2}$',
          r'$\mathrm{IBr_2}^{-}$, $\mathrm{XeF_2}$',
          r'$\mathrm{IF_3}$, $\mathrm{XeF_2}$',
          r'$\mathrm{BeCl_2}$, $\mathrm{XeF_2}$']),
}
# The source grid prints 2,3 for Q19: preserve both accepted answers.
BONDING_II_PAGE11_PRINTED_KEYS = dict(zip(range(13, 23),
    ('A', 'A', 'B', 'A', 'A', 'D', 'B,C', 'C', 'A', 'B')))
# Each entire table, including row labels and the extra (v) in Q21. Crops
# stop above the printed 'Code' lines, which remain in the stems.
BONDING_II_PAGE11_TABLES = {14: (71, 275, 267, 358),
                            21: (337, 396, 515, 525)}
