"""Reaction Mechanism Exercise I PDF p.3 Q12–24, printed p.7 answer cells."""
REACTION_I_PAGE3_KEYS = 'CDCBABCDBCDCD'
REACTION_I_PAGE3_STEMS = {
    18:'Which of the following acids has the lowest pKₐ?',
    20:('Order the acids by decreasing strength: (a) NO₂CH₂COOH; '
        '(b) NC–CH₂COOH; (c) CCl₃COOH; (d) CHCl₂COOH.'),
    23:'Which resonating structure of vinyl chloride is least stable?',
}
REACTION_I_PAGE3_OPTIONS = {
    12: {'A':'CH₂FCOOH', 'B':'CH₂ClCOOH', 'C':'CH₃COOH', 'D':'HCOOH'},
    14: {'A':'−OH', 'B':'−OCH₃', 'C':'−CH₃', 'D':'−Cl'},
    15: {'A':'CH₃CH₂CHClCOOH', 'B':'CH₃CH₂CCl₂COOH',
         'C':'CH₃CHClCH₂COOH', 'D':'CH₂ClCH₂CH₂COOH'},
    16: {'A':'CH₃CH₂CH(Cl)CO₂H', 'B':'ClCH₂CH₂CH₂COOH',
         'C':'CH₃COOH', 'D':'HCOOH'},
    18: {'A':'CH₃–CH(Cl)–COOH', 'B':'Cl–CH₂–CH₂–COOH',
         'C':'CCl₃COOH', 'D':'CHCl₂COOH'},
    20: {'A':'a > b > c > d', 'B':'c > d > a > b',
         'C':'b > a > d > c', 'D':'c > a > b > d'},
    22: {'A':'', 'B':'', 'C':'', 'D':''},
    23: {'A':r'$\mathrm{CH_2=CH-}\overset{\cdot\cdot}{\mathrm{Cl}}:$',
         'B':r'$^{-}\mathrm{CH_2-CH=Cl}^{+}$',
         'C':r'$^{-}\mathrm{CH_2-CH}^{+}\mathrm{-Cl}$',
         'D':'All have equal stability'},
}
# Four complete p.3 acid-choice structures, one per A–D card (no adjacent row).
REACTION_I_Q22_PANELS = ((348,391,451,417),(348,419,451,446),
                         (347,449,451,474),(347,477,451,503))
