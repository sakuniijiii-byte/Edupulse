"""Some Basic Concept of Chemistry Exercise I PDF p.2 Q1–16; p.6 key."""
MOLE_I_PAGE2_PRINTED_KEYS = 'CDDABBCCADAABBCA'
# Correct only rows where PDF layout/text extraction lost printed mathematical structure.
MOLE_I_PAGE2_REPAIRS = {
    8: (r"A gas is found to have the formula $(\mathrm{CO})_x$. It's VD "
        'is 70; the value of x must be:-', ['7', '4', '5', '6']),
    12: ('If V mL of the vapours of substance at NTP weight W g. '
         'Then molecular weight of substance is:-',
         [r'$\frac{W}{V}\times 22400$', r'$\frac{V}{W}\times 22.4$',
          r'$(W-V)\times 22400$', r'$\frac{W\times 1}{V\times 22400}$']),
    13: ('Number of oxygen atoms in 8 g of ozone is -',
         [r'$6.02\times10^{23}$', r'$\frac{6.02\times10^{23}}{2}$',
          r'$\frac{6.02\times10^{23}}{3}$', r'$\frac{6.02\times10^{23}}{6}$']),
    15: ('Number of neutrons present in 1.7 g of ammonia is -',
         [r'$N_A$', r'$\frac{N_A}{10}\times4$', r'$\frac{N_A}{10}\times7$',
          r'$N_A\times10\times7$']),
}
