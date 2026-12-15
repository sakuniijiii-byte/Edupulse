"""PDF-checked charges, stoichiometry and fraction baselines in three rows."""

CROSS_PAGE_REVIEWED = {
    ('chemistry-chemical-equilibrium', 3, 51): (
        r'For the reaction $\mathrm{N_2(g)}+\mathrm{O_2(g)}\rightleftharpoons 2\mathrm{NO(g)}$, the equilibrium constant is $K_1$. '
        r'The equilibrium constant is $K_2$ for the reaction $2\mathrm{NO(g)}+\mathrm{O_2(g)}\rightleftharpoons 2\mathrm{NO_2(g)}$. '
        r'What is $K$ for the reaction $\mathrm{NO_2(g)}\rightleftharpoons \frac12\mathrm{N_2(g)}+\mathrm{O_2(g)}$ ?',
        [r'$\frac{1}{2K_1K_2}$', r'$\frac{1}{4K_1K_2}$',
         r'$\left[\frac{1}{K_1K_2}\right]^{1/2}$', r'$\frac{1}{K_1K_2}$'],
        16, 'C',
    ),
    ('chemistry-chemical-bonding', 2, 53): (
        r'In $\mathrm{SiF_6}^{2-}$ and $\mathrm{SiCl_6}^{2-}$ which one is known and why?',
        [r'$\mathrm{SiF_6}^{2-}$ because of small size of F',
         r'$\mathrm{SiF_6}^{2-}$ because of large size of F',
         r'$\mathrm{SiCl_6}^{2-}$ because of small size of Cl',
         r'$\mathrm{SiCl_6}^{2-}$ because of large size of Cl'],
        14, 'A',
    ),
    ('chemistry-redox-reactions', 1, 33): (
        r'The oxidation number of phosphorus in $\mathrm{PH_4^+}$, $\mathrm{PO_2^{3-}}$, $\mathrm{PO_4^{3-}}$ and $\mathrm{PO_3^{3-}}$ are respectively :–',
        ['–3, +1, +3, +5', '–3, +3, +5, +1', '+3, –3, +5, +1', '–3, +1, +5, +3'],
        3, 'D',
    ),
}
