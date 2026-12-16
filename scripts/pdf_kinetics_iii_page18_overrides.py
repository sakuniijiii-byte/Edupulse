"""Kinetics Exercise III printed p.18 Q19–27, printed key grid on p.20.

Q20's already source-checked formulae are shared from
pdf_kinetics_source_overrides.py; Q21's four entire printed energy profiles
replace four curve-only fragments, preserving the printed A/B/C/D ordering.
"""
from pdf_kinetics_source_overrides import KINETICS_REVIEWED

KINETICS_III_PAGE18 = {
    19: (r'For a first order reaction, $(A)\rightarrow\mathrm{products}$, the '
         r'concentration of A changes from $0.1\,\mathrm M$ to $0.025\,\mathrm M$ '
         r'in 40 min. The rate of reaction when the concentration of A is '
         r'$0.01\,\mathrm M$ is :-',
         [r'$1.73\times10^{-4}\,\mathrm{M/min}$', r'$1.73\times10^{-5}\,\mathrm{M/min}$',
          r'$3.47\times10^{-4}\,\mathrm{M/min}$', r'$3.47\times10^{-5}\,\mathrm{M/min}$']),
    20: KINETICS_REVIEWED[3, 20][:2],
    21: ('An endothermic reaction with high activation energy for the forward '
         'reaction is given by the diagram :', ['', '', '', '']),
    22: (r'The rate of a reaction doubles when its temperature changes from 300 K '
         r'to 310 K. Activation energy of such a reaction will be '
         r'(R = $8.314\,\mathrm{J\,K^{-1}\,mol^{-1}}$ and $\log 2=0.301$)',
         [r'$53.6\,\mathrm{kJ\,mol^{-1}}$', r'$48.6\,\mathrm{kJ\,mol^{-1}}$',
          r'$58.5\,\mathrm{kJ\,mol^{-1}}$', r'$60.5\,\mathrm{kJ\,mol^{-1}}$']),
    23: (r'The rate constants $k_1$ and $k_2$ for two different reactions are '
         r'$10^{16}e^{-2000/T}$ and $10^{15}e^{-1000/T}$, respectively. '
         r'The temperature at which $k_1=k_2$ is',
         [r'$\dfrac{2000}{2.303}\,\mathrm K$', r'$2000\,\mathrm K$',
          r'$\dfrac{1000}{2.303}\,\mathrm K$', r'$1000\,\mathrm K$']),
    24: (r'The bromination of acetone that occurs in acid solution is represented '
         r'by this equation $\mathrm{CH_3COCH_3}(aq)+\mathrm{Br_2}(aq)'
         r'\rightarrow\mathrm{CH_3COCH_2Br}(aq)+\mathrm H^+(aq)+\mathrm{Br}^-(aq)$. '
         'The kinetic data were obtained for given reaction at different concentrations.\n'
         r'$\begin{array}{c|c|c|c}'
         r'[\mathrm{CH_3COCH_3}]&[\mathrm{Br_2}]&[\mathrm H^+]&'
         r'\substack{\text{ROD of }\mathrm{Br_2}\\(\mathrm{M\,s^{-1}})}\\'
         r'0.30&0.05&0.05&6\times10^{-5}\\'
         r'0.30&0.10&0.05&6\times10^{-5}\\'
         r'0.30&0.10&0.10&1.2\times10^{-4}\\'
         r'0.40&0.05&0.20&3\times10^{-4}'
         r'\end{array}$' '\n'
         'Based on these data, the rate equation is :',
         [r'$\mathrm{Rate}=k[CH_3COCH_3][Br_2]$',
          r'$\mathrm{Rate}=k[CH_3COCH_3][Br_2][H^+]^2$',
          r'$\mathrm{Rate}=k[CH_3COCH_3][Br_2][H^+]$',
          r'$\mathrm{Rate}=k[CH_3COCH_3][H^+]$']),
    25: (r'Rate of a reaction can be expressed as $r=PZ_{\mathrm{AB}}e^{-E_a/RT}$. '
         'In the above expression which term is called steric factor and '
         'collision frequency of reaction A & B.',
         [r'$Z_{\mathrm{AB}}$ and $e^{-E_a/RT}$',
          r'$P$ and $Z_{\mathrm{AB}}$',
          r'$Z_{\mathrm{AB}}$ and $e^{-E_a/RT}$',
          r'$P$ and $e^{-E_a/RT}$']),
    26: (r'For $A(g)\rightarrow B(g)+C(g)$ reaction the differential rate law '
         r'expression is given as $r=-\dfrac{d[A]}{dt}=k[A]$. Initially the '
         r'pressure is 100 mm of Hg & after 10 minutes, total pressure is '
         r'120 mm of Hg. Hence rate constant ($\mathrm{min^{-1}}$) is',
         [r'$k=\dfrac{2.303}{10}\log\dfrac{120}{100}$',
          r'$k=\dfrac{2.303}{10}\log\dfrac{100}{20}$',
          r'$k=\dfrac{2.303}{10}\log\dfrac{100}{80}$',
          r'$k=\dfrac{2.303}{10}\log\dfrac{100}{120}$']),
    27: (r'The rate constant for 1st order reaction is $69.3\,\mathrm{s^{-1}}$. '
         r'How much time will it take to reduce the initial concentration of '
         r'the reactant to its $\dfrac{1}{16}$th value?',
         ['0.04 sec', '0.02 sec', '0.06 sec', '0.05 sec']),
}
KINETICS_III_PAGE18_PRINTED_KEYS = 'CCCACDBCA'
# PDF coordinates, in printed (1)–(4) order. Each crop contains the COMPLETE
# curve, both endpoint arrows and Potential energy / Reaction coordinate axes.
KINETICS_III_Q21_CHOICE_PANELS = [
    (87, 326, 182, 407), (196, 326, 292, 407),
    (87, 411, 180, 492), (196, 411, 292, 492),
]
