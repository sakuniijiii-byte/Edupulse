"""Kinetics Exercise II PDF p.13 Q12–19; printed key on p.15.

Q19's four complete, printed potential-energy curves are one choice image each.
The automatic seven fragments duplicate labels and omit parts of the drawings.
"""
KINETICS_II_PAGE13 = {
    12: (r'For the chemical reaction $\mathrm{N_2(g)+3H_2(g)\rightarrow2NH_3(g)}$, '
         'the correct option is :',
         [r'$-\dfrac13\dfrac{d[\mathrm{H_2}]}{dt}=-\dfrac12\dfrac{d[\mathrm{NH_3}]}{dt}$',
          r'$-\dfrac{d[\mathrm{N_2}]}{dt}=2\dfrac{d[\mathrm{NH_3}]}{dt}$',
          r'$-\dfrac{d[\mathrm{N_2}]}{dt}=\dfrac12\dfrac{d[\mathrm{NH_3}]}{dt}$',
          r'$3\dfrac{d[\mathrm{H_2}]}{dt}=2\dfrac{d[\mathrm{NH_3}]}{dt}$']),
    13: (r'A first order reaction has a rate constant of '
         r'$2.303\times10^{-3}\,\mathrm{s^{-1}}$. The time required for 40 g of '
         r'this reactant to reduce to 10 g will be – [Given that $\log_{10}2=0.3010$]',
         ['230.3 s', '301 s', '2000 s', '602 s']),
    14: (r'For a reaction, activation energy $E_a=0$ and the rate constant at 200 K is '
         r'$1.6\times10^6\,\mathrm{s^{-1}}$. The rate constant at 400 K will be – '
         r'[Given: gas constant $R=8.314\,\mathrm{J\,K^{-1}\,mol^{-1}}$]',
         [r'$3.2\times10^4\,\mathrm{s^{-1}}$', r'$1.6\times10^6\,\mathrm{s^{-1}}$',
          r'$1.6\times10^3\,\mathrm{s^{-1}}$', r'$3.2\times10^6\,\mathrm{s^{-1}}$']),
    15: (r'The rate constant for a first order reaction is '
         r'$4.606\times10^{-3}\,\mathrm{s^{-1}}$. The time required to reduce '
         '2.0 g of the reactant to 0.2 g is :',
         ['1000 s', '100 s', '200 s', '500 s']),
    16: ('An increase in the concentration of the reactants of a reaction leads to change in :',
         ['collision frequency', 'activation energy', 'heat of reaction',
          'threshold energy']),
    17: (r'The half-life for a zero order reaction having '
         r'$0.02\,\mathrm M$ initial concentration of reactant is 100 s. The rate '
         r'constant (in $\mathrm{mol\,L^{-1}\,s^{-1}}$) for the reaction is',
         [r'$1.0\times10^{-4}$', r'$2.0\times10^{-4}$',
          r'$2.0\times10^{-3}$', r'$1.0\times10^{-2}$']),
    18: (r'In collision theory of chemical reaction, $Z_{\mathrm{AB}}$ represents',
         [r'the fraction of molecules with energies greater than $E_a$',
          'the collision frequency of reactants, A and B', 'steric factor',
          r'the fraction of molecules with energies equal to $E_a$']),
    19: (r'For a reaction $A\rightarrow B$, enthalpy of reaction is '
         r'$-4.2\,\mathrm{kJ\,mol^{-1}}$ and enthalpy of activation is '
         r'$9.6\,\mathrm{kJ\,mol^{-1}}$. The correct potential energy '
         'profile for the reaction is shown in option.',
         ['', '', '', '']),
}
KINETICS_II_PAGE13_PRINTED_KEYS = 'CDBDAABB'
# Printed (1)–(4), page 13 PDF points; include A/B, PE, and Reaction Progress,
# but not the answer-number markers or neighbouring graph rows.
KINETICS_II_Q19_CHOICE_PANELS = [
    (346, 263, 476, 385),
    (346, 389, 480, 517.5),
    (346, 515, 480, 635),
    (346, 641, 480, 762),
]
