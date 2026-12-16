"""Chemical Kinetics Exercise I PDF p.5 Q32–43 and p.11 printed key.

Q43's printed X/Y concentration graph remains one complete stem crop. Q36
reuses the earlier PDF-checked rate-law transcription, with a cross-check.
"""
KINETICS_I_PAGE5 = {
    32: (r'The chemical reaction $2\mathrm{O_3}\rightarrow3\mathrm{O_2}$ proceeds as follows. '
         r'$\mathrm{O_3}\rightleftharpoons\mathrm{O_2}+\mathrm{O}$ ............. (fast); '
         r'$\mathrm{O}+\mathrm{O_3}\rightarrow2\mathrm{O_2}$ ............. (slow). '
         'The rate law expression should be –',
         [r'$r=K[\mathrm{O_3}]^2$', r'$r=K[\mathrm{O_3}]^2[\mathrm{O_2}]^{-1}$',
          r'$r=K[\mathrm{O_3}][\mathrm{O_2}]$', 'Unpredictable']),
    33: (r'The hypothetical reaction $\mathrm{A_2+B_2\rightarrow2AB}$ follows the mechanism as given below – '
         r'$\mathrm{A_2}\rightleftharpoons\mathrm{A}+\mathrm{A}$ ............. (fast); '
         r'$\mathrm{A+B_2\rightarrow AB+B}$ ............. (slow); '
         r'$\mathrm{A+B\rightarrow AB}$ ............. (fast). '
         'The order of the over all reaction is –',
         ['2', '1', r'$1\frac12$', 'Zero']),
    34: (r'The rate for the reaction $\mathrm{RCl+NaOH(aq)\rightarrow ROH+NaCl}$ is given by '
         r'$\mathrm{rate}=k_1[\mathrm{RCl}]$. The rate of the reaction is –',
         ['Doubled on doubling the concentration of NaOH',
          'Halved on reducing the concentration of RCl to half',
          'Decreased on increasing the temperature of reaction',
          'Unaffected by increasing the temperature of the reaction']),
    35: (r'For reaction $\mathrm{NO_2+CO\rightarrow CO_2+NO}$, the rate expression is, '
         r'$\mathrm{Rate}=k[\mathrm{NO_2}]^2$. The number of molecules of CO involved in '
         'the slowest step will be –',
         ['0', '1', '2', '3']),
    36: (r'The rate law of the reaction $A+2B\rightarrow\mathrm{product}$ is given by '
         r'$\dfrac{d[P]}{dt}=K[A]^2[B]$. If A is taken in large excess, '
         'the order of the reaction will be –',
         ['Zero', '1', '2', '3']),
    37: ('The acidic hydrolysis of ester is –',
         [r'Psuedo I$^{\mathrm{st}}$ order reaction',
          r'II$^{\mathrm{nd}}$ order reaction', 'Trimolecular reaction', 'All of the above']),
    38: (r'The reaction $2A+B\rightarrow P$, follows the mechanism '
         r'$2A\rightleftharpoons\mathrm{A_2}$ (fast); '
         r'$\mathrm{A_2}+B\rightarrow P$ (slow). The order of the reaction is :–',
         ['1.5', '3', '1', '2']),
    39: (r'For the reaction $2\mathrm{NO}+\mathrm{Cl_2}\rightarrow2\mathrm{NOCl}$ the following '
         r'mechanism has been proposed. $\mathrm{NO+Cl_2}\rightleftharpoons\mathrm{NOCl_2}$ (fast); '
         r'$\mathrm{NOCl_2+NO\rightarrow2NOCl}$ (slow). The rate law for the reaction is :-',
         [r'$\mathrm{Rate}=K[\mathrm{NO}]^2[\mathrm{Cl_2}]$',
          r'$\mathrm{Rate}=K[\mathrm{NO}][\mathrm{Cl_2}]^2$',
          r'$\mathrm{Rate}=K[\mathrm{NOCl_2}]$',
          r'$\mathrm{Rate}=K[\mathrm{NOCl}]^2$']),
    40: ('The rate constant is numerically the same for three reactions of first, second and third order '
         'respectively. Which one is true at a moment for rate of all three reactions if concentration '
         'of reactants is same and greater than 1 M.',
         [r'$r_1=r_2=r_3$', r'$r_1>r_2>r_3$', r'$r_1<r_2<r_3$', 'All']),
    41: (r'$K$ for a zero order reaction is $2\times10^{-2}\,\mathrm{mol\,L^{-1}\,s^{-1}}$. '
         'If the concentration of the reactant after 25s is 0.5M, the initial concentration must have been.',
         ['0.5 M', '1.25 M', '12.5 M', '1.0 M']),
    42: (r'The decomposition of $\mathrm{N_2O_5}$ occurs as, '
         r'$2\mathrm{N_2O_5}\rightarrow4\mathrm{NO_2}+\mathrm{O_2}$, and follows first order kinetics; hence',
         ['The reaction is bimolecular', 'The reaction is unimolecular',
          r'$t_{1/2}\propto a^0$', r'$t_{1/2}\propto a^2$']),
    43: (r'The accompanying figure depicts the change in concentration of species X and Y for the '
         r'reaction $X\rightarrow Y$ as a function of time. The point of intersection of the two curves represents.',
         [r'$t_{1/2}$', r'$t_{3/4}$', r'$t_{2/3}$', 'Data is insufficient to predict']),
}
KINETICS_I_PAGE5_PRINTED_KEYS = 'BCBABABACDCA'
