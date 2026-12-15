"""Chemical Bonding Exercise II PDF p.10 Q1–12; p.16 printed key grid."""
O = r'\mathrm{O_2}'
ONE = '$' + O + '$'
PLUS = '$' + O + '^{+}$'
MINUS = '$' + O + '^{-}$'
DOUBLE_PLUS = '$' + O + '^{2+}$'
DOUBLE_MINUS = '$' + O + '^{2-}$'

def order(*species):
    return ' < '.join(species)

def stability(*species):
    return ' > '.join(species)

BONDING_II_PAGE10 = {
    1: ('Which of the following molecules has the maximum dipole moment :',
        [r'$\mathrm{CO_2}$', r'$\mathrm{CH_4}$',
         r'$\mathrm{NH_3}$', r'$\mathrm{NF_3}$']),
    2: ('Which one of the following species has plane triangular shape :',
        [r'$\mathrm{N_3}^{-}$', r'$\mathrm{NO_3}^{-}$',
         r'$\mathrm{NO_2}^{-}$', r'$\mathrm{CO_2}$']),
    3: ('The correct bond order in the following species is:-',
        [order(DOUBLE_PLUS, MINUS, PLUS), order(PLUS, MINUS, DOUBLE_PLUS),
         order(MINUS, PLUS, DOUBLE_PLUS), order(DOUBLE_PLUS, PLUS, MINUS)]),
    4: ('Which of the following pairs of ions are isoelectronic and isostructural :',
        [r'$\mathrm{ClO_3}^{-}$, $\mathrm{CO_3}^{2-}$',
         r'$\mathrm{SO_3}^{2-}$, $\mathrm{NO_3}^{-}$',
         r'$\mathrm{ClO_3}^{-}$, $\mathrm{SO_3}^{2-}$',
         r'$\mathrm{CO_3}^{2-}$, $\mathrm{SO_3}^{2-}$']),
    5: ('Which of the following options represents the correct bond order :',
        [order(MINUS, ONE, PLUS), MINUS + ' > ' + ONE + ' < ' + PLUS,
         MINUS + ' < ' + ONE + ' > ' + PLUS, stability(MINUS, ONE, PLUS)]),
    6: ("Solubility of the alkaline earth's metal sulphates in water decreases in the sequence :-",
        ['Ca > Sr > Ba > Mg', 'Sr > Ca > Mg > Ba',
         'Ba > Mg > Sr > Ca', 'Mg > Ca > Sr > Ba']),
    7: ('Maximum bond angle at nitrogen is present in which of the following :',
        [r'$\mathrm{NO_2}^{-}$', r'$\mathrm{NO_2}^{+}$',
         r'$\mathrm{NO_3}^{-}$', r'$\mathrm{NO_2}$']),
    8: ('Decreasing order of stability of '
        f'{ONE}, {MINUS}, {PLUS} and {DOUBLE_MINUS} is :-',
        [stability(ONE, PLUS, DOUBLE_MINUS, MINUS),
         stability(MINUS, DOUBLE_MINUS, PLUS, ONE),
         stability(PLUS, ONE, MINUS, DOUBLE_MINUS),
         stability(DOUBLE_MINUS, MINUS, ONE, PLUS)]),
    9: ('In which of the following pairs, both the species are not isostructural :',
        [r'$\mathrm{NH_3}$, $\mathrm{PH_3}$',
         r'$\mathrm{XeF_4}$, $\mathrm{XeO_4}$',
         r'$\mathrm{SiCl_4}$, $\mathrm{PCl_4}^{+}$',
         'Diamond, silicon carbide']),
    10: ('The variation of the boiling points of the hydrogen halides is in the order '
         'HF > HI > HBr > HCl. What explains the higher boiling point of hydrogen fluoride ?',
         ['The bond energy of HF molecules is greater than in other hydrogen halides',
          'The effect of nuclear shielding is much reduced in fluorine which polarises the HF molecule',
          'The electronegativity of fluorine is much higher than for other elements in the group.',
          'There is strong hydrogen bonding between HF molecules']),
    11: (r'Consider the molecules $\mathrm{CH_4}$, $\mathrm{NH_3}$ and $\mathrm{H_2O}$. '
         'Which of the given statements is false ?',
         [r'The H–C–H bond angle in $\mathrm{CH_4}$, the H–N–H bond angle in '
          r'$\mathrm{NH_3}$, and the H–O–H bond angle in $\mathrm{H_2O}$ are all greater than 90°',
          r'The H–O–H bond angle in $\mathrm{H_2O}$ is larger than the H–C–H bond angle in $\mathrm{CH_4}$.',
          r'The H–O–H bond angle in $\mathrm{H_2O}$ is smaller than the H–N–H bond angle in $\mathrm{NH_3}$.',
          r'The H–C–H bond angle in $\mathrm{CH_4}$ is larger than the H–N–H bond angle in $\mathrm{NH_3}$.']),
    12: ('Which one of the following orders is correct for the bond dissociation enthalpy of halogen molecules?',
         [r'$\mathrm{I_2}>\mathrm{Br_2}>\mathrm{Cl_2}>\mathrm{F_2}$',
          r'$\mathrm{Cl_2}>\mathrm{Br_2}>\mathrm{F_2}>\mathrm{I_2}$',
          r'$\mathrm{Br_2}>\mathrm{I_2}>\mathrm{F_2}>\mathrm{Cl_2}$',
          r'$\mathrm{F_2}>\mathrm{Cl_2}>\mathrm{Br_2}>\mathrm{I_2}$']),
}
BONDING_II_PAGE10_PRINTED_KEYS = ''.join('ABCD'[n-1] for n in
    (3, 2, 3, 3, 1, 4, 2, 3, 2, 4, 2, 2))
