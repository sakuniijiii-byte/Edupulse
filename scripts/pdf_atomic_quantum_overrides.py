"""Source-reviewed Atomic Structure I quantum-number pages 8 and 10.

The PDF renders spin fractions, orbital subscripts, and ionic superscripts as
separate drawing baselines. Preserve the original printed choices and key.
Each value is a stem and its four ordered choices; None retains checked text.
"""

ATOMIC_QUANTUM_OVERRIDES = {
    94: ('Which of the following is correct for a 4d–electron',
         [r'$n=4,\ \ell=2,\ s=+\frac12$',
          r'$n=4,\ \ell=2,\ s=0$',
          r'$n=4,\ \ell=3,\ s=0$',
          r'$n=4,\ \ell=3,\ s=+\frac12$']),
    98: ('Spin angular momentum for electron is :-',
         [r'$\sqrt{s(s+1)}\frac{h}{2\pi}$',
          r'$\sqrt{2s(s+1)}\frac{h}{2\pi}$',
          r'$\sqrt{s(s+2)}\frac{h}{2\pi}$', 'None']),
    101: ('In an atom, for how many electrons, the quantum numbers will be '
          r'$n=3,\ \ell=2,\ m=+2,\ s=+\frac12$ :-', None),
    102: ('Which orbital is represented by the complete wave function '
          r'$\psi_{420}$ :-',
          [r'$4d_{z^2}$', r'$3d_{z^2}$', r'$4p_z$', r'$4s$']),
    104: ('A neutral atom of an element has 2K, 8L, 11 M and 2N electrons. '
          'The number of s-electron in the atom are', ['2', '8', '10', '6']),
    111: ('If $n$ & $\ell$ are principal and azimuthal quantum no. '
          'respectively then the expression for calculating the total no. '
          'of electron in any energy level is :-',
          [r'$\sum_{\ell=0}^{\ell=n}2(2\ell+1)$',
           r'$\sum_{\ell=1}^{\ell=n-1}2(2\ell+1)$',
           r'$\sum_{\ell=0}^{\ell=n+1}2(2\ell+1)$',
           r'$\sum_{\ell=0}^{\ell=n-1}2(2\ell+1)$']),
    118: ('The total spin resulting from a $d^9$ configuration is:-',
          [r'$\frac12$', '2', '1', r'$\frac32$']),
    119: ('Which of the following transition neither shows absorption nor '
          'emission of energy in case of hydrogen atom :–',
          [r'$3p_x\rightarrow3s$', r'$3d_{xy}\rightarrow3d_{yz}$',
           r'$3s\rightarrow3d_{xy}$', 'All the above']),
    120: ('In ground state of ${}_{24}\mathrm{Cr}$, number of orbitals with '
          'paired and unpaired electron :-', None),
    121: ('For Na (Z = 11) set of quantum numbers for last electron is:–',
          [r'$n=3,\ \ell=1,\ m=1,\ s=+\frac12$',
           r'$n=3,\ \ell=0,\ m=0,\ s=+\frac12$',
           r'$n=3,\ \ell=0,\ m=1,\ s=+\frac12$',
           r'$n=3,\ \ell=1,\ m=1,\ s=-\frac12$']),
    122: ('Which of the following set of quantum numbers is correct for the '
          '19th electron of Chromium :- (n, $\ell$, m, s)',
          [r'$n=3,\ \ell=0,\ m=0,\ s=\frac12$',
           r'$n=3,\ \ell=2,\ m=-2,\ s=\frac12$',
           r'$n=4,\ \ell=0,\ m=0,\ s=\frac12$',
           r'$n=4,\ \ell=1,\ m=-1,\ s=\frac12$']),
    123: ('Which set of quantum number is correct for an electron in 3p orbital :-',
          [r'$n=3,\ \ell=2,\ m=0,\ s=+\frac12$',
           r'$n=3,\ \ell=0,\ m=+1,\ S=+\frac12$',
           r'$n=3,\ \ell=-2,\ m=-1,\ s=+\frac12$',
           r'$n=3,\ \ell=1,\ m=0,\ s=+\frac12$']),
    124: ('An atom of Cr [Z = 24] loses 2 electrons. How many unpaired '
          'electrons shall be there in $\mathrm{Cr}^{+2}$:', None),
    126: ("A transition metal 'X' has a configuration $[\mathrm{Ar}]\,3d^5$ "
          'in its +3 oxidation state. Its atomic number is:–', None),
    127: ('$4s^2$ is the configuration of the outermost orbit of an element. '
          'Its atomic number would be :–', None),
    128: ('Sum of the paired electrons present in the orbital with $\ell=2$ '
          'in all the species $\mathrm{Fe}^{2+}$, $\mathrm{Co}^{2+}$ '
          'and $\mathrm{Ni}^{+2}$ are:–', None),
    129: ('The quantum number of 20th electron of Fe(Z = 26) would be :–',
          [r'$n=3,\ \ell=2,\ m=-2,\ s=-\frac12$',
           r'$n=3,\ \ell=2,\ m=0,\ s=\frac12$',
           r'$n=4,\ \ell=0,\ m=0,\ s=+\frac12$',
           r'$n=4,\ \ell=1,\ m=-1,\ s=+\frac12$']),
    132: ('In an atom having 2K, 8L, 8M and 2N electrons, the number '
          r'of electrons with $m=0;\ s=+\frac12$ are :-',
          ['6', '2', '8', '16']),
}
