"""Classification Exercise I PDF p.5 Q34–45 and p.6 printed key.

All bounds are PDF-page points; crop only the printed compound, not labels.
"""
CLASSIFICATION_I_PAGE5_KEYS = 'BCACCBCDCBCB'
# Q34–45: B,C,A,C,C,B,C,D,C,B,C,B. Q40 is a matching-name row.
CLASSIFICATION_I_PAGE5_PANELS = {
    35: (135, 223, 199, 258),    # previously missing skeletal ketone/alkene
    37: (169, 405, 269, 437),    # complete para-aminomethoxybenzene ring
    39: (98, 700, 193, 735),    # include terminal methylene under the C= bond
    40: (346, 117, 443, 150),   # C's whole branched alkene, answer choice C
    42: (393, 343.3, 457, 392), # OH-bearing cyclohexane with both methyls
    45: (332, 660, 383.4, 694), # complete isopropenyl without adjacent “is”
}
CLASSIFICATION_I_PAGE5_TEXT = {
    35: ('The IUPAC name of the skeletal compound shown below is:',
         ['2-Acetyl prop-1-ene', 'Pent-1-en-4-one', 'Pent-4-en-2-one', 'Formyl propene']),
    39: ('Number of carbon atoms in the principle carbon chain in the compound shown below is:',
         ['4', '3', '2', '5']),
    40: ('Wrong IUPAC name is:',
         [r'$\mathrm{CH_3CH_2CONH_2}$ — Propanamide',
          r'$\mathrm{CH_3CH_2COOCH_3}$ — Methyl propanoate',
          '2-Methyl pent-3-ene',  # complete structure in choice-C source image
          r'$\mathrm{CH_3CH_2OCH(CH_2CH_3)CH_3}$ — 2-Ethoxy butane']),
    42: ('The IUPAC name of the compound shown below is:', None),
    38: (None, None),  # remove Q38-D's isolated diagonal watermark slash
    43: (None, None),  # remove Q43-D's isolated diagonal watermark slash
}
