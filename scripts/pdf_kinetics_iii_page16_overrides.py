"""Chemical Kinetics Exercise III printed p.16 Q5–7, p.20 answer grid.

Q1–4 were already transcribed in pdf_kinetics_source_overrides.py. Q6's
existing figure is the complete printed data table, not an answer choice.
"""
KINETICS_III_PAGE16 = {
    5: (r'For the reaction $A\rightarrow B$ rate increases 5.19 times if the '
        'concentration of reactant A is tripled. The order of the reaction.',
        ['–1', '1.5', '1', '2']),
    6: (r'For the non-stoichiometric reaction $2A+B\rightarrow C+D$, the following '
        'kinetic data were obtained in three different experiments, measured at 298 K.',
        [r'$\mathrm{rate}=k[A][B]^2$', r'$\mathrm{rate}=k[A]$',
         r'$\mathrm{rate}=k[A][B]$', r'$\mathrm{rate}=k[A]^2[B]$']),
    7: (r'The following mechanism has been proposed for the reaction of NO with '
        r'$\mathrm{Br_2}$ to form NOBr : '
        r'$\mathrm{NO}(g)+\mathrm{Br_2}(g)\rightleftharpoons\mathrm{NOBr_2}(g)$ '
        r'$\mathrm{NOBr_2}(g)+\mathrm{NO}(g)\rightarrow2\mathrm{NOBr}(g)$. '
        'If the second step is the rate determining step, the order of the reaction '
        'with respect to NO(g) is :',
        ['2', '1', '0', '3']),
}
KINETICS_III_PAGE16_PRINTED_KEYS = 'BBCCBBA'
