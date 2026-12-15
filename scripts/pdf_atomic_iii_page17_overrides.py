"""Atomic Structure Exercise III PDF p.17 Q25–35, printed keys on p.20.

Q25's energy-level drawing is stem artwork. Q35's four ℓ,m tables are cropped
as four complete choice images because PDF extraction destroys their rows.
"""
ATOMIC_III_PAGE17 = {
    25: ('In the following transition which statement is correct',
         [r'$E_{3-1}=E_{3-2}-E_{2-1}$',
          r'$\lambda_3=\lambda_1+\lambda_2$',
          r'$\nu_3=\nu_2+\nu_1$', 'All of these']),
    26: ('In which transition, one quantum of energy is emitted :-',
         [r'$n=4\rightarrow n=2$', r'$n=3\rightarrow n=1$',
          r'$n=4\rightarrow n=1$', 'All of them']),
    27: ('When a hydrogen sample in ground state is bombarded then what potential is '
         'required to accelerate electron so that first Paschen line is emitted :-',
         ['2.55 V', '0.65 V', '12.09 V', '12.75 V']),
    28: ('The binding energy of electron in ground state of hydrogen atom is 13.6 eV. '
         'The energies required to eject out an electron from three lowest states of '
         '$\\mathrm{He}^{+}$ will be – (in eV)',
         ['13.6, 10.2, 3.4', '13.6, 3.4, 1.5',
          '13.6, 27.2, 40.8', '54.4, 13.6, 6']),
    29: ('The transition of electron in H–atom that will emit maximum energy is :–',
         [r'$n_3\rightarrow n_2$', r'$n_4\rightarrow n_3$',
          r'$n_5\rightarrow n_4$', 'All have same energy']),
    30: ('Given that in the H–atom the transition energy for $n=1$ to $n=2$ Rydberg '
         'states is 10.2 eV. The energy for the same transition in '
         '$\\mathrm{Be}^{3+}$ is :-',
         ['20.4 eV', '163.2 eV', '30.6 eV', '40.8 eV']),
    31: ('When a electron in H–atom jumps from $n=4$ to $n=1$, ultra violet light '
         'is emitted. If the transition corresponds to $n=4$ to $n=2$ then which '
         'of the following colours will be emitted :-',
         ['Ultra violet', 'Green', 'Infra red', 'No colour']),
    32: ('The wavelength of first line of the Lyman series for hydrogen is 1216 Å. '
         'The wavelength for the first line of this series for a 10 time ionised '
         'sodium atom (Z = 11) will be :-',
         ['1000 Å', '100 Å', '10 Å', '1 Å']),
    33: ('For the azimuthal quantum number $(\\ell)$, the total number of magnetic '
         'quantum number is given by :-',
         [r'$\ell=\frac{m+1}{2}$', r'$\ell=\frac{m-1}{2}$',
          r'$\ell=\frac{2m+1}{2}$', r'$\ell=\frac{2m-1}{2}$']),
    34: ('In P-atom find out the no. of paired electrons for $\\ell=1$ and $m=0$ :-',
         ['3', '1', '2', '0']),
    35: ("When the value of principal quantum number $n$ is 3, the permitted value "
         "of azimuthal quantum numbers $\\ell$ and magnetic quantum numbers 'm' are:-",
         ['', '', '', '']),
}
ATOMIC_III_PAGE17_PRINTED_KEYS = 'CDDDABBCBCA'
ATOMIC_III_Q35_CHOICE_PANELS = [(345, 538, 474, 584), (345, 593, 474, 638),
                               (345, 647, 474, 693), (345, 702, 474, 748)]
