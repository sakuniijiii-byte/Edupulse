"""Visual comparison with Coordination Compounds I p.3 and III p.16.

Only the entries below were repaired. In particular, the PDF text extractor
puts ligand subscripts and ion charges on the wrong baseline, and sometimes
incorporates the diagonal watermark as a literal slash.
"""

COORDINATION_REVIEWED = {
    (1, 14): (r'Give the IUPAC name of the complex compound $[\mathrm{Co(NH_3)_4(H_2O)Br}](\mathrm{NO_3})_2$.', None, 3),
    (1, 16): (None, [
        r'$[\mathrm{Co(NO_2)_2(en)_2Cl_2}]^+$',
        r'$[\mathrm{CoCl(NO_2)_2(en)_2}]^+$',
        r'$[\mathrm{CoCl(en)_2NO_2}]^+$',
        r'$[\mathrm{Co(en)Cl_2(NO_2)_2}]^-$',
    ], 3),
    (1, 18): (r'The correct IUPAC name of the complex $[\mathrm{Fe}(\eta^5{-}\mathrm{C_5H_5})_2]$ is', None, 3),
    (1, 19): (r'The correct name of $[\mathrm{Pt(NH_3)_4Cl_2}][\mathrm{PtCl_4}]$ is :-', None, 3),
    (1, 20): (r'The IUPAC name of $\mathrm{K_2[Cr(CN)_2O_2(O)_2(NH_3)]}$ is:-', None, 3),
    (1, 21): (r'The IUPAC name for $[\mathrm{Co(NH_3)_6}][\mathrm{Cr(CN)_6}]$ is :-', None, 3),
    (1, 22): (r'The IUPAC name for $[\mathrm{Co(NCS)(NH_3)_5}]\mathrm{Cl_2}$ is :-', None, 3),
    (1, 25): (r'If EAN of a central metal ion $\mathrm{X^{2+}}$ in a complex is 34, and atomic number of X is 28. The number of monodentate ligands present in complex are:-', None, 3),
    (1, 26): (r'The EAN of cobalt in the complex ion $[\mathrm{Co(en)_2Cl_2}]^+$ is :-', None, 3),
    (1, 27): (r'The effective atomic number of Cr (atomic no. 24) in $[\mathrm{Cr(NH_3)_6}]\mathrm{Cl_3}$ is', None, 3),
    (3, 36): (None, [
        'Coordination number and oxidation state of a metal means the same thing in a complex.',
        r'$[\mathrm{Co(NH_3)_6}]^{3+}$ is a diamagnetic octahedral complex and an inner orbital complex.',
        r'$[\mathrm{CoF_6}]^{3-}$ is called an outer orbital complex as it uses 4d orbitals in hybridisation.',
        r'$[\mathrm{NiCl_4}]^{2-}$ & $[\mathrm{Ni(CO)_4}]$ both complexes are tetrahedral.',
    ], 16),
    (3, 37): (None, [
        None,
        r'Complex ions having $d^4$, $d^5$, $d^6$ & $d^7$ configuration with presence of SFL are low spin complexes.',
        None,
        r'$[\mathrm{Mn(CN)_6}]^{3-}$ has magnetic moment of two unpaired electrons whereas $[\mathrm{MnCl_6}]^{3-}$ has four unpaired electrons.',
    ], 16),
    (3, 39): (None, [
        r'If $\Delta_0<P$ the fourth electron enters one of $e_g$ orbitals giving the configuration $t_{2g}^3e_g^1$.',
        r'If $\Delta_0>P$ the fourth electron enters one of $t_{2g}$ orbitals giving the configuration $t_{2g}^4e_g^0$.',
        r'If $\Delta_0>P$ then $e^-$ configuration of metal ion $d^6$ will be represented as $t_{2g}^4e_g^2$.',
        'All of the above',
    ], 16),
    (3, 40): (r'If the complex ion $[\mathrm{Co(NH_3)_5(H_2O)}]^{3+}$ absorbs blue-green radiation; then the colour of the radiation absorbed by $[\mathrm{Co(NH_3)_5(Cl)}]^{2+}$ will be :-', None, 16),
    (3, 41): (r'Pick the set correctly representing the given statements as true (T) or false (F). '
        r'(I) On heating the violet colour of $[\mathrm{Ti(H_2O)_6}]\mathrm{Cl_3}$ is disappeared. '
        r'(II) Red colour of ruby is due to incorporation of octahedral chromium (III) complexes into the alumina lattice. '
        r'(III) In emerald, $\mathrm{Co^{3+}}$ ions occupy octahedral sites in the mineral beryl $\mathrm{(Be_3Al_2Si_6O_{18})}$. '
        r'(IV) On substitution of water in $[\mathrm{Ni(H_2O)_6}]^{2+}$ by ethylenediamine (en) then spin magnetic moment is decreased.', None, 16),
    (3, 42): (None, [r'$\mathrm{Cu(CN)_2}$', r'$\mathrm{CuCN}$', r'$[\mathrm{Cu(CN)_4}]^{3-}$', r'$[\mathrm{Cu(CN)_4}]^{2-}$'], 16),
    (3, 43): (r'$[\mathrm{Co(NH_3)_4(NO_2)_2}]\mathrm{Cl}$ exhibits', None, 16),
    (3, 44): (r'Which of the following will give a pair of enantiomers', [
        r'$[\mathrm{Cr(NH_3)_6}][\mathrm{Co(CN)_6}]$', r'$[\mathrm{Co(en)_2Cl_2}]\mathrm{Cl}$',
        r'$[\mathrm{Pt(NH_3)_4}][\mathrm{PtCl_6}]$', r'$[\mathrm{Co(NH_3)_4Cl_2}]\mathrm{NO_2}$',
    ], 16),
    (3, 45): (r'The d electron configurations of $\mathrm{Cr^{2+}}$, $\mathrm{Mn^{2+}}$, $\mathrm{Fe^{2+}}$ and $\mathrm{Ni^{2+}}$ are $3d^4$, $3d^5$, $3d^6$ and $3d^8$ respectively. Which one of the following aqua complexes will exhibit the minimum paramagnetic behaviour', [
        r'$[\mathrm{Fe(H_2O)_6}]^{2+}$', r'$[\mathrm{Ni(H_2O)_6}]^{2+}$',
        r'$[\mathrm{Cr(H_2O)_6}]^{2+}$', r'$[\mathrm{Mn(H_2O)_6}]^{2+}$',
    ], 16),
}
