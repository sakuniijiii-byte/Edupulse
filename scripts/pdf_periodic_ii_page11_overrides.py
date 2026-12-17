"""Periodic Table Exercise II printed PDF p.11 Q1–10 and p.14 key."""
PERIODIC_II_PAGE11_KEYS = (*'BBAABABCB', 'B,C')  # Q10 printed key is 2,3
PERIODIC_II_PAGE11_STEMS = {
    2: 'Be²⁺ is isoelectronic with which ion?',
    5: 'Ar, K⁺ and Ca²⁺ have the same number of electrons. In what order do their radii increase?',
    6: 'The number of d electrons in Fe²⁺ (Z = 26) differs from the number of which of the following?',
    8: ('Forming O²⁻(g) from O(g) requires an exothermic step, '
         'O(g) + e⁻ → O⁻(g), ΔfH° = −141 kJ mol⁻¹, followed by an endothermic step, '
         'O⁻(g) + e⁻ → O²⁻(g), ΔfH° = +780 kJ mol⁻¹. '
         'Why is gas-phase formation of O²⁻ unfavourable although O²⁻ is isoelectronic with neon?'),
    9: 'What is the order of increasing energy of the listed orbitals in titanium (Z = 22)?',
}
PERIODIC_II_PAGE11_OPTIONS = {
    1: {'A':'H⁻ > H⁺ > H', 'B':'Na⁺ < F⁻ < O²⁻',
        'C':'F⁻ > O²⁻ > Na⁺', 'D':'Al³⁺ > Mg²⁺ > N³⁻'},
    2: {'A':'H⁺', 'B':'Li⁺', 'C':'Na⁺', 'D':'Mg²⁺'},
    3: {'A':'H₂S < H₂Se < H₂Te', 'B':'H₂Se < H₂S < H₂Te',
        'C':'H₂Te < H₂S < H₂Se', 'D':'H₂Se < H₂Te < H₂S'},
    5: {'A':'Ca²⁺ < Ar < K⁺', 'B':'Ca²⁺ < K⁺ < Ar',
        'C':'K⁺ < Ar < Ca²⁺', 'D':'Ar < K⁺ < Ca²⁺'},
    8: {'D':'O⁻ has a comparatively smaller size than the oxygen atom'},
    10: {'A':'Al³⁺ < Mg²⁺ < Na⁺ < F⁻ (increasing ionic size)'},
}
