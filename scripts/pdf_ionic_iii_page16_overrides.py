"""Ionic Equilibrium Exercise III printed p.16 Q14–27; p.19 answer grid."""
IONIC_III_PAGE16 = {
    14: (r'$K_{sp}$ of $\mathrm{Ca_3(PO_4)_2}$ is :-',
         [r'$[\mathrm{Ca}^{+2}][\mathrm{PO_4}^{-3}]^2$',
          r'$[\mathrm{Ca}^{+2}]^3[\mathrm{PO_4}^{-3}]^2$',
          r'$[\mathrm{Ca}^{+2}]^2[\mathrm{PO_4}^{-3}]^3$',
          r'$[\mathrm{Ca}^{+2}][\mathrm{PO_4}^{-3}]$']),
    15: (r'An acid HA has dissociated in following manner '
         r'$\mathrm{HA\rightleftharpoons H^{+}+A^{-}}$. It has '
         'concentration 1 M and pH = 5 then find out dissociation constant :-',
         [r'$1\times10^{-10}$', r'$1\times10^{-5}$',
          r'$5\times10^{-5}$', '5']),
    16: (r'Aqueous solution of $\mathrm{Al_2(SO_4)_3}$ is :–',
         ['Basic & acidic', 'Neutral', 'Basic', 'Acidic']),
    17: (r'In a saturated solution of the sparingly soluble salt '
         r'$\mathrm{AgIO_3}$ (Molecular mass = 283). The equilibrium '
         r'which sets in is $\mathrm{AgIO_3}_{(s)}\rightleftharpoons$ '
         r'$\mathrm{Ag}^{+}_{(aq)}+\mathrm{IO_3}^{-}_{(aq)}$. If the solubility product '
         r'constant $K_{sp}$ of $\mathrm{AgIO_3}$ at a given temperature '
         r'is $1.0\times10^{-8}$, what is the mass of $\mathrm{AgIO_3}$ '
         'contained in 100 mL of its saturated solution :',
         [r'$2.83\times10^{-3}$ g', r'$1.0\times10^{-7}$ g',
          r'$1.0\times10^{-4}$ g', r'$28.3\times10^{-2}$ g']),
    18: (r'The solubility product of AgCl is $1\times10^{-10}$, '
         'then molar solubility of AgCl is :-',
         [r'$1\times10^{-10}$', r'$1\times10^{-7}$',
          r'$1\times10^{-5}$', r'$1\times10^{-8}$']),
    19: (r'$K_a$ for $\mathrm{CH_3COOH}$ is $1.8\times10^{-5}$. '
         r'Find out the percentage dissociation of 0.2M '
         r'$\mathrm{CH_3COOH}$ in 0.1M HCl solution',
         ['0.018', '0.36', '18', '36']),
    20: (r'The $\mathrm{p}K_a$ of a weak acid HA is 4.80. The '
         r'$\mathrm{p}K_b$ of weak base BOH is 4.78. The pH of an '
         'aqueous solution of the corresponding salt BA will be :',
         ['9.58', '4.79', '7.01', '9.22']),
    21: ('0.2M solution of HCOOH is 3.2% ionised then find '
         'ionisation constant of acid :-',
         [r'$4.2\times10^{-4}$', r'$4.2\times10^{-5}$',
          r'$2.1\times10^{-4}$', r'$2.1\times10^{-5}$']),
    22: (r'Given that for HA acid, $K_a=10^{-6}$ and for MOH base '
         r'$K_b=10^{-6}$. The pH of 0.1 M MA salt solution will be :-',
         ['5', '7', '9', '2']),
    23: (r'The $K_{sp}$ for $\mathrm{Cr(OH)_3}$ is '
         r'$1.6\times10^{-30}$. The molar solubility of this '
         'compound in water is :-',
         [r'$\sqrt{1.6\times10^{-30}}$',
          r'$\sqrt[4]{1.6\times10^{-30}}$',
          r'$\sqrt[4]{1.6\times10^{-30}/27}$',
          r'$1.6\times10^{-30}/27$']),
    24: (r'An acid HA ionises as $\mathrm{HA\rightleftharpoons H^{+}+A^{-}}$. '
         'The pH of 1.0 M solution is 5. Its dissociation constant would be :-',
         [r'$1\times10^{-10}$', '5', r'$5\times10^{-8}$',
          r'$1\times10^{-5}$']),
    25: (r'The pH of a 0.1 molar solution of the acid HQ is 3. '
         r'The value of the ionization constant, $K_a$ of this acid is :-',
         [r'$1\times10^{-7}$', r'$3\times10^{-7}$',
          r'$1\times10^{-3}$', r'$1\times10^{-5}$']),
    26: (r'What volume of 0.1M $\mathrm{H_2SO_4}$ is needed to completely '
         'neutralize 40 mL of 0.2M NaOH solution–',
         ['10 mL', '40 mL', '20 mL', '80 mL']),
    27: ('If pH value of a solution is 3 and on adding water, it becomes '
         '6, then the dilution is increased by :',
         ['10 times', '100 times', '500 times', '1000 times']),
}
IONIC_III_PAGE16_PRINTED_KEYS = ''.join('ABCD'[n-1] for n in
    (2, 1, 4, 1, 3, 1, 3, 3, 2, 3, 1, 4, 2, 4))
