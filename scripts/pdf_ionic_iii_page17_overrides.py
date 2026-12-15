"""Ionic Equilibrium Exercise III PDF p.17 Q28–39; p.19 answer grid."""
IONIC_III_PAGE17 = {
    28: ('Which one of the following compounds is not a protonic acid :-',
         [r'$\mathrm{B(OH)_3}$', r'$\mathrm{PO(OH)_3}$',
          r'$\mathrm{SO(OH)_2}$', r'$\mathrm{SO_2(OH)_2}$']),
    29: ('Which one of the following is NOT a buffer solution:-',
         [r'0.8M $\mathrm{H_2S}$ + 0.8M $\mathrm{KHS}$',
          r'2M $\mathrm{C_6H_5NH_2}$ + 2M $\mathrm{C_6H_5N^{+}H_3Br}$',
          r'3M $\mathrm{H_2CO_3}$ + 3M $\mathrm{KHCO_3}$',
          r'0.05M $\mathrm{KClO_4}$ + 0.05M $\mathrm{HClO_4}$']),
    30: ('The rapid change of pH near the end point of an acid–base '
         'titration is the basis of indicator detection. pH of the solution '
         'is related to ratio of the concentrations of the conjugate acid '
         '(HIn) and base $\mathrm{In}^{-}$ forms of the indicator by the expression:-',
         [r'$\log\frac{[\mathrm{HIn}]}{[\mathrm{In}^{-}]}=\mathrm{p}K_{\mathrm{In}}-\mathrm{pH}$',
          r'$\log\frac{[\mathrm{HIn}]}{[\mathrm{In}^{-}]}=\mathrm{pH}-\mathrm{p}K_{\mathrm{In}}$',
          r'$\log\frac{[\mathrm{In}^{-}]}{[\mathrm{HIn}]}=\mathrm{pH}+\mathrm{p}K_{\mathrm{In}}$',
          r'$\log\frac{[\mathrm{In}^{-}]}{[\mathrm{HIn}]}=\mathrm{p}K_{\mathrm{In}}-\mathrm{pH}$']),
    31: (r'Concentrations of $\mathrm{NH_4Cl}$ and $\mathrm{NH_4OH}$ in a '
         r'buffer solution are in the ratio 1 : 10. If $K_b$ for '
         r'$\mathrm{NH_4OH}$ is $10^{-10}$, then pH of the buffer is :–',
         ['4', '5', '9', '11']),
    32: ('When HF is dissolved in formic acid, the equilibrium established is :– '
         r'$\mathrm{HF+HCOOH\rightleftharpoons F^{-}+HCOOH_2^{+}}$ '
         'the pair of species acting as [acid, conjugate acid] and '
         '[Base, conjugate base] respectively are :–',
         [r'($\mathrm{HF,HCOOH}$) and ($\mathrm{HCOOH_2^{+},F^{-}}$)',
          r'($\mathrm{HF,HCOOH_2^{+}}$) and ($\mathrm{HCOOH,F^{-}}$)',
          r'($\mathrm{HCOOH_2^{+},HF}$) and ($\mathrm{F^{-},HCOOH}$)',
          r'($\mathrm{HF,F^{-}}$) and ($\mathrm{HCOOH_2^{+},HCOOH}$)']),
    33: (r'In a mixture of equimolar solutions of $\mathrm{NaHCO_3}$ '
         'and NaOH, the species present in solution shall be:–',
         [r'$\mathrm{Na_2CO_3}$', r'$\mathrm{NaHCO_3+NaOH}$',
          'NaOH', r'$\mathrm{NaHCO_3+Na_2CO_3}$']),
    34: (r'An aqueous solution contains $[\mathrm{H}^{+}]=10^{-4}$. '
         'If it is diluted by mixing equal volume of water then the '
         r'concentration of $\mathrm{OH}^{-}$ in '
         r'$\mathrm{mol\,dm^{-3}}$ will be :–',
         [r'$0.5\times10^{-10}$', r'$2\times10^{-10}$',
          r'$10^{-6}$', r'$10^{-8}$']),
    35: ('Which of the following is right for diprotic acid :',
         [r'$K_{a_2}>K_{a_1}$', r'$K_{a_1}>K_{a_2}$',
          r'$K_{a_2}>\frac{1}{K_{a_1}}$', r'$K_{a_2}=K_{a_1}$']),
    36: (r'The first and second dissociation constants of an acid '
         r'$\mathrm{H_2A}$ are $1.0\times10^{-5}$ and $5.0\times10^{-10}$ '
         'respectively. The overall dissociation constant of the acid will be:-',
         [r'$5.0\times10^{15}$', r'$5.0\times10^{-15}$',
          r'$0.2\times10^{5}$', r'$5.0\times10^{-5}$']),
    37: (r'50 mL solution of 0.1M $\mathrm{CH_3COOH}$ '
         r'($\mathrm{p}K_a=4.73$) is titrated with 0.1M NaOH solution, '
         r'pH of solution when half of $\mathrm{CH_3COOH}$ is neutralized',
         ['4.53', '4.63', '4.73', '4.83']),
    38: (r'The pH of an aqueous solution of a $1\times10^{-7}$ M '
         'solution of HCl will be :-',
         ['7', 'slightly less than 7', 'slightly greater than 7', '1']),
    39: (r'What will be the concentration of $\mathrm{H}^{\oplus}$ ions '
         'in a solution containing 0.1M acetic acid and 0.1M sodium '
         r'acetate if dissociation constant of acetic acid is $1.8\times10^{-5}$ :-',
         [r'$1.8\times10^{-7}$', r'$1.8\times10^{-5}$',
          r'$1.8\times10^{-2}$', r'$1.8\times10^{-3}$']),
}
IONIC_III_PAGE17_PRINTED_KEYS = ''.join('ABCD'[n-1] for n in
    (1, 4, 1, 2, 2, 1, 2, 2, 2, 3, 2, 2))
