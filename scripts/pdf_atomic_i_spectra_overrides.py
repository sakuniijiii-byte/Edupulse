"""Printed Atomic Structure Exercise I pp. 5–7, verified against p.11 key.

The source's math uses detached baselines; the original OCR sometimes moves
numerators, exponents and energy-level labels into neighbouring choices.
Preserve printed spelling and answer numbers rather than solving the questions.
"""

ATOMIC_I_SPECTRA = {
    57: ('Which one of the following species will give a series of spectral lines similar to that of $\\mathrm{Mg}^{2+}$ :-',
         [r'$\mathrm{Al}^{3+}$', 'Na', r'$\mathrm{Mg}^{+}$', r'$\mathrm{F}^{-}$']),
    61: ('The ratio of wavelengths of first line of Lyman series in $\\mathrm{Li}^{2+}$ and first line of Lyman series in deuterium $^{2}_{1}\\mathrm H$ is :-',
         ['1 : 9', '9 : 1', '1 : 4', '4 : 1']),
    63: ('The first Lyman transition in the hydrogen spectrum has $\\Delta E=10.2$ eV. The same energy change is observed in the second Balmer transition of :-',
         [r'$\mathrm{Li}^{2+}$', r'$\mathrm{Li}^{+}$', r'$\mathrm{He}^{+}$', r'$\mathrm{Be}^{3+}$']),
    64: ('The limiting line in Balmer series will have a frequency of :-',
         [r'$3.65\times10^{14}\,\mathrm{sec}^{-1}$',
          r'$3.29\times10^{15}\,\mathrm{sec}^{-1}$',
          r'$8.22\times10^{14}\,\mathrm{sec}^{-1}$',
          r'$-8.22\times10^{14}\,\mathrm{sec}^{-1}$']),
    65: ('The first emission line in the H-atom spectrum in the Balmer series will have wave number :-',
         [r'$\frac{5R}{36}\,\mathrm{cm}^{-1}$', r'$\frac{3R}{4}\,\mathrm{cm}^{-1}$',
          r'$\frac{7R}{144}\,\mathrm{cm}^{-1}$', r'$\frac{9R}{400}\,\mathrm{cm}^{-1}$']),
    68: ('An atom has x energy level, then total number of lines in its spectrum are:-',
         ['1 + 2 + 3 ............(x + 1)', r'$1+2+3+\cdots+(x^2)$',
          '1 + 2 + 3 ...... (x - 1)', '(x + 1) (x + 2) (x + 4)']),
    69: ('The figure indicates the energy level diagram for the origin of six spectral lines in emission spectrum (e.g. line no. 5 arises from the transition from level B to X). Which of the following spectral lines will not occur in the absorption spectrum :-',
         ['1, 2, 3', '3, 2', '4, 5, 6', '3, 2, 1']),
    71: ('Four lowest energy levels of H-atom are shown in the figure. The number of emission lines could be :-',
         ['3', '4', '5', '6']),
    74: ('Frequency of photons emitted in Paschen series is given by '
         r'$\nu=3.29\times10^{15}\,\mathrm{Hz}\left[\frac1{3^2}-\frac1{n^2}\right]$. '
         'Value of n for photon having wavelength 1285 nm will be :',
         ['n = 3', 'n = 4', 'n = 5', 'n = 6']),
    75: ('An electron has a kinetic energy of $2.8\\times10^{-23}$ J. de-Broglie wavelength will be nearly :- '
         '$(m_e=9.1\\times10^{-31}\\,\\mathrm{kg})$',
         [r'$9.28\times10^{-24}$ m', r'$9.28\times10^{-7}$ m',
          r'$9.28\times10^{-8}$ m', r'$9.28\times10^{-10}$ m']),
    82: ('The uncertainity in position of an electron & helium atom are same. If the uncertainity in momentum for the electron is '
         '$32\\times10^{5}\\,\\mathrm{g\\,cm\\,s^{-1}}$, then the uncertainity in momentum of helium atom will be',
         [r'$32\times10^{5}\,\mathrm{g\,cm\,s^{-1}}$',
          r'$16\times10^{5}\,\mathrm{g\,cm\,s^{-1}}$',
          r'$8\times10^{5}\,\mathrm{g\,cm\,s^{-1}}$', 'None of these']),
    83: ('Calculate the uncertainty in the position of an electron (mass $9.1\\times10^{-28}$ g) moving with a '
         'velocity of $3\\times10^{4}\\,\\mathrm{cm\\,sec^{-1}}$, if the uncertainity in velocity is 0.011% ?',
         ['1.92 cm', '7.68 cm', '0.175 cm', '3.84 cm']),
    85: ('What should be the momentum (in gram centimetre per second) of a particle if its de-Broglie wavelength is 1Å '
         'and the value of h is $6.6252\\times10^{-27}$ erg second ?',
         [r'$6.6252\times10^{-19}$ gcm/s', r'$6.6252\times10^{-21}$ gcm/s',
          r'$6.6252\times10^{-24}$ gcm/s', r'$6.6252\times10^{-27}$ gcm/s']),
    86: ('Which of the following has least de-Broglie wavelength, moving with same speed ?',
         [r'$e^{-}$', 'p', r'$\mathrm{CO}_2$', r'$\mathrm{SO}_2$']),
    87: ('The following quantum no. are possible for how many orbitals $n=3$, $\\ell=2$, $m=+2$ ?',
         ['1', '2', '3', '4']),
}

# Complete, labelled source diagrams: PDF page 6, coordinates in PDF points.
ATOMIC_I_LEVEL_DIAGRAMS = {69: (418, 275, 550, 345), 71: (430, 530, 550, 583)}
# Answer-key cells on printed p.11. This is a per-row check, not an inferred key.
ATOMIC_I_SPECTRA_KEYS = {57:'A', 61:'A', 63:'C', 64:'C', 65:'A', 68:'C',
                         69:'C', 71:'D', 74:'C', 75:'C', 82:'A', 83:'C',
                         85:'A', 86:'D', 87:'A'}
