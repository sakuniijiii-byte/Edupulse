"""Reviewed Haloalkanes Exercise I p.4 Q28–30 and p.5 Q31–32/answer grid."""
HALOALKANES_I_LAST_KEYS = 'ACDDD'  # Q28–32; printed p.5 cells 1,3,4,4,4
HALOALKANES_I_Q28_PANELS = (
    (90, 642, 265, 699),  # A, 280 K chlorobenzene -> phenol: incorrect
    (90, 699, 244, 766),  # B, p-nitrochlorobenzene, 443 K
    (347, 72, 540, 138),  # C, 2,4-dinitrochlorobenzene, 358 K
    (347, 148, 540, 215), # D, 2,4,6-trinitrochlorobenzene, warm water
)
HALOALKANES_I_Q30_PANELS = (
    (347, 495, 525, 567), # nitration, including both acid labels and para major product
    (347, 570, 530, 642), # Friedel–Crafts methylation
    (347, 643, 535, 713), # Friedel–Crafts acylation
)
HALOALKANES_I_Q31_PANELS = (
    (90, 111, 290, 158), # Wurtz–Fittig entire reaction, option B
    (90, 157, 290, 210), # Fittig entire reaction, option C
)
HALOALKANES_I_LAST_STEMS = {
    28: 'The incorrect reaction is:',
    30: 'The correct reaction is:',
    31: 'Which of the following is correct?',
    32: 'Incorrect match is:',
}
HALOALKANES_I_LAST_CHOICES = {
    28: ('', '', '', ''),
    29: ('', '', '', ''),
    30: ('', '', '', 'All of these'),
    31: ('2RX + 2Na → R–R + 2NaX (Wurtz reaction)', '', '', 'All of these'),
}
