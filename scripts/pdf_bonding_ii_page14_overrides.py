"""Chemical Bonding Exercise II PDF p.14 Q45–54; p.16 printed answer grid.

Q45 preserves its complete labelled energy curve and prompt as a stem crop;
Q47/Q50 preserve both printed matching columns. Options stay text-only.
"""
BONDING_II_PAGE14 = {
    45: ('The potential energy (y) curve for '
         r'$\mathrm{H_2}$ formation as a function of internuclear distance (x) '
         'of the H atoms is shown below.',
         [r'$(b-a)$', r'$\frac{c-a}{2}$', r'$\frac{b-a}{2}$', r'$(c-a)$']),
    46: (r'$\mathrm{BF_3}$ is planar and electron deficient compound. '
         'Hybridization and number of electrons around the central atom, respectively are:',
         [r'$sp^3$ and 4', r'$sp^3$ and 6', r'$sp^2$ and 6', r'$sp^2$ and 8']),
    47: ('Match List - I with List - II.',
         ['(a)-(iv), (b)-(iii), (c)-(i), (d)-(ii)',
          '(a)-(ii), (b)-(iii), (c)-(iv), (d)-(i)',
          '(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)',
          '(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)']),
    48: ('Which of the following molecules is non-polar in nature ?',
         [r'$\mathrm{POCl_3}$', r'$\mathrm{CH_2O}$',
          r'$\mathrm{SbCl_5}$', r'$\mathrm{NO_2}$']),
    49: ('From the following pairs of ions which one is not an iso-electronic pair ?',
         [r'$\mathrm{O}^{2-}$, $\mathrm{F}^{-}$',
          r'$\mathrm{Na}^{+}$, $\mathrm{Mg}^{2+}$',
          r'$\mathrm{Mn}^{2+}$, $\mathrm{Fe}^{3+}$',
          r'$\mathrm{Fe}^{2+}$, $\mathrm{Mn}^{2+}$']),
    50: ('Match the columns.',
         ['a – i, b – iv, c – ii, d – iii',
          'a – ii, b – i, c – iv, d – iii',
          'a – iii, b – ii, c – i, d – iv',
          'a – iv, b – iii, c – ii, d – i']),
    51: ('Which of the following has greater bond length?',
         ['P – O', 'S – O', 'Cl – O', 'O = O']),
    52: ('Amongst sodium halides (NaF, NaCl, NaBr and NaI), NaF has '
         'the highest melting point because of',
         ['highest oxidising power', 'lowest polarity',
          'maximum ionic character', 'minimum ionic character']),
    53: (r'In $\mathrm{SiF_6}^{2-}$ and $\mathrm{SiCl_6}^{2-}$ which one is known and why?',
         [r'$\mathrm{SiF_6}^{2-}$ because of small size of F',
          r'$\mathrm{SiF_6}^{2-}$ because of large size of F',
          r'$\mathrm{SiCl_6}^{2-}$ because of small size of Cl',
          r'$\mathrm{SiCl_6}^{2-}$ because of large size of Cl']),
    54: ('Which amongst following is incorrect statement?',
         [r'$\mathrm{C_2}$ molecule has four electrons in its two degenerate '
          r'$\pi$ molecular orbitals.',
          r'$\mathrm{H_2}^{+}$ ion has one electron',
          r'$\mathrm{O_2}^{+}$ ion is diamagnetic.',
          r'The bond orders of $\mathrm{O_2}^{+}$, $\mathrm{O_2}$, '
          r'$\mathrm{O_2}^{-}$ and $\mathrm{O_2}^{2-}$ are '
          '2.5, 2, 1.5 and 1, respectively.']),
}
BONDING_II_PAGE14_PRINTED_KEYS = 'ACACDBACAC'
# Entire chart/prompt and complete two-column tables; stop before answer (1).
BONDING_II_PAGE14_PANELS = {45: (75, 112, 260, 219.5),
                            47: (73, 425, 294, 533.2),
                            50: (330, 111, 527, 209)}
