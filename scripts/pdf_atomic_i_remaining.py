"""Atomic Structure I pp.2–9: remaining source-checked math and charge glyphs.

Printed p.11 answer-grid cells are recorded separately in ATOMIC_I_PRINTED_KEY_ROWS.
These are display/transcription repairs, not independently calculated answers.
"""

ATOMIC_I_REMAINING = {
    6: ('Choose the false statement about deuterium :-',
        ['It is an isotope of hydrogen', 'It contains [(1e) + (1p) + (1n)]',
         'It contains only [(1p) + (1n)]', r'$\mathrm{D_2O}$ is called as heavy water']),
    14: ("The value of planck's constant is $6.63\\times10^{-34}$ Js. "
         "The velocity of light is $3.0\\times10^{8}\\,\\mathrm{m\\,s^{-1}}$. "
         "Which value is closest to the wavelength in metres of a quantum of "
         "light with frequency of $8\\times10^{15}\\,\\mathrm{s^{-1}}$ ?",
         [r'$3\times10^{7}$', r'$2\times10^{-25}$',
          r'$5\times10^{-18}$', r'$3.75\times10^{-8}$']),
    15: ('The energy of one mole photons of radiation having frequency '
         '$5.01\\times10^{14}$ Hz is :',
         [r'$160\,\mathrm{KJ\,mol^{-1}}$', r'$180\,\mathrm{KJ\,mol^{-1}}$',
          r'$200\,\mathrm{KJ\,mol^{-1}}$', r'$220\,\mathrm{KJ\,mol^{-1}}$']),
    31: ('Potential energy is – 27.2 eV in second orbit of $\\mathrm{He}^{+}$, '
         'then calculate double of total energy in first excited state of hydrogen atom :–',
         ['– 13.6 eV', '– 54.4 eV', '– 6.8 eV', '– 27.2 eV']),
    51: ('The spectrum of He is expected to be similar to that of :-',
         ['H', 'Na', r'$\mathrm{He}^{+}$', r'$\mathrm{Li}^{+}$']),
    66: ('What transition in $\\mathrm{He}^{+}$ will have the same $\\lambda$ '
         'as the 1st line in Lyman series of H - atom :-',
         ['n = 5 $\\rightarrow$ n = 3', 'n = 3 $\\rightarrow$ n = 2',
          'n = 6 $\\rightarrow$ n = 4', 'n = 4 $\\rightarrow$ n = 2']),
    108: ('The maximum probability of finding an electron in the $d_{xy}$ orbital is :-',
          ['Along the x-axis', 'Along the y-axis',
           'At an angle of 45° from the x and y axis',
           'At an angle of 90° from the x and y axis']),
}

# Eight printed key rows, fifteen answers each, followed by the 12-cell last row.
# Read from the full 132-cell answer grid on PDF p.11 (not inferred from solutions).
ATOMIC_I_PRINTED_KEY_ROWS = (
    '311323213433343', '431132444121413', '341141244311131',
    '344114134341242', '123314133141133', '231111134141413',
    '213141213341223', '433344213411143', '234132323131',
)
assert len(''.join(ATOMIC_I_PRINTED_KEY_ROWS)) == 132
ATOMIC_I_REMAINING_KEYS = {6: 'C', 14: 'D', 15: 'C', 31: 'C',
                           51: 'D', 66: 'D', 108: 'C'}
