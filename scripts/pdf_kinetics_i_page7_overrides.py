"""Chemical Kinetics Exercise I PDF p.7 Q58–68; printed key on p.11.

Q65's three graph options are separately cropped from printed (1), (2), (3).
The printed (4) is text only. Q61's existing labelled graph belongs to the stem.
"""
KINETICS_I_PAGE7 = {
    58: (r'The half life period for catalytic decomposition of $\mathrm{AB}_3$ at '
         '50 mm is found to be 4 hrs and at 100 mm it is 2 hrs. The order of reaction is –',
         ['3', '1', '2', '0']),
    59: (r'The rate constant for a reaction is $10.8\times10^{-5}\,\mathrm{mol\,L^{-1}\,s^{-1}}$. '
         'The reaction obeys –',
         ['First order', 'Zero order', 'Second order', 'All are wrong']),
    60: ("A substance 'A' decomposes in solution following the first order kinetics. "
         'Flask I contains 1 L of 1 M solution of A and flask II contains 100 ml of '
         '0.6 M solution. After 8 hr the concentration of A in flask I becomes 0.25 M. '
         'What will be the time for concentration of A in flask II to become 0.3 M?',
         ['0.4 hr.', '2.4 hr.', '4.0 hr.', 'Unpredictable as rate constant is not given']),
    61: (r'A graph between $t_{1/2}$ and concentration for $n^{\mathrm{th}}$ order reaction '
         'is a straight line. Reaction of this nature is completed 50% in 10 minutes '
         r'when concentration is $2\,\mathrm{mol\,L^{-1}}$. This is decomposed 50% in '
         r'$t$ minutes at $4\,\mathrm{mol\,L^{-1}}$; $n$ and $t$ are respectively',
         ['0, 20 min.', '1, 10 min.', '1, 20 min.', '0, 5 min.']),
    62: ('In the case of first order reaction, the ratio of time required for 99.9% '
         'completion to 50% completion is :–',
         ['2', '5', '10', 'None']),
    63: (r"From different sets of data of $t_{1/2}$ at different initial concentrations "
         r"say 'a' for a given reaction, the $[t_{1/2}\times a]$ is found to be constant. "
         'The order of reaction is :–',
         ['0', '1', '2', '3']),
    64: (r'Which of the following statement is not correct for the reaction whose rate is '
         r'$r=k$ (rate constant)?',
         ['rate of reaction is independent of concentration of reactant',
          r'$t_{1/2}$ of reaction does not depend upon concentration of reactant',
          'rate constant is independent of concentration of reactant',
          'this is zero order reaction']),
    65: ('Which of the following curves represents a 1st order reaction :–',
         ['', '', '', '1 & 3 both']),
    66: ('The following data were obtained at a certain temperature for the decomposition '
         'of ammonia: '
         r'$\begin{array}{c|ccc}p\ (\mathrm{mm})&50&100&200\\'
         r't_{1/2}&3.64&1.82&0.91\end{array}$ '
         'The order of the reaction is :–',
         ['0', '1', '2', '3']),
    67: (r'A reaction is found to have the rate constant $x\,\mathrm{s^{-1}}$; by what '
         'factor is the rate increased if initial concentration of reactant is tripled?',
         ['3', '9', 'x', 'Remains same']),
    68: ('Which is incorrect :–',
         ['Half life of a first order reaction is independent of initial concentration',
          'Rate of reaction is constant for first order reaction',
          r'Unit of $K$ for second order reaction is $\mathrm{mol^{-1}\,L\,s^{-1}}$',
          'Half life of zero order is proportional to initial concentration']),
}
KINETICS_I_PAGE7_PRINTED_KEYS = 'CBCBCCBDCAB'
# In PDF coordinates (zero-based page index 6); exclude the (1)/(2)/(3) markers.
KINETICS_I_Q65_CHOICE_PANELS = [
    (348.5, 259, 421, 313),  # (1) decreasing log(a-x) vs t
    (463, 259, 535, 314),    # (2) rising log(a-x) vs 1/t
    (349, 314, 405, 364),    # (3) constant t_1/2 vs a
]
