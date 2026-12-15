"""Ionic Equilibrium Exercise I printed p.8 Q92–105; answer grid on p.11."""
IONIC_I_PAGE8 = {
    92: (r'$\mathrm{p}K_b$ for $\mathrm{NH_4OH}$ at certain temperature is 4.74. '
         r'The pH of basic buffer containing equimolar concentration of '
         r'$\mathrm{NH_4OH}$ and $\mathrm{NH_4Cl}$ will be:-',
         ['7.74', '4.74', '2.37', '9.26']),
    93: ('Which can act as buffer :-',
         [r'$\mathrm{NH_4OH}$ + NaOH', r'HCOOH + $\mathrm{CH_3COONa}$',
          '40 mL 0.1 M NaCN + 20 mL of 0.1 M HCl', 'None of them']),
    94: ('The buffer solution play an important role in :-',
         ['Increasing the pH value', 'Decreasing the pH value',
          'Keeping the pH constant', 'Solution will be neutral']),
    95: (r'$K_a$ for HCN is $5\times10^{-10}$ at $25^\circ\mathrm C$. '
         'For maintaining a constant pH of 9, the volume of 5M KCN '
         'solution required to be added to 10mL of 2M HCN solution is-',
         ['4 mL', '7.95 mL', '2 mL', '9.3 mL']),
    96: (r'Buffering action of a mixture of $\mathrm{CH_3COOH}$ and '
         r'$\mathrm{CH_3COONa}$ is maximum when the ratio of salt to acid '
         'is equal to -',
         ['1.0', '100.0', '10.0', '0.1']),
    97: (r'A basic buffer will obey the equation $\mathrm{pOH}-\mathrm{p}K_b=1$ '
         'only under condition:-',
         ['[Conjugate acid] : [base] = 1 : 10',
          '[Conjugate acid] = [base]',
          '[Conjugate acid] : [base] = 10 : 1', 'None of these']),
    98: (r'The total number of different kind of buffers obtained during '
         r'the titration of $\mathrm{H_3PO_4}$ with NaOH are :-',
         ['3', '1', '2', '0']),
    99: (r'A certain acidic buffer solution contains equal concentration of '
         r'$\mathrm X^{-}$ and HX. The $K_b$ for $\mathrm X^{-}$ is '
         r'$10^{-10}$. The pH of the buffer is :-',
         ['4', '7', '10', '14']),
    100: ('When 1.0 mL of dil. HCl acid is added to 100 mL of a buffer '
          'solution of pH 4.0. The pH of the solution',
          ['Becomes 7', 'Does not change', 'Becomes 2', 'Becomes 10']),
    101: (r'The pH of blood is maintained by $\mathrm{CO_2}$ and '
          r'$\mathrm{H_2CO_3}$ in the body and chemical constituents of '
          'blood. This phenomenon is called :-',
          ['Colloidal', 'Buffer action', 'Acidity', 'Salt balance']),
    102: ('Which of the following solutions does not act as buffer :–',
          [r'$\mathrm{H_3PO_4}$ + $\mathrm{NaH_2PO_4}$',
           r'$\mathrm{NaHCO_3}$ + $\mathrm{H_2CO_3}$',
           r'$\mathrm{NH_4Cl}$ + HCl',
           r'$\mathrm{CH_3COOH}$ + $\mathrm{CH_3COONa}$']),
    103: (r'On addition of NaOH to $\mathrm{CH_3COOH}$ solution, 60% of '
          r'the acid is neutralised. If $\mathrm{p}K_a$ of '
          r'$\mathrm{CH_3COOH}$ is 4.7 then the pH of the resulting '
          'solution is :-',
          ['More than 4.7 but less than 5.0',
           'Less than 4.7 but more than 4.0',
           'More than 5.0', 'Remains unchanged']),
    104: ('500 mL of 0.2 M acetic acid are added to 500 mL of 0.30 M '
          'sodium acetate solution. If the dissociation constant of acetic '
          r'acid is $1.5\times10^{-5}$ then pH of the resulting solution is:-',
          ['5.0', '9.0', '3.0', '4.0']),
    105: ('Half of the formic acid solution is neutralised on addition of '
          r'a KOH solution to it. If $K_a(\mathrm{HCOOH})=2\times10^{-4}$ '
          'then pH of the solution is : (log 2 = 0.3010)',
          ['3.6990', '10.3010', '3.85', '4.3010']),
}
IONIC_I_PAGE8_PRINTED_KEYS = ''.join('ABCD'[n-1] for n in
                                      (4, 3, 3, 3, 1, 3, 1, 1, 2, 2, 3, 1, 1, 1))
