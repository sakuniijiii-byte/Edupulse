"""Printed Amines Exercise I PDF p.3 Q13–23, keyed by p.5 answer grid.

The image-only choices in Q17 and the three diagram choices in Q18 are
represented by crops, not partial extracted labels or substituent fragments.
"""
AMINES_I_PAGE3 = {
  13: ('Which one of the following amine compound gives alcohol with '
       r'$\mathrm{HNO_2}$?',
       ['N,N-Dimethylaniline', 'Benzylamine', 'N-methylaniline', 'Aniline']),
  14: (r'$\mathrm{C_6H_5NH_2}\xrightarrow{\mathrm{Br_2/CCl_4}}?$ '
       'The product is:',
       ['Only o-bromoaniline', '2, 4, 6-triboromoaniline',
        'o- and p-bromoaniline', 'Only p-bromoaniline']),
  15: (r'Reaction $\mathrm{C_6H_5NH_2+HAuCl_4\rightarrow}'
       r'[\mathrm{C_6H_5NH_3}]^{+}[\mathrm{AuCl_4}]^{-}$ '
       'shows ... behaviour of aniline:',
       ['Acidic', 'Neutral', 'Basic', 'Amphoteric']),
  16: ('Aniline on treatment with bromine water yields white precipitate of:',
       ['o-Bromoaniline', 'p-Bromoaniline', '2, 4, 6-Tribromoaniline', 'm-Bromoaniline']),
  17: ('Which compound does not show diazo coupling reaction?',
       ['', '', '', '']),
  18: ('Which of the following amines give N-nitroso derivative with '
       r'$\mathrm{NaNO_2}$ and HCl?',
       [r'$\mathrm{C_2H_5NH_2}$', '', '', '']),
  19: ("Which of the following does not reduce Tollen's reagent?",
       [r'$\mathrm{CH_3CHO}$', r'$\mathrm{HCOOH}$',
        r'$\mathrm{C_6H_5NHOH}$', r'$\mathrm{C_6H_5NH_2}$']),
  20: ('Aniline on direct nitration produces:',
       ['o-Nitroaniline', 'm-Nitroaniline', 'p-Nitroaniline', 'All']),
  21: ('Nitration of acetanilide followed by hydrolysis gives',
       ['o-Nitroaniline only', 'p-Nitroaniline only',
        'o- & p-Nitroaniline', 'o-Nitroanilinium ion']),
  22: (r'$\mathrm{C_6H_5NH_2}\xrightarrow[0-5^\circ\mathrm C]{\mathrm{NaNO_2/HCl}}A$. '
       "Which is the incorrect structure of product A?",
       [r'$[\mathrm{C_6H_5-N=\overset{+}{N}}]\mathrm{Cl}^{-}$',
        r'$[\mathrm{C_6H_5N_2}]^{+}\mathrm{Cl}^{-}$',
        r'$[\mathrm{C_6H_5-\overset{+}{N}\equiv N}]\mathrm{Cl}^{-}$',
        r'$[\mathrm{C_6H_5-N\equiv\overset{+}{N}}]\mathrm{Cl}^{-}$']),
  23: ('Chloroform and ethanolic KOH is used as a reagent in the following '
       'reaction: (a) Hoffmann carbylamine reaction; '
       '(b) Hoffmann degradation reaction; (c) Reimer–Tiemann reaction; '
       '(d) Hoffmann mustard oil reaction. Code is:',
       ['Only for a', 'Only for a and b', 'Only for b and d', 'Only for a and c']),
}
# Each panel contains one complete printed aromatic molecule, no choice marker.
AMINES_I_Q17_CHOICE_PANELS = [(91,607,201,640), (91,640,201,672),
                             (91,672,201,704), (91,704,201,734)]
