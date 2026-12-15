"""Ionic Equilibrium Exercise I p.9 Q106–117; printed answer grid on p.11."""
IONIC_I_PAGE9 = {
    106: (r'A solution contains 0.2M $\mathrm{NH_4OH}$ and 0.2M '
          r'$\mathrm{NH_4Cl}$. If 1.0 mL of 0.001 M HCl is added to it. '
          r'What will be the $[\mathrm{OH}^{-}]$ of the resulting solution '
          r'[$K_b=2\times10^{-5}$] :-',
          [r'$2\times10^{-5}$', r'$5\times10^{-10}$',
           r'$2\times10^{-3}$', 'None of these']),
    107: (r'Henderson equation $\mathrm{pH}-\mathrm{p}K_a=1$ will be '
          'applicable to an acidic buffer when :-',
          ['[Acid] = [Conjugate base]',
           r'[Acid] $\times$ 10 = [Conjugate base]',
           r'[Acid] = [Conjugate base] $\times$ 10', 'None of these']),
    108: (r'0.05 M ammonium hydroxide solution is dissolved in 0.001 M '
          r'ammonium chloride solution. What will be the $\mathrm{OH}^{-}$ '
          r'ion concentration of this solution: '
          r'$K_b(\mathrm{NH_4OH})=1.8\times10^{-5}$',
          [r'$3.0\times10^{-3}$', r'$9.0\times10^{-4}$',
           r'$9.0\times10^{-3}$', r'$3.0\times10^{-4}$']),
    109: ('When 0.02 moles of NaOH are added to a litre of buffer solution, '
          'its pH changes from 5.75 to 5.80. What is its buffer capacity :-',
          ['0.4', '0.05', '–0.05', '2.5']),
    110: (r'Calculate the pH of a buffer prepared by mixing 300 cc of 0.3 M '
          r'$\mathrm{NH_3}$ and 500 cc of 0.5 M $\mathrm{NH_4Cl}$. '
          r'$K_b$ for $\mathrm{NH_3}$ = $1.8\times10^{-5}$ :-',
          ['8.1187', '9.8117', '8.8117', 'None of these']),
    111: (r'Calculate the ratio of pH of a solution containing 1 mole of '
          r'$\mathrm{CH_3COONa}$ + 1 mole of HCl per litre and of other '
          r'solution containing 1 mole $\mathrm{CH_3COONa}$ + 1mole of '
          'acetic acid per litre :-',
          ['1 : 1', '2 : 1', '1 : 2', '2 : 3']),
    112: (r'10 mL of a solution contains 0.1 M $\mathrm{NH_4Cl}$ + 0.01 M '
          r'$\mathrm{NH_4OH}$. Which addition would not change the pH of '
          'solution :–',
          ['Adding 1 mL water', r'Adding 5 mL of 0.1 M $\mathrm{NH_4Cl}$',
           r'Adding 5 mL of 0.1 M $\mathrm{NH_4OH}$',
           r'Adding 10 mL of 0.1 M $\mathrm{NH_4Cl}$']),
    113: (r'$\frac{\mathrm N}{10}$ acetic acid was titrated with '
          r'$\frac{\mathrm N}{10}$ NaOH. When 25%, 50% and 75% of '
          r'titration is over then the pH of solution will be :- '
          r'[$K_a=10^{-5}$]',
          ['5 + log 1/3, 5, 5 + log 3',
           '5 + log 3, 4, 5 + log 1/3',
           '5 – log 1/3, 5, 5 – log 3',
           '5 – log 1/3, 4, 5 + log 1/3']),
    114: (r'The conjugate acid of $\mathrm O^{-2}$ is :-',
          [r'$\mathrm{O_2}^{+}$', r'$\mathrm H^{+}$',
           r'$\mathrm{H_3O}^{+}$', r'$\mathrm{OH}^{-}$']),
    115: ('Ionization constant of AOH and BOH base are '
          r'$K_{b_1}$ and $K_{b_2}$. Their relation is '
          r'$\mathrm{p}K_{b_1}<\mathrm{p}K_{b_2}$. Conjugate of following '
          'base, does not show maximum pH :',
          ['AOH', 'BOH', 'Both of them', 'None of these']),
    116: ('Select the species which can function as lewis base, bronsted '
          'acid and bronsted base:-\n'
          r'(a) $\mathrm{H_2O}$    (b) $\mathrm{NH_4}^{+}$    '
          r'(c) $\mathrm N^{-3}$' '\nCorrect code is :-',
          ['Only a', 'a, b', 'a, c', 'b, c']),
    117: ('Which ion does not show acid behaviour :-',
          [r'$[\mathrm{Al}(\mathrm{H_2O})_6]^{+3}$',
           r'$[\mathrm{Fe}(\mathrm{H_2O})_6]^{+3}$',
           r'$\mathrm{HPO_4}^{-2}$', r'$\mathrm{ClO_3}^{-}$']),
}
IONIC_I_PAGE9_PRINTED_KEYS = ''.join('ABCD'[n-1] for n in
                                      (1, 2, 2, 1, 3, 3, 1, 1, 4, 2, 1, 4))
