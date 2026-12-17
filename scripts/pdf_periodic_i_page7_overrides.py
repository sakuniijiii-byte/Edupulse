"""Periodic Table Exercise I PDF p.7 Q71–81, printed p.10 answers."""
PERIODIC_I_PAGE7_KEYS = 'CCBBADBCBBC'
PERIODIC_I_PAGE7_STEMS = {
    72: ('For successive ionisations A(g) → A⁺(g) + e⁻ (IE A₁), '
         'A⁺(g) → A²⁺(g) + e⁻ (IE A₂), and '
         'A²⁺(g) → A³⁺(g) + e⁻ (IE A₃), which order is correct?'),
    73: ('If IE₁, IE₂ and IE₃ are 10, 15 and 45 eV respectively, '
         'what is the most stable oxidation state?'),
    77: ('Which statements are correct? (i) IP does not depend on electron–electron repulsion. '
         '(ii) IP is affected by attraction of electrons to the nucleus. '
         '(iii) For multi-electron species, Z_eff is always less than nuclear charge. '
         '(iv) Shielding is generally much more effective when inner-shell orbitals are partially filled.'),
    79: 'Why is the ionisation potential of oxygen less than that of nitrogen?',
    80: 'In the process Cl(g) + e⁻ → Cl⁻(g), what is the sign of ΔH?',
}
PERIODIC_I_PAGE7_OPTIONS = {
    72: {'A':'A₁ > A₂ > A₃', 'B':'A₁ = A₂ = A₃',
         'C':'A₁ < A₂ < A₃', 'D':'A₃ = A₂ < A₁'},
    74: {'A':'Cl⁻ > Cl > Cl⁺', 'B':'Cl⁺ > Cl > Cl⁻',
         'C':'Cl > Cl⁺ > Cl⁻', 'D':'Cl⁻ > Cl⁺ > Cl'},
    75: {'A':'The equation of the second IP is X(g) → X²⁺(g) + 2e⁻'},
    78: {'A':'B has less Z_eff than Be',
         'C':'The 2p electron of B is more shielded by the inner core than the 2s electrons of Be'},
    79: {'A':'Electronegativity of oxygen is greater than that of nitrogen',
         'B':'Removing the fourth 2p electron from oxygen is easier due to increased electron–electron repulsion',
         'C':'Z_eff of nitrogen is greater',
         'D':'Oxygen has a more stable electronic configuration'},
    81: {'A':'O → O²⁻', 'B':'Mg⁺ → Mg²⁺',
         'C':'Cl → Cl⁻', 'D':'F → F⁻'},
}
