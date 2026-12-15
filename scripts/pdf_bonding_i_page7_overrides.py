"""Chemical Bonding I PDF p.7 Q77–90; printed answer grid on p.9.

Q89 consists of four *different* source diagrams. The PDF's sorted text
interleaves their atom labels, so each answer is represented by its whole
label-free panel rather than by orphaned transcription fragments.
"""

_PREFIX = r'\sigma 1s^2\ \sigma^{*}1s^2\ \sigma 2s^2\ \sigma^{*}2s^2\ '
BONDING_I_PAGE7 = {
    77: (r'$\mathrm{O_2}$ molecule is paramagnetic due to :-',
         [r'it contains 2 unpaired electrons in $\pi^{*}2p_x$ and $\pi^{*}2p_y$ molecular orbitals',
          r'it contains no unpaired electrons in $\pi^{*}2p_x$ and $\pi^{*}2p_y$ molecular orbitals',
          r'it contains 2 paired electrons in $\sigma 2s$ orbital',
          r'it contains 1 unpaired electrons in $\sigma 2s$ orbital']),
    78: ('Which is not correct according to M.O.T.',
         [r'$N_b>N_a$  Positive bond order', r'$N_b<N_a$  Negative bond order',
          r'$N_b=N_a$  Zero bond order', r'$N_b>N_a$  Negative bond order']),
    79: ('The molecule having bond order 3 is :-',
         [r'$\mathrm{H_2}$', r'$\mathrm{N_2}$', r'$\mathrm{O_2}$', r'$\mathrm{He_2}^{+}$']),
    80: ('Which is correct electronic configuration for singly positive nitrogen molecule :-',
         ['$' + _PREFIX + r'\pi 2p_x^2\ \pi 2p_y^2\ \sigma 2p_z^1$',
          '$' + _PREFIX + r'\sigma 2p_x^2\ \pi 2p_x^2\ \pi^{*}2p_z^1$',
          '$' + _PREFIX + r'\sigma 2p_z^2\ \pi 2p_x^2\ \pi 2p_y^2$',
          '$' + _PREFIX + r'\sigma 2p_z^2\ \pi 2p_x^1\ \pi 2p_z^1$']),
    81: ('Two nodal planes are present in :-',
         [r'$\pi^{*}2p_x$', r'$\sigma 2p_z$', r'$\pi 2p_x$', r'$\pi 2p_y$']),
    82: ('Which is the most stable :-',
         [r'$\mathrm{N_2}$', r'$\mathrm{N_2}^{+}$',
          r'$\mathrm{N_2}^{-}$', r'$\mathrm{N_2}^{2-}$']),
    83: ('Which set of molecules having same sequence of energy levels.',
         [r'$\mathrm{B_2}$, $\mathrm{O_2}$, $\mathrm{N_2}$',
          r'$\mathrm{O_2}$, $\mathrm{Be_2}$, $\mathrm{F_2}$',
          r'$\mathrm{B_2}$, $\mathrm{C_2}$, $\mathrm{N_2}$',
          r'$\mathrm{N_2}$, $\mathrm{O_2}$, $\mathrm{B_2}$']),
    84: ('In Co-ordinate bond, the acceptor atoms must essentially contain '
         'in its valence shell an orbital:-',
         ['With paired electron', 'With single electron', 'With no electron',
          'With three electron']),
    85: (r'The bonds present in $\mathrm{N_2O_5}$ are :–',
         ['Only ionic', 'Covalent & coordinate', 'Only covalent', 'Covalent & ionic']),
    86: ('Dative bond is present in',
         [r'$\mathrm{SO_3}$', r'$\mathrm{NH_3}$', r'$\mathrm{K_2CO_3}$', r'$\mathrm{BF_3}$']),
    87: ('The compound containing co-ordinate bond is :',
         [r'$\mathrm{H_2SO_4}$', r'$\mathrm{O_3}$', r'$\mathrm{SO_3}$', 'All of these']),
    88: ('Intermolecular hydrogen bonds are not present in:-',
         [r'$\mathrm{CH_3CH_2OH}$', r'$\mathrm{CH_3COOH}$',
          r'$\mathrm{C_2H_5NH_2}$', r'$\mathrm{CH_3OCH_3}$']),
    89: ('In which of the following molecule, the shown hydrogen bond is not possible:-',
         ['', '', '', '']),
    90: ('Correct order of volatility is:-',
         ['HF > HCl > HBr > HI', 'HCl > HBr > HI > HF',
          'HI > HBr > HCl > HF', 'HBr < HCl < HI < HF']),
}
BONDING_I_PAGE7_PRINTED_KEYS = ''.join('ABCD'[n-1] for n in
    (1, 4, 2, 1, 1, 1, 3, 3, 2, 1, 4, 4, 3, 2))
# PDF coordinates in printed answer order A–D. Keep choice numbers outside
# these panels; include *all* atom labels, bonds and hydrogen-bond dashes.
BONDING_I_Q89_PANELS = [
    (345, 413, 442, 460),
    (345, 461, 409, 519),
    (345, 519, 409, 578),
    (344.1, 578, 435, 636),
]
