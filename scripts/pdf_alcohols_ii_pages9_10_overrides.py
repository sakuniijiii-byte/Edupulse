"""Alcohols II PDF pp.9–10 Q13–19 and same-page printed answer grid."""
ALCOHOLS_II_PAGE9 = {
  14: ('Given below are two statements:\n'
       'Statement - I: The product of reaction of phenol with bromine depends on the nature of solvent.\n'
       'Statement - II: Reaction of phenol with bromine in $\\mathrm{CHCl_3}$ gives monosubstituted bromo derivative '
       'whereas reaction of phenol with bromine water yields trisubstituted bromo derivative of phenol.\n'
       'In light of the above statements, choose the most appropriate answer from the options given below:',
       ['Statement-I is incorrect and Statement-II is correct',
        'Both Statement-I and Statement-II are correct',
        'Both Statement-I and Statement-II are incorrect',
        'Statement-I is correct and Statement-II is incorrect']),
  16: ('Consider the following reaction and identify the product (P): '
       r'$\mathrm{CH_3{-}CH(CH_3){-}CH(OH){-}CH_3}'
       r'\xrightarrow{\mathrm{HBr}}\mathrm{Product\ (P)}$. '
       'The reactant is 3-Methylbutan-2-ol.',
       [r'$\mathrm{CH_3CH{=}CHCH_3}$',
        r'$\mathrm{CH_3{-}CH(CH_3){-}CH(Br){-}CH_3}$',
        r'$\mathrm{(CH_3)_3C{-}CH_2Br}$',
        r'$\mathrm{CH_3{-}C(Br)(CH_3){-}CH_2{-}CH_3}$']),
}
ALCOHOLS_II_PAGE10 = {
  17: ('Consider the following reaction shown below. Identify products A and B:',
       ['', '', '', '']),
  18: ('Which amongst the following will be most readily dehydrated under acidic conditions?',
       ['', '', '', '']),
  19: ('Reagents which can be used to convert alcohols to carboxylic acids, are:\n'
       '(A) $\\mathrm{CrO_3-H_2SO_4}$\n'
       '(B) $\\mathrm{K_2Cr_2O_7+H_2SO_4}$\n'
       '(C) $\\mathrm{KMnO_4+KOH/H_3O^+}$\n'
       '(D) Cu, 573 K\n'
       '(E) $\\mathrm{CrO_3,(CH_3CO)_2O}$\n'
       'Choose the most appropriate answer from the options given below:',
       ['(B), (C) and (D) only', '(B), (D) and (E) only',
        '(A), (B) and (C) only', '(A), (B) and (E) only']),
}
# Each Q17 answer is the source-printed A/B product pair, including its rings
# and textual substituents. Q18 answers use individual molecular structure crops.
ALCOHOLS_II_PAGE10_PANELS = {
  17: [(73, 88, 290, 130),
       (91, 157, 290, 201), (91, 201, 290, 242),
       (91, 242, 290, 283), (91, 283, 290, 317)],
  18: [(90, 380, 173, 435), (202, 373, 293, 437),
       (90, 437, 173, 496), (201, 437, 292, 490)],
}
