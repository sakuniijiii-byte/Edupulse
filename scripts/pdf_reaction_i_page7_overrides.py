"""Reaction Mechanism Exercise I PDF p.7 Q53–58 and complete 58-cell key."""
REACTION_I_PAGE7_KEYS = 'DBBDDD'
REACTION_I_PRINTED_KEY = ('BCBCCBCAABD' 'CDCBABCDBCDCD' 'CACDACDBBC'
                          'DBABACDDCD' 'ABDDBCDB' + REACTION_I_PAGE7_KEYS)
REACTION_I_PAGE7_STEMS = {
    55:'Which alkene shown below is most stable?',
    56:'Which of the following compounds undergoes maximum enolisation?',
    58:'For which compound is tautomerism not observed?',
}
REACTION_I_PAGE7_OPTIONS = {
    55:{'A':'H₂C=CH₂','B':'','C':'','D':''},
    56:{'A':'CH₃–C(=O)–CH₃','B':'','C':'','D':''},
    58:{'A':'CH₃–C(=O)–CH₃','B':'Ph–CH=CH–OH','C':'CH₃–NO₂','D':''},
}
# Q55's complete propene/1-butene/branched-alkene choices and Q56's
# full beta-dicarbonyls/cyclohexadienone; answer numbers occur inside crop.
REACTION_I_PAGE7_PANELS = {
    55:((75,323.5,184,359),(75,362.5,190,398),(75,399,197,449)),
    56:((331,152,440,187),(331,186,449,224),(331,223,403,257)),
}
