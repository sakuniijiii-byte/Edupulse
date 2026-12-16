"""Classification Exercise III PDF p.12 Q19–26, printed p.13 keys."""
CLASSIFICATION_III_PAGE12_KEYS = 'CDD DDAAA'.replace(' ', '')
CLASSIFICATION_III_PAGE12_PANELS = {
    20: (50, 270, 287, 423),   # whole A–D / X–W matching table
    22: (168, 623, 236, 662),  # complete branched acyl chloride
    26: (332, 586, 416, 645),  # complete alkene with all ethyl/propyl branches
}
CLASSIFICATION_III_PAGE12_STEMS = {
    20: 'Match structures A–D in Column I with common names X–W in Column II. Choose the correct code.',
    21: 'Which general molecular formula represents the homologous series of alkanols?',
    22: 'What is the IUPAC name of the compound shown below?',
    23: 'For CH₃(6)–CH(5)=CH(4)–CH₂(3)–C(2)≡CH(1), what is the hybridisation of carbons 1, 3 and 5, respectively?',
    26: 'What is the correct IUPAC name of the compound shown below?',
}
CLASSIFICATION_III_PAGE12_OPTIONS = {
    21: [
        '$\\mathrm{C_nH_{2n}O_2}$', '$\\mathrm{C_nH_{2n}O}$',
        '$\\mathrm{C_nH_{2n+1}O}$', '$\\mathrm{C_nH_{2n+2}O}$',
    ],
    23: [
        '$\\mathrm{sp},\\ \\mathrm{sp^2},\\ \\mathrm{sp^3}$',
        '$\\mathrm{sp^3},\\ \\mathrm{sp^2},\\ \\mathrm{sp}$',
        '$\\mathrm{sp^2},\\ \\mathrm{sp},\\ \\mathrm{sp^3}$',
        '$\\mathrm{sp},\\ \\mathrm{sp^3},\\ \\mathrm{sp^2}$',
    ],
}
