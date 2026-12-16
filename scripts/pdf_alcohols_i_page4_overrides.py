"""Alcohols I p.4 Q21–28; checked against p.6 printed answer grid."""
ALCOHOLS_I_PAGE4 = {
  21: ('The reaction shown below is called:',
       ['Schotten Bauman reaction', 'Kolbe Schmidt reaction',
        'Reimer–Tiemann reaction', 'Wurtz reaction']),
  26: (r'The final product in the reaction '
       r'$\mathrm{Ph{-}OH+CCl_4}\xrightarrow[2.\ \mathrm{H^+}]{1.\ \mathrm{KOH},\,\Delta}$ is',
       ['Salicylaldehyde', 'Salicylic acid', 'Methyl salicylate', 'Benzyl chloride']),
  27: ('Phenol on treatment with dil $\\mathrm{HNO_3}$ at low temp (298 K) '
       'gives two products P and Q. P is steam volatile but Q is not. '
       'P and Q are respectively:', ['', '', '', '']),
}
# Exactly one entire molecular pair per printed answer row in Q27.
# Q21 retains its left-to-right chemical reaction and labelled 140°C arrow.
ALCOHOLS_I_PAGE4_PANELS = {
  21: [(71, 90, 288, 145)],
  27: [(347, 260, 475, 341), (347, 341, 475, 420),
       (347, 420, 492, 500), (347, 500, 475, 581)],
}
