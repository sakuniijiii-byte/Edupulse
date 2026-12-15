"""Chemical Equilibrium III PDF p.16 Q48–54, diagram panel and p.17 keys."""
from pdf_cross_page_math_overrides import CROSS_PAGE_REVIEWED

EQUILIBRIUM_III_PAGE16 = {
    48: ('A sample of pure $\\mathrm{PCl_5}$ was introduced into an evacuated '
         'vessel at 473 K. After equilibrium was attained, concentration of '
         '$\\mathrm{PCl_5}$ was found to be $0.5\\times10^{-1}$ mol L$^{-1}$. '
         'If value of $K_c$ is $8.0\\times10^{-3}$, what are the concentrations '
         'of $\\mathrm{PCl_3}$ and $\\mathrm{Cl_2}$ at equilibrium\n'
         '$\\mathrm{PCl_5}(g)\\rightleftharpoons\\mathrm{PCl_3}(g)+\\mathrm{Cl_2}(g)$',
         ['0.01 mol L$^{-1}$', '0.02 mol L$^{-1}$',
          '0.03 mol L$^{-1}$', '0.04 mol L$^{-1}$']),
    49: ('Consider the following figure which shows dependence of extent of '
         'reaction on $K_c$.\nPoint out the correct statement(s) for the above diagram.',
         ['If $K_c>10^3$, products predominate over reactants.',
          'If $K_c<10^{-3}$ reactants predominate over products.',
          'If $K_c$ is in the range of $10^{-3}$ to $10^3$, appreciable '
          'concentrations of both reactants and products are present.',
          'All of the above']),
    50: ('In which of the following equilibrium $K_c$ and $K_p$ are not equal ?',
         [r'$2C(s)+\mathrm{O_2}(g)\rightleftharpoons2\mathrm{CO_2}(g)$',
          r'$2\mathrm{NO}(g)\rightleftharpoons\mathrm{N_2}(g)+\mathrm{O_2}(g)$',
          r'$\mathrm{SO_2}(g)+\mathrm{NO_2}(g)\rightleftharpoons\mathrm{SO_3}(g)+\mathrm{NO}(g)$',
          r'$\mathrm{H_2}(g)+\mathrm{I_2}(g)\rightleftharpoons2\mathrm{HI}(g)$']),
    # Q51 was already source-reviewed in the cross-page charge/fraction audit.
    51: CROSS_PAGE_REVIEWED['chemistry-chemical-equilibrium', 3, 51][:2],
    52: ('Match the statements given in Column I and Column II.\n'
         'Column I:\n(A) Liquid $\\rightleftharpoons$ Vapour\n'
         '(B) Solid $\\rightleftharpoons$ Liquid\n'
         '(C) Solute(s) $\\rightleftharpoons$ Solute(solution)\n'
         '(D) Gas(g) $\\rightleftharpoons$ Gas(aq)\n'
         'Column II:\n(P) Melting point is fixed at constant pressure\n'
         '(Q) $\\frac{[\\mathrm{gas(aq)}]}{[\\mathrm{gas(g)}]}$ is constant at a given temperature\n'
         '(R) Vapour pressure constant at given temperature\n'
         '(S) Concentration of solute in a solution is constant at a given temperature',
         ['(A)-(Q), (B)-(R), (C)-(P), (D)-(S)',
          '(A)-(S), (B)-(Q), (C)-(P), (D)-(R)',
          '(A)-(R), (B)-(P), (C)-(S), (D)-(Q)',
          '(A)-(P), (B)-(S), (C)-(Q), (D)-(R)']),
    53: ('$\\mathrm{H_2}(g)+\\mathrm{I_2}(g)\\rightleftharpoons2\\mathrm{HI}(g)$ + heat\n'
         'for above reaction identify correct statements\n'
         '(A) On adding $\\mathrm{H_2}(g)$ in above equilibrium the reaction shifts backwards.\n'
         '(B) On increasing temperature of above equilibrium the reaction shifts backwards.\n'
         '(C) On decreasing pressure of above equilibrium the reaction shifts forward\n'
         '(D) There is no effect of volume change on above equilibrium',
         ['A, B, C', 'B, D', 'B, C', 'C, D']),
    54: ('Identify correct statements regarding chemical equilibrium.\n'
         '(A) The concentrations of the reactants & products do not change with time.\n'
         '(B) Catalyst influences the equilibrium condition.\n'
         '(C) At equilibrium the reaction appears to have stopped but it actually '
         'takes place in both directions with same speed.\n'
         '(D) The measurable properties of the system like temperature, concentration, '
         'colour, density etc. may change with time at equilibrium.\n'
         '(E) Chemical equilibrium may be attained from both sides.',
         ['A, C, E', 'A, C, D', 'A, B, C', 'A, C']),
}
# One complete printed chart (arrow, scale and inherent labels), not four overlapping fragments.
EQUILIBRIUM_III_Q49_CHART = (50, 301, 289, 393)
EQUILIBRIUM_III_PAGE16_PRINTED_KEYS = 'BDACCBA'
