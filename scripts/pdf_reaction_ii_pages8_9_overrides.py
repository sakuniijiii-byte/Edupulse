"""Printed Reaction Mechanism Exercise II pp.8–9 Q1–14, with p.12 key."""
REACTION_II_PAGE8_9_KEYS = 'BBACCB' + 'D' + 'ACDACCC'
REACTION_II_PAGE8_9_STEMS = {
    1:'In which of the following compounds will C–Cl bond ionisation give the most stable carbonium ion?',
    2:'Consider compounds (I)–(III) shown below. Hyperconjugation occurs in:',
    3:'Given compounds (I)–(III) shown below, arrange the enthalpy of hydrogenation in order:',
    4:'Which of the compounds (I)–(III) shown below can exhibit tautomerism?',
    6:'Arrange Kᵦ for the four compounds (i)–(iv) shown below:',
    9:'Which among the molecules I–III shown below can exhibit tautomerism?',
    10:'What is the order of carboxylic acid strengths for compounds I–III shown below?',
    12:'Which one of the following compounds is most acidic?',
    13:'Arrange the basic strength of compounds I–III shown below in increasing order:',
}
REACTION_II_PAGE8_9_OPTIONS = {
    1:{c:'' for c in 'ABCD'}, 12:{c:'' for c in 'ABCD'},
    8:{'D':('Arylamines are generally more basic than alkylamines because '
            'the nitrogen atom in arylamines is sp-hybridized.')},
}
# Whole source panels replace interleaved fragments and retain the original
# (I)–(III)/(i)–(iv) labels; Q1/Q12 are individual labelled answer choices.
REACTION_II_PAGE8_9_PANELS = {
    1:((75,151,182,196),(187,139,282,197),(75,197,182,241),(187,204,282,241)),
    2:((70,284,280,358),),
    3:((49,450,288,523),),
    4:((84,647,282,730),),
    6:((331,273,535,350),),
    9:((73,388,287,466),),
    10:((72,590,296,664),),
    12:((330,220,397,286),(444,220,505,293),
        (330,295,434,374),(444,294,505,369)),
    13:((329,421,515,491),),
}
