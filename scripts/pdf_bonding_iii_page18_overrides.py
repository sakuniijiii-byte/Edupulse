"""Chemical Bonding Exercise III PDF p.18 Q15–28; printed p.22 answer grid.

Q19's four different CO2/H2O molecular shapes are source-cropped as separate
answer images: PDF text extraction loses the bond geometry entirely.
"""
BONDING_III_PAGE18 = {
    15: (r'The boiling point of ICl is nearly 40°C higher than that of $\mathrm{Br_2}$ although the two substances have the same relative molecular mass. This is bacasue :-',
         ['ICl is ionic compound', 'I-Cl bond is stronger than Br - Br bond',
          r'ICl is polar covalent molecule while $\mathrm{Br_2}$ is non polar',
          'IP of Iodine is less than that of Br.']),
    16: (r'Nitrogen does not form $\mathrm{NF_5}$ because',
         ['Nitrogen is member of V group', 'It contains no empty d-orbital',
          r'The bond energy of $\mathrm{N}\equiv\mathrm{N}$ is very high',
          'Inert pair effect exists in the molecule']),
    17: (r'$\mathrm{CO_2}$ is a gas, while $\mathrm{SiO_2}$ is a solid but both are-',
         [r'Covalent containing $\pi$–bond', r'Molecules having $p\pi$ – $d\pi$ bonding',
          'Acidic', 'Discrete molecules']),
    18: ('Dipole moment is shown by',
         ['1, 4 - dichlorobenzene', 'Cis 1, 2-dichloro ethene',
          'Trans-1, 2– dichloro ethene', 'benzene']),
    19: (r'Experiment shows that $\mathrm{H_2O}$ has a dipole moment where as $\mathrm{CO_2}$ has not. Point out the structures which best illustrate these facts –',
         ['', '', '', '']),
    20: ('In which of the species, bond order increases on removing one electron:-\n'
         r'(a) NO    (b) $\mathrm{CN}^{-}$    (c) $\mathrm{O_2}$    (d) CO'
         '\nCorrect answer is -',
         ['b and d', 'a and c', 'b, d and c', 'b and c']),
    21: (r'Increasing order of bond length in $\mathrm{NO}$, $\mathrm{NO}^{+}$ and $\mathrm{NO}^{-}$ is :-',
         [r'$\mathrm{NO}>\mathrm{NO}^{-}>\mathrm{NO}^{+}$',
          r'$\mathrm{NO}^{+}<\mathrm{NO}<\mathrm{NO}^{-}$',
          r'$\mathrm{NO}<\mathrm{NO}^{+}<\mathrm{NO}^{-}$',
          r'$\mathrm{NO}<\mathrm{NO}^{+}=\mathrm{NO}^{-}$']),
    22: (r'$\mathrm{N_2}$ and $\mathrm{O_2}$ are converted into monoanions, $\mathrm{N_2}^{-}$ and $\mathrm{O_2}^{-}$ respectively. Which of the following statements is wrong ?',
         [r'In $\mathrm{N_2}^{-}$, N-N bond weakens',
          r'In $\mathrm{O_2}^{-}$, O-O bond order increases',
          r'In $\mathrm{O_2}^{-}$, O-O bond order decreases',
          r'$\mathrm{N_2}^{-}$ becomes pagamegnetic']),
    23: (r'$\mathrm{N_2}$ and $\mathrm{O_2}$ are converted into monocations, $\mathrm{N_2}^{+}$ and $\mathrm{O_2}^{+}$ respectively. Which of the following is wrong ?',
         [r'In $\mathrm{N_2}^{+}$, N-N bond weakens',
          r'In $\mathrm{O_2}^{+}$, the O-O bond order increases',
          r'In $\mathrm{O_2}^{+}$, paramagnetism decreases',
          r'$\mathrm{N_2}^{+}$ becomes diamagnetic']),
    24: ('Glycerol is more viscous than glycol the reason is :-',
         ['Higher molecular wt.', 'More covalent', 'More extent of hydrogen bonding', 'Complex structure']),
    25: ('Incorrect order of viscosity :-',
         [r'$\mathrm{H_2SO_4}>\mathrm{HNO_3}$',
          r'$\mathrm{H_2O}>\mathrm{CH_3OH}$',
          'o-nitro phenol > p-nitro phenol', 'Glycol > ether']),
    26: ('Which of the following does not form a hydrogen bond with water',
         [r'$(\mathrm{CH_3})_2\mathrm{CO}$', r'$\mathrm{CH_3CN}$',
          r'$\mathrm{CH_3OH}$', r'$\mathrm{C_2H_6}$']),
    27: ('Lithium chloride is highly soluble in –',
         [r'$\mathrm{C_6H_6}$', r'$\mathrm{H_2O}$', r'$\mathrm{D_2O}$', 'All']),
    28: (r'Which of the following molecule contains net $\pi$-bond only',
         [r'$\mathrm{B_2}$', r'$\mathrm{C_2}$', r'$\mathrm{C_2}^{2-}$', 'Both 1 & 2']),
}
# Q27's printed key is 1 even though the solubility assertion appears doubtful;
# fidelity means retaining the source, not silently substituting a chemistry key.
BONDING_III_PAGE18_PRINTED_KEYS = 'CBCBCBBBDCCDAD'
# Four whole diagrams in answer order. Choice numerals are intentionally outside
# the bounds; include all atoms, double bonds and angles within each crop.
BONDING_III_Q19_PANELS = [
    (89, 554.8, 195, 569),
    (89, 569, 179, 595),
    (89, 595, 181, 620),
    (89, 620, 157, 651),
]
