"""Printed Amines Exercise II p.6 Q1–7; p.10 answer grid."""
AMINES_II_PRINTED_KEY_ROWS = ('DBDBBADABBABACB', 'ABCDACDACABCC')
AMINES_II_PAGE6 = {
  1: ('In the following reaction, product A is a yellow dye. Which structure is A?',
      ['', '', '', '']),
  2: ('Which of the following is the most stable diazonium salt '
      r'$\mathrm{RN_2^{+}X^{-}}$?',
      [r'$\mathrm{CH_3N_2^{+}X^{-}}$',r'$\mathrm{C_6H_5N_2^{+}X^{-}}$',
       r'$\mathrm{CH_3CH_2N_2^{+}X^{-}}$',r'$\mathrm{C_6H_5CH_2N_2^{+}X^{-}}$']),
  3: ('The electrolytic reduction of nitrobenzene in strongly acidic medium '
      'produces:',
      ['Azoxybenzene','Azobenzene','Aniline','p-Aminophenol']),
  4: ('The following reaction is known by the name:',
      ['Acetylation reaction','Schotten–Baumann reaction',
       "Friedel–Craft's reaction","Perkin's reaction"]),
  5: ('Method by which aniline cannot be prepared is:',
      [r'Reduction of nitrobenzene with $\mathrm{H_2/Pd}$ in ethanol',
       'Potassium salt of phthalimide treated with chlorobenzene followed by '
       'hydrolysis with aqueous NaOH solution',
       'Hydrolysis of phenyl isocyanide with acidic solution',
       'Degradation of benzamide with bromine in alkaline solution']),
  6: ('Which one of the following nitro-compounds does not react with nitrous acid?',
      ['', '', '', '']),
  7: ('A given nitrogen-containing aromatic compound A reacts with Sn/HCl, '
      r'followed by $\mathrm{HNO_2}$ to give an unstable compound B. B, on '
      'treatment with phenol, forms a beautiful coloured compound C with '
      r'molecular formula $\mathrm{C_{12}H_{10}N_2O}$. The structure of A is:',
      ['', '', '', '']),
}
# Complete PDF p.6 panels. All coordinates are PDF points, not screenshot pixels.
# In Q1 the first is the *stem* reaction; the remaining four are A-D products.
AMINES_II_Q1_PANELS = [(76,134,261,198), (89,199,222,234),
                       (89,234,222,275), (89,275,223,315), (89,318,227,348)]
AMINES_II_Q4_REACTION_PANEL = (49,621,290,683)
AMINES_II_Q6_CHOICE_PANELS = [(347,326,458,373), (347,371,458,434),
                              (347,433,458,482), (347,482,458,533)]
