"""Ionic Equilibrium Exercise III PDF p.19 Q52–55 and same-page answer grid."""
MATCH_52 = [
    '(A) → (s); (B) → (p); (C) → (q); (D) → (r)',
    '(A) → (p); (B) → (q); (C) → (r); (D) → (s)',
    '(A) → (q); (B) → (p); (C) → (r); (D) → (s)',
    '(A) → (r); (B) → (s); (C) → (p); (D) → (q)',
]
MATCH_53 = [
    '(A) → (p); (B) → (q); (C) → (r); (D) → (s)',
    '(A) → (s); (B) → (p); (C) → (q); (D) → (r)',
    '(A) → (s); (B) → (r); (C) → (q); (D) → (p)',
    '(A) → (p); (B) → (s); (C) → (r); (D) → (q)',
]
ASSERTION_OPTIONS = [
    '(A) is correct but (R) is not correct',
    'Both (A) and (R) are correct and (R) is correct explanation of (A)',
    'Both (A) and (R) are correct but (R) is not correct explanation of (A)',
    '(A) is not correct but (R) is correct',
]
# The PDF extraction pipeline normalizes literal arrows to TeX in options.
# Keep the reviewed source representation identical to its published output.
MATCH_52 = [choice.replace('→', r'$\rightarrow$') for choice in MATCH_52]
MATCH_53 = [choice.replace('→', r'$\rightarrow$') for choice in MATCH_53]
IONIC_III_PAGE19 = {
    52: ('Match the Column-I with Column-II\n'
         'Column-I:\n'
         r'(A) $\mathrm{HCOO}^{-}+\mathrm{H_2O}\rightleftharpoons$ '
         r'$\mathrm{HCOOH}+\mathrm{OH}^{-}$' '\n'
         r'(B) $\mathrm{NH_4}^{+}+\mathrm{H_2O}\rightleftharpoons$ '
         r'$\mathrm{NH_4OH}+\mathrm{H}^{+}$' '\n'
         r'(C) $\mathrm{CH_3COO}^{-}+\mathrm{NH_4}^{+}+\mathrm{H_2O}'
         r'\rightleftharpoons$ $\mathrm{CH_3COOH}+\mathrm{NH_4OH}$' '\n'
         r'(D) $\mathrm{Na}^{+}+\mathrm{Cl}^{-}+\mathrm{H_2O}'
         r'\rightleftharpoons$ $\mathrm{Na}^{+}+\mathrm{OH}^{-}'
         r'+\mathrm{H}^{+}+\mathrm{Cl}^{-}$.' '\n'
         'Column-II:\n'
         r'(p) $k_h=\frac{k_w}{k_b}$' '\n'
         r'(q) $k_h=\frac{k_w}{k_a\times k_b}$' '\n'
         '(r) No hydrolysis\n'
         r'(s) $k_h=\frac{k_w}{k_a}$',
         MATCH_52),
    53: ('Match the Column-I with Column-II\n'
         'Column-I (Salt):\n'
         r'(A) $\mathrm{K_2S}$' '\n'
         '(B) NaCl\n'
         r'(C) $\mathrm{NH_4Cl}$' '\n'
         '(D) AgCN\n'
         r'Column-II (pH at $25^\circ\mathrm C$):' '\n'
         '(p) pH = 7\n(q) pH < 7\n'
         r'(r) pH may be less than 7 or more than 7 depending on $K_a$ and $K_b$' '\n'
         '(s) pH > 7',
         MATCH_53),
    54: ('Given below are two statements; one is labelled as Assertion (A) '
         'and the other is labelled as Reason(R). '
         r'Assertion : pH of $\mathrm{CH_3COONa}$ solution in water is '
         r'less than 7 at 25°C. Reason : $\mathrm{CH_3COOH}$ is a weak acid.',
         ASSERTION_OPTIONS),
    55: ('Given below are two statements; one is labelled as Assertion (A) '
         'and the other is labelled as Reason(R). '
         'Assertion : Addition of ammonium ions to ammonium hydroxide '
         r'solution result in decreasing the concentration of $\mathrm{OH}^{-}$ ions. '
         'Reason : Due to odd ion effect, the equilibrium moves in the '
         'direction of undissociated ammonium hydroxide.',
         ASSERTION_OPTIONS),
}
IONIC_III_PAGE19_PRINTED_KEYS = 'ABDA'
