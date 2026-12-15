"""Atomic Structure I source-page transcriptions, PDF pp. 2–5.

The PDF's detached isotope, ionic-charge and fraction baselines are not
reliably represented by its sorted Unicode text. Printed typos are retained.
Each value is (stem, four choices); None preserves existing checked choices.
"""

ATOMIC_SOURCE_OVERRIDES = {
    3: (
        'Find out the atoms which are isoneutronic :-',
        [r'$^{14}_{6}\mathrm C,\ ^{15}_{7}\mathrm N,\ ^{17}_{9}\mathrm F$',
         r'$^{12}_{6}\mathrm C,\ ^{14}_{7}\mathrm N,\ ^{19}_{9}\mathrm F$',
         r'$^{14}_{6}\mathrm C,\ ^{14}_{7}\mathrm N,\ ^{17}_{9}\mathrm F$',
         r'$^{14}_{6}\mathrm C,\ ^{14}_{7}\mathrm N,\ ^{19}_{9}\mathrm F$'],
    ),
    4: (
        'Species which are isoelectronic to one another are '
        '(a) $\\mathrm{CN}^{-}$ (b) $\\mathrm{OH}^{-}$ '
        '(c) $\\mathrm{CH}_3^{+}$ (d) $\\mathrm N_2$ (e) $\\mathrm{CO}$. '
        'Correct answer is', None,
    ),
    5: (
        'For any anion $X^{-3}$, the mass number is 14. If anion has '
        '10 electrons, then number of neutrons in $X_2$ nucleus :-', None,
    ),
    9: (
        'In an atom $^{27}_{13}\\mathrm{Al}$, number of proton is (a), '
        'electron is (b) and neutron is (c). Hence ratio will be '
        '[in order c : b : a] :-', None,
    ),
    10: (
        'Atomic weight of Ne is 20.2. Ne is mixture of '
        '$^{20}\\mathrm{Ne}$ and $^{22}\\mathrm{Ne}$, relative abundance '
        'of heavier isotope is :-', None,
    ),
    11: (
        'Number of protons, neutrons & electrons in the element '
        '$^{231}_{89}\\gamma$ is :-', None,
    ),
    12: (
        'The e/m ratio is maximum for :-',
        [r'$\mathrm D^{+}$', r'$\mathrm{He}^{+}$',
         r'$\mathrm H^{+}$', r'$\mathrm{He}^{2+}$'],
    ),
    13: (
        'In $^{14}_{7}\\mathrm N$ if mass attributed to electrons were '
        'doubled & the mass attributed to protons were halved, the atomic '
        'mass would become approximately :-', None,
    ),
    16: (
        'Angular momentum in second Bohr orbit of H-atom is x. '
        'Then find out angular momentum in I st excited state of '
        '$\\mathrm{Li}^{2+}$ ion :',
        ['3x', '9x', r'$\frac x2$', 'x'],
    ),
    19: (
        "In Bohr's atomic model radius of I st orbit of Hydrogen is "
        '0.053 nm then radius of 3rd orbit of $\\mathrm{Li}^{2+}$ is :', None,
    ),
    21: (
        'For $\\mathrm{Li}^{2+}$ ion, $r_2:r_5$ will be :-',
        ['9 : 25', '4 : 25', '25 : 4', '25 : 9'],
    ),
    23: (
        'The velocity of electron in third excited state of '
        '$\\mathrm{Be}^{3+}$ ion will be :–',
        [r'$\frac34(2.188\times10^8)\,\mathrm{m\,s^{-1}}$',
         r'$\frac34(2.188\times10^6)\,\mathrm{m\,s^{-1}}$',
         r'$(2.188\times10^6)\,\mathrm{Km\,s^{-1}}$',
         r'$(2.188\times10^3)\,\mathrm{Km\,s^{-1}}$'],
    ),
    26: (
        'For any H like system, the ratio of velocities of electron '
        'in I, II & III orbit i.e., $V_1:V_2:V_3$ will be', None,
    ),
    27: (
        'The energy of H–atom in $n^{\\mathrm{th}}$ orbit is $E_n$, '
        'then energy in $n^{\\mathrm{th}}$ orbit of singly ionised helium '
        'ion will be:-',
        [r'$4E_n$', r'$E_n/4$', r'$2E_n$', r'$E_n/2$'],
    ),
    32: ('The graphical representation of energy of electron and atomic number is :-',
         ['', '', '', '']),
    40: (
        "$E_n=-313.6/n^2$. If the value of $E_n=-34.84$ then to which "
        "of the following values does 'n' correspond :-",
        None,
    ),
    42: (
        'Which is not a correct order of energy for 1 st, 2nd & 3rd orbit :-',
        [r'$E_1>E_2>E_3$', r'$(PE)_1<(PE)_2<(PE)_3$',
         r'$(KE)_1>(KE)_2>(KE)_3$', "'1' & '3' both"],
    ),
    43: (
        'Which is correct for any H like species :-',
        [r'$(E_2-E_1)>(E_3-E_2)>(E_4-E_3)$',
         r'$(E_2-E_1)<(E_3-E_2)<(E_4-E_3)$',
         r'$(E_2-E_1)=(E_3-E_2)=(E_4-E_3)$',
         r'$(E_2-E_1)=\frac14(E_3-E_2)=\frac19(E_4-E_3)$'],
    ),
    44: ('Which of the following is a correct graph :-', ['', '', '', '']),
    49: (
        'The energy required to excite an electron of H-atom from first '
        'orbit to second orbit is :-',
        [r'$\frac34$ of its ionisation energy',
         r'$\frac12$ of its ionisation energy',
         r'$\frac14$ of its ionisation energy', 'None of these'],
    ),
    53: (
        'Which one of the following electronic transition between energy '
        'levels produces the line of shortest wavelength in hydrogen spectrum ?',
        [r'$n_2\rightarrow n_1$', r'$n_3\rightarrow n_1$',
         r'$n_4\rightarrow n_1$', r'$n_4\rightarrow n_3$'],
    ),
    59: (
        'The wavelength of photon obtained by electron transition between '
        'two levels in H– atom and singly ionised He are $\\lambda_1$ and '
        '$\\lambda_2$ respectively, then :-',
        [r'$\lambda_2=\lambda_1$', r'$\lambda_2=2\lambda_1$',
         r'$\lambda_2=\lambda_1/2$', r'$\lambda_2=\lambda_1/4$'],
    ),
    60: (
        'Find out ratio of following for photon '
        '$(\\nu_{\\max})_{\\mathrm{Lyman}}:(\\nu_{\\max})_{\\mathrm{Brackett}}$',
        ['1 : 16', '16 : 1', '4 : 1', '1 : 4'],
    ),
}
