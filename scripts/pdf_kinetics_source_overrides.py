"""Source-PDF comparison of rate-law candidates in Chemical Kinetics.

Printed Exercise I p.5 Q36, II p.13 Q12 and III pp.16/18 Q1–4/Q20.
The PDF's fraction numerators/denominators are scattered by text extraction.
Preserve its signs, units, reactions and printed answer keys (including wrong
choices); split long equations at an equality so they fit mobile Practice.
"""

KINETICS_REVIEWED = {
    (1, 36): (
        'The rate law of the reaction $A+2B\\rightarrow\\mathrm{product}$ is given by '
        '$\\dfrac{d[P]}{dt}=K[A]^2[B]$. If A is taken in large excess, '
        'the order of the reaction will be –',
        ['Zero', '1', '2', '3'], 'B', 5),
    (2, 12): (
        'For the chemical reaction $\\mathrm{N_2(g)+3H_2(g)\\rightarrow2NH_3(g)}$, '
        'the correct option is :',
        [r'$-\dfrac{1}{3}\dfrac{d[\mathrm{H_2}]}{dt}$ = '
         r'$-\dfrac{1}{2}\dfrac{d[\mathrm{NH_3}]}{dt}$',
         r'$-\dfrac{d[\mathrm{N_2}]}{dt}$ = '
         r'$2\dfrac{d[\mathrm{NH_3}]}{dt}$',
         r'$-\dfrac{d[\mathrm{N_2}]}{dt}$ = '
         r'$\dfrac{1}{2}\dfrac{d[\mathrm{NH_3}]}{dt}$',
         r'$3\dfrac{d[\mathrm{H_2}]}{dt}$ = '
         r'$2\dfrac{d[\mathrm{NH_3}]}{dt}$'], 'C', 13),
    (3, 1): (
        'For the reaction $\\mathrm{N_2+3H_2\\rightarrow2NH_3}$, if '
        '$\\dfrac{d[\\mathrm{NH_3}]}{dt}=2\\times10^{-4}\\,\\mathrm{mol\\,L^{-1}\\,s^{-1}}$, '
        'the value of $-\\dfrac{d[\\mathrm{H_2}]}{dt}$ would be :-',
        [r'$1\times10^{-4}\,\mathrm{mol\,L^{-1}\,s^{-1}}$',
         r'$3\times10^{-4}\,\mathrm{mol\,L^{-1}\,s^{-1}}$',
         r'$4\times10^{-4}\,\mathrm{mol\,L^{-1}\,s^{-1}}$',
         r'$6\times10^{-4}\,\mathrm{mol\,L^{-1}\,s^{-1}}$'], 'B', 16),
    (3, 2): (
        'In the reaction $\\mathrm{BrO_3^-}(aq)+5\\mathrm{Br}^-(aq)+6\\mathrm{H}^+'
        r'\rightarrow3\mathrm{Br_2}(\ell)+3\mathrm{H_2O}(l)$, '
        'the rate of appearance of bromine ($\\mathrm{Br_2}$) is related to '
        'rate of disappearance of bromide ions as following :-',
        [r'$\dfrac{d[\mathrm{Br_2}]}{dt}$ = '
         r'$\dfrac{3}{5}\dfrac{d[\mathrm{Br}^-]}{dt}$',
         r'$\dfrac{d[\mathrm{Br_2}]}{dt}$ = '
         r'$-\dfrac{3}{5}\dfrac{d[\mathrm{Br}^-]}{dt}$',
         r'$\dfrac{d[\mathrm{Br_2}]}{dt}$ = '
         r'$-\dfrac{5}{3}\dfrac{d[\mathrm{Br}^-]}{dt}$',
         r'$\dfrac{d[\mathrm{Br_2}]}{dt}$ = '
         r'$\dfrac{5}{3}\dfrac{d[\mathrm{Br}^-]}{dt}$'], 'B', 16),
    (3, 3): (
        'For the reaction $\\mathrm{N_2O_5}(g)\\rightarrow2\\mathrm{NO_2}(g)'
        '+\\dfrac12\\mathrm{O_2}(g)$, the value of rate of disappearance '
        'of $\\mathrm{N_2O_5}$ is given as '
        '$6.25\\times10^{-3}\\,\\mathrm{mol\\,L^{-1}\\,s^{-1}}$. '
        'The rate of formation of $\\mathrm{NO_2}$ and $\\mathrm{O_2}$ '
        'is given respectively as:-',
        [r'$1.25\times10^{-2}\,\mathrm{mol\,L^{-1}\,s^{-1}}$ and '
         r'$6.25\times10^{-3}\,\mathrm{mol\,L^{-1}\,s^{-1}}$',
         r'$6.25\times10^{-3}\,\mathrm{mol\,L^{-1}\,s^{-1}}$ and '
         r'$6.25\times10^{-3}\,\mathrm{mol\,L^{-1}\,s^{-1}}$',
         r'$1.25\times10^{-2}\,\mathrm{mol\,L^{-1}\,s^{-1}}$ and '
         r'$3.125\times10^{-3}\,\mathrm{mol\,L^{-1}\,s^{-1}}$',
         r'$6.25\times10^{-3}\,\mathrm{mol\,L^{-1}\,s^{-1}}$ and '
         r'$3.125\times10^{-3}\,\mathrm{mol\,L^{-1}\,s^{-1}}$'], 'C', 16),
    (3, 4): (
        'For the elementary reaction $A+2B\\rightarrow\\mathrm{Product}$, '
        'the differential rate equation is :-',
        [r'$-\dfrac12\dfrac{d[A]}{dt}$ = $-\dfrac{d[B]}{dt}$ = $k[A][B]^2$',
         r'$-\dfrac12\dfrac{d[A]}{dt}$ = $\dfrac{d[B]}{dt}$ = $k[A][B]^2$',
         r'$-\dfrac{d[A]}{dt}$ = $-\dfrac12\dfrac{d[B]}{dt}$ = $k[A][B]^2$',
         r'$\dfrac{dA}{dt}$ = $\dfrac12\dfrac{d[B]}{dt}$ = $k[A][B]^2$'], 'C', 16),
    (3, 20): (
        'Arrhenius equation may be written as :–',
        [r'$\dfrac{d}{dT}(\ln k)$ = $-\dfrac{E_a}{RT}$',
         r'$\dfrac{d}{dT}(\ln k)$ = $-\dfrac{E_a}{RT^2}$',
         r'$\dfrac{d}{dT}(\ln k)$ = $+\dfrac{E_a}{RT^2}$',
         r'$\dfrac{d}{dT}(\ln k)$ = $\dfrac{E_a}{RT}$'], 'C', 18),
}
