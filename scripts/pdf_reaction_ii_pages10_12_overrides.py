"""Printed Reaction Mechanism Exercise II pp.10–12 Q15–30 and p.12 key."""
REACTION_II_PAGE10_12_KEYS = 'AADC' + 'AAAC' + 'BCBBDDBB'
REACTION_II_PAGE10_12_STEMS = {
    17:'Which compound is the most difficult to protonate?',
    20:'Which substituted phenol is the strongest acid?',
    23:'Which form of 2,4-pentanedione is the most enolic?',
    24:'Which compound shown below is not aromatic?',
    26:'Which of the following printed orders of acid strength is correct?',
    28:"How many of the seven compounds/species shown below obey Hückel's rule?",
    29:'Which of the following compounds/species is least basic?',
}
REACTION_II_PAGE10_12_OPTIONS = {
    15:{'A':'–NH₂ < –OR < –F','B':'–NR₂ < –OR < –F',
        'C':'–NH₂ > –OR > –F','D':'–NR₂ > –OR > –F'},
    17:{'A':'H–O–H','B':'CH₃–O–H','C':'CH₃–O–CH₃','D':'Ph–O–H'},
    20:{c:'' for c in 'ABCD'},
    23:{c:'' for c in 'ABCD'},
    24:{c:'' for c in 'ABCD'},
    25:{'A':'Both Statement I and Statement II are incorrect.'},
    26:{c:'' for c in 'ABCD'},
    29:{c:'' for c in 'ABCD'},
}
# Q17 is fully readable text: the old single bitmap was the bottom half of
# dimethyl ether. All other panels are entire printed choices or the single
# seven-species stem, never overlapping neighbouring alternatives.
REACTION_II_PAGE10_12_PANELS = {
    17:(),
    20:((331,119,399,187),(331,187,405,254),
        (331,254,405,321),(331,321,405,389)),
    23:((75,87,209,131),(75,131,209,170),
        (75,169,209,208),(75,208,209,249)),
    24:((75,316,174,368),(189,316,265,372),
        (75,366,174,427),(189,373,270,422)),
    26:((331,122,552,167),(331,166,552,211),
        (331,210,552,255),(331,254,552,300)),
    28:((329,499,550,701),),
}
