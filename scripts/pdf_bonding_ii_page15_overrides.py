"""Chemical Bonding Exercise II PDF p.15 Q55–63; p.16 printed answer grid.

Q59 keeps both matching columns and the selection prompt as one stem crop.
Q61 keeps all four distinct printed orbital orders as explicit typeset choices.
"""
_SIGMA_BASE = r'\sigma_{1s}<\sigma_{1s}^{*}<\sigma_{2s}<\sigma_{2s}^{*}<'
_SIGMA_Z = r'\sigma_{2p_z}'
_SIGMA_Z_STAR = r'\sigma_{2p_z}^{*}'
_PI = r'(\pi_{2p_x}=\pi_{2p_y})'
_PI_STAR = r'(\pi_{2p_x}^{*}=\pi_{2p_y}^{*})'

def _lines(*parts):
    # Break only between printed terms: KaTeX spans do not wrap on mobile.
    return '\n'.join(f'${part}$' for part in parts)

BONDING_II_PAGE15 = {
    55: ("Amongst the following which one will have maximum 'lone pair-lone pair' electron repulsions?",
         [r'$\mathrm{IF_5}$', r'$\mathrm{SF_4}$',
          r'$\mathrm{XeF_2}$', r'$\mathrm{ClF_3}$']),
    56: (r'Which one of the following statements is true about the structure of '
         r'$\mathrm{CO_3}^{2-}$ ion ?',
         ['Out of the three C–O bonds, two are longer and one is shorter.',
          r'It has three sigma and three $\pi$-bonds.',
          'All three C-O bonds are equal in length with a bond order in between 1 and 2.',
          r'It can be explained by considering $sp^3$ hybridization.']),
    57: ('Which one of the following is the correct order of decreasing bond enthalpies '
         'for the given species ?',
         [r'$\mathrm{N_2}>\mathrm{O_2}>\mathrm{O_2}^{2-}>\mathrm{O_2}^{-}$',
          r'$\mathrm{N_2}>\mathrm{O_2}>\mathrm{O_2}^{-}>\mathrm{O_2}^{2-}$',
          r'$\mathrm{O_2}>\mathrm{N_2}>\mathrm{O_2}^{-}>\mathrm{O_2}^{2-}$',
          r'$\mathrm{O_2}^{2-}>\mathrm{O_2}^{-}>\mathrm{O_2}>\mathrm{N_2}$']),
    58: ('The correct order of bond angles in the following compounds/species is:',
         [r'$\mathrm{H_2O}<\mathrm{NH_3}<\mathrm{NH_4}^{+}<\mathrm{CO_2}$',
          r'$\mathrm{H_2O}<\mathrm{NH_4}^{+}<\mathrm{NH_3}<\mathrm{CO_2}$',
          r'$\mathrm{H_2O}<\mathrm{NH_4}^{+}=\mathrm{NH_3}<\mathrm{CO_2}$',
          r'$\mathrm{CO_2}<\mathrm{NH_3}<\mathrm{H_2O}<\mathrm{NH_4}^{+}$']),
    59: ('Match List-I with List-II :',
         ['(a) – (ii), (b) – (iii), (c) – (iv), (d) – (i)',
          '(a) – (iii), (b) – (iv), (c) – (ii), (d) – (i)',
          '(a) – (iv), (b) – (iii), (c) – (i), (d) – (ii)',
          '(a) – (iii), (b) – (iv), (c) – (i), (d) – (ii)']),
    60: ('Amongst the following, the total number of species NOT having eight '
         'electrons around central atom in its outer most shell, is '
         r'$\mathrm{NH_3}$, $\mathrm{AlCl_3}$, $\mathrm{BeCl_2}$, '
         r'$\mathrm{CCl_4}$, $\mathrm{PCl_5}$ :',
         ['2', '4', '1', '3']),
    61: (r'The correct order of energies of molecular orbitals of $\mathrm{N_2}$ molecule, is',
         [_lines(_SIGMA_BASE, _SIGMA_Z+'<'+_PI+'<', _PI_STAR+'<'+_SIGMA_Z_STAR),
          _lines(_SIGMA_BASE, _SIGMA_Z+'<'+_SIGMA_Z_STAR+'<', _PI+'<', _PI_STAR),
          _lines(_SIGMA_BASE, _PI+'<', _PI_STAR+'<', _SIGMA_Z+'<'+_SIGMA_Z_STAR),
          _lines(_SIGMA_BASE, _PI+'<', _SIGMA_Z+'<'+_PI_STAR+'<', _SIGMA_Z_STAR)]),
    62: ('Intermolecular forces are forces of attraction and repulsion between '
         'interacting particles that will include :\n'
         'A. dipole - dipole forces.\n'
         'B. dipole - induced dipole forces\n'
         'C. hydrogen bonding\n'
         'D. covalent bonding\n'
         'E. dispersion forces\n'
         'Choose the most appropriate answer from the options given below :',
         ['A,B,C,D are correct', 'A,B,C,E are correct',
          'A,C,D,E are correct', 'B,C,D,E are correct']),
    63: (r'The correct order of dipole moments for molecules $\mathrm{NH_3}$, '
         r'$\mathrm{H_2S}$, $\mathrm{CH_4}$ and HF, is :',
         [r'$\mathrm{CH_4}>\mathrm{H_2S}>\mathrm{NH_3}>\mathrm{HF}$',
          r'$\mathrm{H_2S}>\mathrm{NH_3}>\mathrm{HF}>\mathrm{CH_4}$',
          r'$\mathrm{NH_3}>\mathrm{HF}>\mathrm{CH_4}>\mathrm{H_2S}$',
          r'$\mathrm{HF}>\mathrm{NH_3}>\mathrm{H_2S}>\mathrm{CH_4}$']),
}
BONDING_II_PAGE15_PRINTED_KEYS = 'CCBABDDBD'
# Printed table (a)–(d), including the two-line (ii) and selection prompt;
# stop before the first code choice at PDF y=692.9.
BONDING_II_Q59_TABLE = (76, 569, 294, 692.2)
