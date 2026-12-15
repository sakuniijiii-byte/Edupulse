"""Chemical Bonding Exercise I printed p.3 Q15–28; p.9 answer grid."""
BONDING_I_PAGE3 = {
    15: (r'Which of the following elements can not exhibit $sp^3d$ hybridisation '
         'state:- (a) C  (b) P  (c) Cl  (d) B. Correct answer is:-',
         ['a, c', 'a, d', 'b, c', 'b, d']),
    16: ('Which of the following species are expected to be planar:- '
         r'(a) $\mathrm{NH_3}$ (b) $\mathrm{CO_3}^{2-}$ '
         r'(c) $\mathrm{CH_3}^{+}$ (d) $\mathrm{PCl_3}$. '
         'The correct answer is:-',
         ['b and c', 'c and d', 'b and d', 'a and d']),
    17: ('In which following set of compound/ion has linear shape',
         [r'$\mathrm{CH_4}$, $\mathrm{NH_4}^{+}$, $\mathrm{BH_4}^{-}$',
          r'$\mathrm{CO_3}^{2-}$, $\mathrm{NO_3}^{-}$, $\mathrm{BF_3}$',
          r'$\mathrm{NO_2}^{+}$, $\mathrm{CO_2}$, $\mathrm{XeF_2}$',
          r'$\mathrm{BeCl_2}$, $\mathrm{BCl_3}$, $\mathrm{CH_4}$']),
    18: ('Which of the following set is not correct:–',
         [r'$\mathrm{SO_3}$, $\mathrm{O_3}$, $\mathrm{NH_4}^{+}$ all have coordinate bonds',
          r"$\mathrm{H_2O}$, $\mathrm{NO_2}$, $\mathrm{ClO_2}^{-}$, all are 'V' shape molecules",
          r'$\mathrm{I_3}^{-}$, $\mathrm{ICl_2}^{-}$, $\mathrm{NO_2}^{+}$; all are linear molecules',
          r'$\mathrm{SF_4}$, $\mathrm{SiF_4}$, $\mathrm{XeF_4}$ are tetrahedral in shape']),
    19: ('Shape of a molecule having 4 bond pairs and two lone pairs '
         'of electrons, will be :-',
         ['Square planar', 'Tetra hedral', 'Linear', 'Octa hedral']),
    20: (r'The shape of $\mathrm{IF_4}^{+}$ will be :-',
         ['Square planar', 'Tetrahedral', 'Pentagonal bipyramidal',
          'Distorted tetrahedral']),
    21: ('Which of the following has pyramidal shape ?',
         [r'$\mathrm{BF_3}$', r'$\mathrm{H_3O}^{+}$',
          r'$\mathrm{NO_3}^{-}$', r'$\mathrm{CO_3}^{2-}$']),
    22: (r'A $\sigma$ bonded molecule $\mathrm{MX_3}$ is T–shaped. '
         'The number of non–bonding pairs of electrons is',
         ['0', '2', '1', 'Can be predicted if atomic number of M is known.']),
    23: ('Amongst '
         r'$\mathrm{CO_3}^{2-}$, $\mathrm{AsO_3}^{3-}$, '
         r'$\mathrm{XeO_3}$, $\mathrm{ClO_3}^{-}$, '
         r'$\mathrm{BO_3}^{3-}$ and $\mathrm{SO_3}^{2-}$ '
         'the non-planar species are :-',
         [r'$\mathrm{XeO_3}$, $\mathrm{ClO_3}^{-}$, $\mathrm{SO_3}^{2-}$, $\mathrm{AsO_3}^{3-}$',
          r'$\mathrm{AsO_3}^{3-}$, $\mathrm{XeO_3}$, $\mathrm{CO_3}^{2-}$',
          r'$\mathrm{BO_3}^{3-}$, $\mathrm{CO_3}^{2-}$, $\mathrm{SO_3}^{2-}$',
          r'$\mathrm{AsO_3}^{3-}$, $\mathrm{BO_3}^{3-}$, $\mathrm{CO_3}^{2-}$']),
    24: (r'The type of hybrid orbitals used by chlorine atom in '
         r'$\mathrm{ClO_2}^{-}$, $\mathrm{ClO_3}^{-}$ and '
         r'$\mathrm{ClO_4}^{-}$ is/are :-',
         [r'$sp$, $sp^2$, $sp^3$ and $sp^3d$',
          r'$sp$ and $sp^3$', r'Only $sp^3$', 'only $sp$']),
    25: ('On the basis of hybridization of one s & one p '
         'orbitals they are arrange at :-',
         ['Two orbitals mutually at 90° angle',
          'two orbitals mutually at 180° angle',
          'Two orbitals mutually at 120° angle',
          'Two orbitals mutually at 150° angle']),
    26: ('Which of the following having a square planar structure is',
         [r'$\mathrm{NH_4}^{+}$', r'$\mathrm{BF_4}^{-}$',
          r'$\mathrm{XeF_4}$', r'$\mathrm{CCl_4}$']),
    27: ('When p-character of hybridised orbital (formed by s and p '
         'orbitals) increases. Then the bond angle',
         ['Decreases', 'Increases', 'Becomes twice', 'Remains unaltered']),
    28: (r'Which orbitals overlap to form bond in $\mathrm{OF_2}$',
         [r'$sp^3-2p$', r'$sp^2-2p$', r'$sp-2p$', 'p – p']),
}
BONDING_I_PAGE3_PRINTED_KEYS = ''.join('ABCD'[n-1] for n in
    (2, 1, 3, 4, 1, 4, 2, 2, 1, 3, 2, 3, 1, 1))
