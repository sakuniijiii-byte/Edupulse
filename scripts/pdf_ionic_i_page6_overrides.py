"""Ionic Equilibrium I PDF p.6 Q61–75 and printed p.11 answer grid."""
IONIC_I_PAGE6 = {
    61: (r'What will happen if the pH of the solution of 0.001 M '
         r'$\mathrm{Mg(NO_3)_2}$ solution is adjusted to pH = 9 '
         r'($K_{sp}\mathrm{Mg(OH)_2}=8.9\times10^{-12}$)',
         ['precipitation will take place', 'precipitation will not take place',
          'Solution will be saturated', 'None of these']),
    62: ('When HCl gas is passed through a saturated solution of common salt, '
         'pure NaCl is precipitated because:-',
         ['The impurities dissolve in HCl', 'HCl is slightly soluble in water',
          r'The ionic product $[\mathrm{Na}^{+}]\times[\mathrm{Cl}^{-}]$ '
          'exceeds the solubility product of NaCl',
          r'The solubility product of NaCl is lowered by $\mathrm{Cl}^{-}$ '
          'from aq. HCl']),
    63: ('pH of water is 7. When any substance Y is dissolved in water then '
         'pH becomes 13. Substance Y is a salt of :-',
         ['Strong acid and strong base', 'Weak acid and weak base',
          'Strong acid and weak base', 'Weak acid and strong base']),
    64: ('Minimum pH is shown by aqueous solution of :-',
         [r'0.1 M $\mathrm{BaCl_2}$', r'0.1 M $\mathrm{Ba(NO_3)_2}$',
          r'0.1 M $\mathrm{BeCl_2}$', r'0.1 M $\mathrm{Ba(OH)_2}$']),
    65: ('Given :-\n'
         r'(a) 0.005 M $\mathrm{H_2SO_4}$     (b) 0.1 M $\mathrm{Na_2SO_4}$' '\n'
         r'(c) $10^{-2}$ M NaOH     (d) 0.01 M HCl' '\n'
         'Choose the correct code having same pH :-',
         ['a, c, d', 'b, d', 'a, d', 'a, c']),
    66: ('In the following solutions, the conc. of different acids are given, '
         'which mixture of the acid has highest pH :-',
         [r'$\frac{\mathrm M}{10}\mathrm{H_2SO_4},\ '
          r'\frac{\mathrm M}{20}\mathrm{HNO_3},\ '
          r'\frac{\mathrm M}{10}\mathrm{HClO_4}$',
          r'$\frac{\mathrm M}{20}\mathrm{H_2SO_4},\ '
          r'\frac{\mathrm M}{10}\mathrm{HNO_3},\ '
          r'\frac{\mathrm M}{20}\mathrm{HClO_4}$',
          r'$\frac{\mathrm M}{20}\mathrm{H_2SO_4},\ '
          r'\frac{\mathrm M}{10}\mathrm{HNO_3},\ '
          r'\frac{\mathrm M}{40}\mathrm{HClO_4}$',
          r'$\frac{\mathrm M}{20}\mathrm{H_2SO_4},\ '
          r'\frac{\mathrm M}{5}\mathrm{HNO_3},\ '
          r'\frac{\mathrm M}{5}\mathrm{HClO_4}$']),
    67: ('If 100 mL of pH = 3 and 400 mL of pH = 3 solutions are mixed, '
         'what will be the final pH of mixture',
         ['3.2', '3.0', '3.5', '2.8']),
    68: (r'$10^{-6}$ M HCl is diluted 100 times. Its pH is :-',
         ['6.0', '8.0', '6.95', '9.5']),
    69: ('pH of 0.001M acetic acid would be :-',
         ['2', '> 3', '7', '14']),
    70: (r'At $90^\circ\mathrm C$, the pH of 0.001M KOH solution will be',
         ['3', '11', '5', '9']),
    71: (r'The pH of solution is increased from 3 to 6. Its $\mathrm H^{+}$ '
         'ion concentration will be :-',
         ['Reduced to half', 'Doubled', 'Reduced by 1000 times',
          'Increased by 1000 times']),
    72: ('A solution has pOH equal to 13 at 298 K. The solution will be:-',
         ['Highly acidic', 'Highly basic', 'Moderately basic', 'Unpredictable']),
    73: (r'The pH of the solution containing 10 mL of a 0.1M NaOH and '
         r'10 mL of 0.05M $\mathrm{H_2SO_4}$ would be',
         ['Zero', '1', '>7', '7']),
    74: ('In a solution of pH = 5, more acid is added in order to reduce '
         'the pH upto 2. The increase in hydrogen ion concentration is:-',
         ['100 times', '1000 times', '3 times', '5 times']),
    75: (r'The hydrogen ion concentration in a given solution is '
         r'$6\times10^{-4}$ M. Its pH will be :-',
         ['6', '3.22', '4', '2.']),
}
IONIC_I_PAGE6_PRINTED_KEYS = ''.join('ABCD'[x-1] for x in (2,3,4,3,3,3,2,3,2,4,3,1,4,2,2))
