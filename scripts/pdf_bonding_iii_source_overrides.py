"""Source-checked Chemical Bonding III PDF p.22 (Q66–77).

Printed ion charges are raised from the main text baseline. Sorted PDF text
misplaces those signs, and the SO3 drawing labels leak into text choices.
"""

BONDING_III_PAGE_22 = {
    66: ('Which of the following structures is the most preferred and hence '
         'of lowest energy for $\\mathrm{SO_3}$ :', ['', '', '', '']),
    67: ('Which one of the following pairs is isostructural '
         '(i.e. having the same shape and hybridization) :',
         [r'$[\mathrm{NF_3}\text{ and }\mathrm{BF_3}]$',
          r'$[\mathrm{BF_4^-}\text{ and }\mathrm{NH_4^+}]$',
          r'$[\mathrm{BCl_3}\text{ and }\mathrm{BrCl_3}]$',
          r'$[\mathrm{NH_3}\text{ and }\mathrm{NO_3^-}]$']),
    69: ('The pair of species with the same bond order is:',
         [r'$\mathrm{NO,\ CO}$', r'$\mathrm{N_2,\ O_2}$',
          r'$\mathrm{O_2^{2-},\ B_2}$', r'$\mathrm{O_2^+,\ NO^+}$']),
    70: ('Bond order of 1.5 is show by:',
         [r'$\mathrm{O_2^{2-}}$', r'$\mathrm{O_2}$',
          r'$\mathrm{O_2^+}$', r'$\mathrm{O_2^-}$']),
    71: ('During change of $\mathrm{O_2}$ to $\mathrm{O_2^-}$ ion, the electron '
         'adds on which one of the following orbitals :',
         [r'$\sigma^*$ orbital', r'$\sigma$ orbital',
          r'$\pi^*$ orbital', r'$\pi$ orbital']),
    72: ('Four diatomic species are listed below. Identify the correct order '
         'in which the bond order is increasing in them :',
         [r'$\mathrm{C_2^{2-}<He_2^+<O_2^-<NO}$',
          r'$\mathrm{He_2^+<O_2^-<NO<C_2^{2-}}$',
          r'$\mathrm{NO<O_2^-<C_2^{2-}<He_2^+}$',
          r'$\mathrm{O_2^-<NO<C_2^{2-}<He_2^+}$']),
    74: ('$\mathrm{XeF_2}$ is isostructural with :-',
         [r'$\mathrm{BaCl_2}$', r'$\mathrm{TeF_2}$',
          r'$\mathrm{ICl_2^-}$', r'$\mathrm{SbCl_3}$']),
    77: ('Which of the following is paramagnetic :',
         [r'$\mathrm{NO^+}$', r'$\mathrm{CO}$',
          r'$\mathrm{O_2^-}$', r'$\mathrm{CN^-}$']),
}
BONDING_III_PRINTED_KEYS = 'ABBCDCBCCDCC'
