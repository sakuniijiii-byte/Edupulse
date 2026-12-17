"""Reaction Mechanism Exercise I PDF p.6 Q45–52 and p.7 printed keys."""
REACTION_I_PAGE6_KEYS = 'ABDDBCDB'
REACTION_I_PAGE6_STEMS = {
    45:'Order the acidic strengths of the four labelled compounds (A)–(D) shown below.',
    49:'Which printed order of decreasing basic strength is correct?',
    51:'Which of the following is not aromatic?',
}
REACTION_I_PAGE6_OPTIONS = {
    45:{'A':'C > D > B > A','B':'D > C > B > A',
        'C':'A > B > C > D','D':'B > A > C > D'},
    49:{'A':'','B':'','C':'','D':''},
    50:{'A':'−OH shows +M and −I effects',
        'B':'−OH does not show hindrance',
        'C':'Resonance increases electron density at the ortho and para positions',
        'D':'Inductive effect decreases electron density at the meta position'},
    51:{'A':'','B':'','C':'','D':''},
}
# Source crops: four complete acid compounds in the stem, four whole basicity
# rankings in separate choice cards and four independent cyclic structures.
REACTION_I_PAGE6_PANELS = {
    45:((75,105.5,171,174),(189,105.5,280,174),
        (75,174,176,242),(189,174,280,242)),
    49:((330,88.5,483,155),(330,154,483,222),
        (330,221,483,289),(330,290,483,362)),
    51:((330,536,394,585),(442,536,512,585),
        (330,584,394,629),(442,584,501,628)),
}
