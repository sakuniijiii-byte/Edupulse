"""Printed Reaction Mechanism Exercise III pp.13–16, including dual-answer Q7."""
REACTION_III_PRINTED_KEYS = 'CBCACBA,BADCBDADDCADCCBCBDBCCBC'
REACTION_III_KEY_CELLS = tuple('A,B' if i == 7 else key for i,key in enumerate(REACTION_III_PRINTED_KEYS.replace('A,B','A'),1))
assert len(REACTION_III_KEY_CELLS) == 29
REACTION_III_STEMS = {
    1:'Consider statements (a)–(d) about carbocation stability shown below. Which are correct?',
    2:'Which labelled carbon of the aldehyde shown below has the most acidic hydrogen?',
    3:'As which species can the sp³-carbon hydrogen in cyclopentadiene be removed?',
    4:'Which of the following radicals is the most stable?',
    5:'Which of the following diagrams shows an incorrect electromeric effect?',
    6:'Which compound shown below exhibits tautomerism?',
    8:'Arrange compounds (I)–(IV) shown below in decreasing order of acidic strength.',
    9:'Arrange the free radicals (1)–(4) shown below in decreasing order of stability.',
    12:'For the two contributing structures I and II of vinyl alcohol shown below, which statement is correct?',
    13:'Which of the following shows a +E effect?',
    15:'Which cation has no resonance with a lone pair?',
    17:'Which order of acidity of the carboxylic-acid derivatives is correct?',
    20:'Arrange the stability of the carbanions (a)–(d) shown below.',
    21:'Arrange the basic strength of (a) CH₃–CH₂⁻, (b) CH₂=CH⁻ and (c) HC≡C⁻.',
    22:'Which one of the following compounds is most acidic?',
    23:'Given cyclohexanol (I), acetic acid (II), 2,4,6-trinitrophenol (III) and phenol (IV), arrange them in decreasing acidity.',
    25:'Which of the following species is not electrophilic in nature?',
    29:'Arrange the stability of the three tautomeric compounds (I)–(III) shown below.',
}
REACTION_III_OPTIONS = {
    2:{'A':'C₁–H','B':'C₂–H','C':'C₃–H','D':'C₄–H'},
    4:{c:'' for c in 'ABCD'}, 5:{c:'' for c in 'ABCD'},
    6:{c:'' for c in 'ABCD'}, 13:{c:'' for c in 'ABCD'},
    15:{c:'' for c in 'ABCD'}, 17:{c:'' for c in 'ABCD'},
    22:{c:'' for c in 'ABCD'}, 26:{c:'' for c in 'ABCD'},
    12:{'A':'I is more stable than II due to a complete octet.',
        'D':'Both statements (1) and (3).'},
    23:{'A':'III > IV > II > I','B':'III > II > IV > I',
        'C':'II > III > I > IV','D':'II > III > IV > I'},
    25:{'A':'BH₃','B':'H₃O⁺','C':'NO₂⁺','D':'Cl⁺'},
}
# All coordinates are PDF-space; q4/q5/q6/q13/q17/q22 are one whole
# numbered source alternative per A–D. All other panels are labelled stems.
REACTION_III_PANELS = {
    1:((75,121,292,265),),
    2:((74,414,248,468),),
    4:((75,645,175,704),(188,642,281,704),
       (75,698,179,749),(188,698,285,747)),
    5:((331,116,551,157),(331,152,551,183),
       (331,181,551,205),(331,207,551,233)),
    6:((330,276,441,335),(445,274,548,334),
       (330,335,441,396),(445,335,548,397)),
    8:((331,569,448,670),),
    9:((74,112,271,198),),
    12:((72,574,286,616),),
    13:((331,94,549,139),(331,142,549,185),
        (331,183,549,232),(331,230,549,275)),
    17:((75,109,224,180),(75,181,224,250),
        (75,252,224,323),(75,324,224,397)),
    20:((75,690,293,760),),
    22:((330,385,442,441),(445,390,545,441),
        (330,434,442,473),(445,440,545,471)),
    29:((331,240,445,409),),
}
