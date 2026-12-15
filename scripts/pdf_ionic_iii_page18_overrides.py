"""Ionic Equilibrium Exercise III PDF p.18 Q40–51; p.19 answer grid."""
STATEMENT_OPTIONS = [
    'Statement-I & statement-II are incorrect',
    'Statement-I & statement-II are correct',
    'Statement-I is incorrect but statement-II is correct',
    'Statement-I is correct but statement-II is incorrect',
]
IONIC_III_PAGE18 = {
    40: ('Which of the following pair constitutes a buffer :-',
         [r'$\mathrm{HNO_2}$ & $\mathrm{NaNO_2}$', 'NaOH & NaCl',
          r'$\mathrm{HNO_3}$ & $\mathrm{NH_4NO_3}$', 'HCl & KCl']),
    41: (r'The hydrogen ion concentration of a $10^{-8}$ M HCl aqueous '
         r'solution at 298 K ($K_w=10^{-14}$) is approximately :-',
         [r'$1.0\times10^{-6}$ M', r'$1.1\times10^{-7}$ M',
          r'$9.525\times10^{-8}$ M', r'$1.0\times10^{-8}$ M']),
    42: (r'Calculate the pOH of a solution at $25^\circ\mathrm C$ '
         r'that contains $1\times10^{-10}$M of hydronium ions, i.e., '
         r'$\mathrm{H_3O}^{+}$',
         ['7.000', '4.000', '9.000', '1.000']),
    43: (r'A weak acid HA has a $K_a$ of $1.00\times10^{-5}$. '
         'If 0.100 moles of this acid is dissolved in one litre of water. '
         'The percentage of acid dissociated at equilibrium is closest to :-',
         ['99.0%', '1.00%', '99.9%', '0.100%']),
    44: ('Equimolar solutions of the following were prepared in water '
         'separately. Which one of the solutions will record the highest pH?',
         [r'$\mathrm{BaCl_2}$', r'$\mathrm{MgCl_2}$',
          r'$\mathrm{CaCl_2}$', r'$\mathrm{SrCl_2}$']),
    45: ('Equal volumes of three acid solutions of pH 3, 4 and 5 are '
         r'mixed in a vessel. What will be the $\mathrm{H}^{+}$ ion '
         'concentration in the mixture ?',
         [r'$3.7\times10^{-4}$ M', r'$3.7\times10^{-3}$ M',
          r'$1.11\times10^{-3}$ M', r'$1.11\times10^{-4}$ M']),
    46: (r'At 25°C, calculate the pH of 500 mL of aqueous solution '
         r'containing 0.74 gm of $\mathrm{Ca(OH)_2}$ ?',
         ['1.4', '12.6', '2.8', '11.2']),
    47: (r'Determine the volume of water required to dissolve 20mg of '
         r'$\mathrm{CaSO_4}$ at 298 K. ($K_{sp}$ of $\mathrm{CaSO_4}$ '
         r'at 298K = $9\times10^{-6}$)',
         ['4.9 ml', '490 ml', '0.49 ml', '49 ml']),
    48: ('0.01 M NaX solution is 1% hydrolysed. Find the ionisation '
         'constant of weak acid HX and pH of NaX solution.',
         [r'$10^{-6}$, 8', r'$10^{-8}$, 9',
          r'$10^{-8}$, 8.5', r'$10^{-8}$, 10']),
    49: ('Point out the conjugate acids for the following Bronsted '
         r'bases $\mathrm{NH_2}^{-}$, $\mathrm{NH_3}$ and '
         r'$\mathrm{HCOO}^{-}$ respectively',
         [r'$\mathrm{NH_3}$, $\mathrm{NH_2}^{-}$ and $\mathrm{HCOOH}$',
          r'$\mathrm{NH_3}$, $\mathrm{NH_4}^{+}$ and $\mathrm{HCOOH}$',
          r'$\mathrm{N}^{-3}$, $\mathrm{NH_2}^{-2}$ and $\mathrm{HCOOH}$',
          r'$\mathrm{NH_2}^{-}$, $\mathrm{NH_4}^{+}$ and $\mathrm{HCOOH}$']),
    50: ('Given below are two statements:\n'
         r'Statement-I : pH of a $1.0\times10^{-8}$ M solution of HCl is 8 at 25°C. '
         r'Statement-II : HCl is strong acid and negative log of free '
         r'$\mathrm{H}^{+}$ concentration for dilute solution is called its pH. '
         'In the light of the above statements, choose the most appropriate '
         'answer from the options given below:', STATEMENT_OPTIONS),
    51: ('Given below are two statements:\n'
         'Statement-I : Solubility of AgBr decreases in presence of Ammonia. '
         r'Statement-II : AgBr from a complex $[\mathrm{Ag(NH_2)_2}]^{+}$ '
         'inpresence of Ammonia. In the light of the above statements, '
         'choose the most appropriate answer from the options given below:',
         STATEMENT_OPTIONS),
}
IONIC_III_PAGE18_PRINTED_KEYS = ''.join('ABCD'[n-1] for n in
    (1, 2, 2, 2, 1, 1, 2, 4, 4, 2, 3, 3))
