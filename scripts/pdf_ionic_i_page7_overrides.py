"""Ionic Equilibrium I PDF p.7 Q76–91; printed answer grid on p.11."""
IONIC_I_PAGE7 = {
    76: ('The pOH of a solution is 10.0. The hydrogen ion concentration will be :–\n'
         r'(a) $10^{-10}$    (b) $\frac{K_w}{10^{-10}}$' '\n'
         r'(c) $\frac{K_w}{10^{-8}}$    (d) $10^{-4}$',
         ['a, d', 'b, c', 'a, b, c', 'None']),
    77: ('An aqueous solution whose pH = 0 is :-',
         ['Basic', 'Acidic', 'Neutral', 'Amphoteric']),
    78: ('Following five solution of KOH were prepare as–\n'
         r'$\begin{array}{lll}\text{First}&\rightarrow&0.1\text{ moles in }1\mathrm L\\'
         r'\text{Second}&\rightarrow&0.2\text{ moles in }2\mathrm L\\'
         r'\text{Third}&\rightarrow&0.3\text{ moles in }3\mathrm L\\'
         r'\text{Fourth}&\rightarrow&0.4\text{ moles in }4\mathrm L\\'
         r'\text{Fifth}&\rightarrow&0.5\text{ moles in }5\mathrm L\end{array}$' '\n'
         'The pH of resultant solution is :–',
         ['2', '1', '13', '7']),
    79: ('The pH of a 0.02 M ammonia solution which is 5% ionised will be :-',
         ['2', '11', '5', '7']),
    80: (r'For $\frac{\mathrm N}{10}\mathrm{H_2SO_4}$, pH value is :-',
         ['1', '0.586', '0.856', 'None']),
    81: (r'An aqueous solution of HCl is $10^{-9}$ M HCl. '
         'The pH of the solution should be:-',
         ['9', 'Between 6 and 7', '7', 'Unpredictable']),
    82: ('How many moles of HCl must be removed from 1 litre of aqueous '
         'HCl solution to change its pH from 2 to 3 :-',
         ['1', '0.02', '0.009', '0.01']),
    83: (r'8 g NaOH and 4.9 g $\mathrm{H_2SO_4}$ are present in one '
         'litre of the solution. What is its pH',
         ['1', '13', '12', '2']),
    84: ('Calculate pH of a solution whose 100 mL contains 0.2 g NaOH '
         'dissolved in it :-',
         ['10.699', '11.699', '12.699', '13.699']),
    85: ('What is the quantity of NaOH present in 250 cc of the solution, '
         'so that it gives a pH = 13 :-',
         [r'$10^{-13}$ g', r'$10^{-1}$ g', '1.0 g', '4.0 g']),
    86: (r'0.001 mol of the strong electrolyte $\mathrm{M(OH)_2}$ has '
         r'been dissolved to make a 20 mL of its saturated solution. '
         r'Its pH will be : - [$K_w=1\times10^{-14}$]',
         ['13', '3.3', '11', '9.8']),
    87: ('Choose the wrong statement :-',
         [r'For a neutral solution : $[\mathrm H^{+}]=[\mathrm{OH}^{-}]=\sqrt{K_w}$',
          r'For an acidic solution : $[\mathrm H^{+}]>\sqrt{K_w}$ & '
          r'$[\mathrm{OH}^{-}]<\sqrt{K_w}$',
          r'For a basic solution : $[\mathrm H^{+}]<\sqrt{K_w}$ & '
          r'$[\mathrm{OH}^{-}]>\sqrt{K_w}$',
          r'For a neutral solution : $[\mathrm H^{+}]=[\mathrm{OH}^{-}]=10^{-7}$ M '
          '(at all temperatures)']),
    88: ('The pH of 0.1 M solution of the following salts increases in order :-',
         [r'NaCl < $\mathrm{NH_4Cl}$ < NaCN < HCl',
          r'NaCN < $\mathrm{NH_4Cl}$ < NaCl < HCl',
          r'HCl < NaCl < NaCN < $\mathrm{NH_4Cl}$',
          r'HCl < $\mathrm{NH_4Cl}$ < NaCl < NaCN']),
    89: (r'In a buffer solution the ratio of concentration of $\mathrm{NH_4Cl}$ '
         r'and $\mathrm{NH_4OH}$ is 1 : 1. When it changes to 2 : 1, pH of buffer :-',
         ['Increases', 'Decreases', 'No effect', 'None of these']),
    90: (r'To 50 mL of 0.05M formic acid, how much volume of 0.10M sodium '
         r'formate must be added to get a buffer solution of pH = 4.0 ? '
         r'($\mathrm{p}K_a$ of the acid is 3.8)',
         ['50 mL', '4 mL', '39.6 mL', '100 mL']),
    91: ('In a mixture of weak acid and its salt, the ratio of concentration '
         'of acid to salt is increased ten-fold. The pH of the solution :-',
         ['Decreases by one', 'Increases by one-tenth',
          'Increases by one', 'Increases ten-fold']),
}
# Publisher prints D for Q76 although (b) and (d) both equal 10^-4 at 25 C;
# preserve the source key rather than silently correcting the exercise.
IONIC_I_PAGE7_PRINTED_KEYS = ''.join('ABCD'[n-1] for n in (4,2,3,2,1,2,3,2,3,3,1,4,4,2,3,1))
