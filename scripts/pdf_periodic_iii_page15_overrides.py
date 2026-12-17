"""Periodic Table Exercise III PDF p.15 Q1–10 and p.18 grid."""
PERIODIC_III_PAGE15_KEYS = 'ABBCCCDCCD'
PERIODIC_III_PAGE15_STEMS = {
    1: ('Which (atomic number, group number, period number) matches are correct? '
        '(A) (46, 10, 6); (B) (58, 3, 6); (C) (56, 2, 6); (D) (42, 6, 5).'),
    5: ('A, B and C have atomic numbers Z₁, Z₂ and Z₃. If Z₃ − Z₁ = 2, '
        'Z₂ = (Z₁ + Z₃)/2, and C has configuration [Ar] 3d²4s², '
        'what is the order of their ionic radii?'),
    6: ('M(g) → M⁺(g) + e⁻, ΔH = 100 eV; '
        'M(g) → M²⁺(g) + 2e⁻, ΔH = 250 eV. Which statement is incorrect?'),
    8: 'Which diagram correctly describes the electron affinity of the halogens?',
    10: 'Which is the weakest base among NaOH, Ca(OH)₂, KOH and Zn(OH)₂?',
}
PERIODIC_III_PAGE15_OPTIONS = {
    3: {'C':'IE₁ of N is greater than that of O, while IE₂ of O is greater than that of N'},
    5: {'A':'A²⁺ < B³⁺ < C⁴⁺', 'B':'A²⁺ = B³⁺ = C⁴⁺',
        'C':'A²⁺ > B³⁺ > C⁴⁺', 'D':'B³⁺ < A²⁺ = C⁴⁺'},
    6: {'A':'IE₁ of M(g) is 100 eV', 'B':'IE₂ of M(g) is 150 eV',
        'C':'IE₂ of M(g) is 250 eV', 'D':'None'},
    7: {'B':'Its oxide may have the formula A₂O₃'},
    10: {'C':'Ca(OH)₂', 'D':'Zn(OH)₂'},
}
