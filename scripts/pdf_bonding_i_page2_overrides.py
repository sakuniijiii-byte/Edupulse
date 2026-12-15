"""Chemical Bonding Exercise I printed PDF p.2 Q1–14, p.9 answer grid.

Only damaged rows need transcription overrides. Q14's printed compound and
C2–C3 bond are an existing crop, which belongs in the stem, not answer A.
"""
BONDING_I_PAGE2 = {
    1: ('Which among the following shows the limitation of Lewis octet rule ?',
        [r'$\mathrm{CH_4}$', 'NO', r'$\mathrm{CO_2}$', r'$\mathrm{NH_4}^{+}$']),
    14: ('In the compound, the bond shown below is formed by the overlapping of :-',
         [r'$sp-sp^2$', r'$sp^3-sp^3$', r'$sp-sp^3$', r'$sp^2-sp^3$']),
}
BONDING_I_PAGE2_PRINTED_KEYS = ''.join('ABCD'[n-1] for n in
    (2, 4, 3, 3, 3, 4, 2, 4, 4, 3, 1, 4, 2, 4))
