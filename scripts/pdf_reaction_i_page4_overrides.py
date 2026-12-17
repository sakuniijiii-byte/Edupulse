"""Reaction Mechanism Exercise I PDF p.4 Q25–34 and p.7 printed key."""
REACTION_I_PAGE4_KEYS = 'CACDACDBBC'
REACTION_I_PAGE4_STEMS = {
    26:'Compare the carbocations (a)–(d) shown below. Which relative-stability order is correct?',
    27:'Arrange the four labelled aromatic amines (I)–(IV) in decreasing basic strength.',
    28:'Which of the following carbanions is the most stable?',
    31:'Which of the four numbered stability comparisons shown below is incorrect?',
}
REACTION_I_PAGE4_OPTIONS = {
    25:{'A':'CH₃–Cl','B':'C₆H₅–CH₂–Cl','C':'CH₂=CH–Cl','D':'CH₂=CH–CH₂–Cl'},
    26:{'A':'d < b < c < a','B':'b < d < c < a','C':'d < b < a < c','D':'b < d < a < c'},
    27:{'A':'I > II > III > IV','B':'II > III > I > IV',
        'C':'IV > I > III > II','D':'IV > I > II > III'},
    28:{'A':'','B':'','C':'','D':''},
    31:{'A':'Comparison (1)','B':'Comparison (2)',
        'C':'Comparison (3)','D':'Comparison (4)'},
    32:{'A':'Delocalisation of σ electrons','B':'Delocalisation of π electrons',
        'C':'Migration of a hydrogen atom','D':'Migration of a proton'},
    33:{'A':'C₆H₅OH','B':'HCOOH','C':'C₂H₅OH','D':'CH₃C≡CH'},
    34:{'A':'','B':'','C':'','D':''},
}
# Each p.4 crop below was compared to the printed source. For Q26–27,
# (a)–(d) and (I)–(IV) are labels *inside the question*, not option labels.
REACTION_I_PAGE4_PANELS = {
    26: ((75,219,184,253),(181,219,282,253),(75,253,184,281),(189,253,282,281)),
    27: ((76,392,179,466),(188,392,283,466),(76,463,179,538),(188,463,283,538)),
    28: ((89,624,181,676),(203,624,284,676),(82,676,182,752),(195,676,284,752)),
    31: ((328,353,555,454),),
    34: ((347,680,430,714),(459,680,515,716),(347,716,430,754),(459,716,511,754)),
}
