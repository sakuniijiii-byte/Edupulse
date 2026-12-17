"""Reaction Mechanism Exercise I PDF p.5 Q35–44 and p.7 printed answer cells."""
REACTION_I_PAGE5_KEYS = 'DBABACDDCD'
REACTION_I_PAGE5_STEMS = {
    35:'Which of the following is aromatic?',
    36:'Which decreasing stability order is correct for the carbanions (I)–(III) shown below?',
    38:('Order by decreasing acidity: A. acetylene; B. ammonia; '
        'C. phenol; D. carbonic acid.'),
    39:'Which one of the following compounds is most acidic?',
    43:'Which resonance structure of 1-methoxy-1,3-butadiene is least stable?',
}
REACTION_I_PAGE5_OPTIONS = {
    35:{'A':'','B':'','C':'','D':'All the above'},
    37:{'A':'','B':'','C':'','D':''},
    39:{'A':'','B':'','C':'','D':'ClCH₂CH₂OH'},
    41:{'A':'','B':'','C':'','D':'C₆H₅–CH₂–NH₂'},
    43:{'A':'⁻CH₂–CH=CH–CH=O⁺–CH₃',
        'B':'CH₂=CH–CH₂⁻–CH=O⁺–CH₃',
        'C':'⁻CH₂–CH⁺–CH=CH–O–CH₃',
        'D':'CH₂=CH–CH=CH–O–CH₃'},
}
# Q36's complete labelled (I)–(III) ranking panel; Q37's four separate
# rings; Q41's three distinct aromatic amines (the fourth is typeset).
REACTION_I_PAGE5_PANELS = {
    36:((74,222,261,290),),
    37:((93,390,174,420),(205,390,278,420),
        (92.5,424,177,466),(187,424,246.5,455.6)),
    41:((331,206,414,233),(445,206,548,233),(331,235,418,282)),
}
REACTION_I_Q35_B = (202,90,249,132)
