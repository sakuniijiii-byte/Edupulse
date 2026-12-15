"""Printed Chemical Equilibrium Exercise I PDF p.3, Q11–21.

Only the seven rows with incorrect charge, fraction or reaction layouts are
transcribed here; the other four are guarded by the printed-page key test.
"""

EQUILIBRIUM_I_PAGE3 = {
    12: (
        r'At 1000 K, the value of $K_p$ for the reaction: $A(g)+2B(g)\rightleftharpoons3C(g)+D(g)$ is 0.05 atm. The value of $K_c$ in terms of R would be :-',
        ['20000 R', '0.02 R', r'$5\times10^{-5}$ R', r'$5\times10^{-5}\times R^{-1}$']),
    11: (
        r'In this reaction $\mathrm{Ag^+}+2\mathrm{NH_3}\rightleftharpoons\mathrm{Ag(NH_3)_2^+}$ at 298K molar concentration of $\mathrm{Ag^+}$, $\mathrm{Ag(NH_3)_2^+}$ and $\mathrm{NH_3}$ is $10^{-1}$, $10^{-1}$, and $10^3$. The value of $K_c$ at 298K for this equilibrium :-',
        [r'$10^{-6}$', r'$10^6$', r'$2\times10^{-3}$', r'$2\times10^6$']),
    14: (
        r'For which reaction is $K_p=K_c$ :-',
        [r'$2\mathrm{NOCl(g)}\rightleftharpoons2\mathrm{NO(g)}+\mathrm{Cl_2(g)}$',
         r'$\mathrm{N_2(g)}+3\mathrm{H_2(g)}\rightleftharpoons2\mathrm{NH_3(g)}$',
         r'$\mathrm{H_2(g)}+\mathrm{Cl_2(g)}\rightleftharpoons2\mathrm{HCl(g)}$',
         r'$2\mathrm{SO_2(g)}+\mathrm{O_2(g)}\rightleftharpoons2\mathrm{SO_3(g)}$']),
    15: (
        r'For the reaction $\mathrm{CuSO_4\cdot5H_2O(s)}\rightleftharpoons\mathrm{CuSO_4\cdot3H_2O(s)}+2\mathrm{H_2O(g)}$. Which one is correct representation :–',
        [r'$K_p=p_{\mathrm{H_2O}}^2$', r'$K_c=[\mathrm{H_2O}]^2$',
         r'$K_p=K_c(RT)^2$', 'All of these']),
    17: (
        r'For which reaction at 298 K, the value $\frac{K_p}{K_c}$ is maximum and minimum respectively:- '
        r'(a) $\mathrm{N_2O_4}\rightleftharpoons2\mathrm{NO_2}$; '
        r'(b) $2\mathrm{SO_2}+\mathrm{O_2}\rightleftharpoons2\mathrm{SO_3}$; '
        r'(c) $X+Y\rightleftharpoons4Z$; '
        r'(d) $A+3B\rightleftharpoons7C$',
        ['d, c', 'd, b', 'c, b', 'd, a']),
    18: (
        r'Consider the two gaseous equilibrium involving $\mathrm{SO_2}$ and the corresponding equilibrium constants at 299 K. '
        r'$\mathrm{SO_2(g)}+\frac12\mathrm{O_2(g)}\rightleftharpoons\mathrm{SO_3(g)};\ K_1$. '
        r'$4\mathrm{SO_3(g)}\rightleftharpoons4\mathrm{SO_2(g)}+2\mathrm{O_2(g)};\ K_2$. '
        r'The value of the equilibrium constants are related by :-',
        [r'$K_2=\frac{1}{(K_1)^4}$', r'$K_2=K_1^4$',
         r'$K_2=\left(\frac{1}{K_1}\right)^{1/4}$', r'$K_2=\frac{1}{K_1}$']),
    20: (
        'Which Oxide of Nitrogen is most stable :-',
        [r'$2\mathrm{NO_2(g)}\rightleftharpoons\mathrm{N_2(g)}+2\mathrm{O_2(g)}$; $K=6.7\times10^{16}\ \mathrm{mol\,L^{-1}}$',
         r'$2\mathrm{NO(g)}\rightleftharpoons\mathrm{N_2(g)}+\mathrm{O_2(g)}$; $K=2.2\times10^{30}$',
         r'$2\mathrm{N_2O_5(g)}\rightleftharpoons2\mathrm{N_2(g)}+5\mathrm{O_2(g)}$; $K=1.2\times10^{34}\ \mathrm{mol^5\,L^{-5}}$',
         r'$2\mathrm{N_2O(g)}\rightleftharpoons2\mathrm{N_2(g)}+\mathrm{O_2(g)}$; $K=3.5\times10^{33}\ \mathrm{mol\,L^{-1}}$']),
}
EQUILIBRIUM_I_PAGE3_PRINTED_KEYS = 'ADDCDBB ADAC'.replace(' ', '')
