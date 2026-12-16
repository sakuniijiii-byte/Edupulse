"""Amines Exercise I PDF p.4 Q24–35, source-checked against p.5 key."""
AMINES_I_PAGE4 = {
  24: ('Acetanilide when treated with bromine in acetic acid mainly gives:',
       ['o-Bromoacetanilide', 'N-Bromoacetanilide',
        'p-Bromoacetanilide', 'm-Bromoacetanilide']),
  25: (r'Aromatic nitriles ($\mathrm{ArCN}$) are not prepared by reaction',
       [r'$\mathrm{ArX+KCN}$', r'$\mathrm{ArN_2^{+}+CuCN}$',
        r'$\mathrm{ArCONH_2+P_2O_5}$', r'$\mathrm{ArCONH_2+SOCl_2}$']),
  26: ('Aniline in a set of reactions yielded end product D. '
       'The structure of product D would be:',
       [r'$\mathrm{C_6H_5CH_2OH}$',r'$\mathrm{C_6H_5CH_2NH_2}$',
        r'$\mathrm{C_6H_5NHOH}$',r'$\mathrm{C_6H_5NHCH_2CH_3}$']),
  27: (r'$\phi-X\xrightarrow{\mathrm{NaNO_2/HCl}}\mathrm{C_6H_5N_2Cl}'
       r'\xrightarrow[\Delta]{\mathrm{Water}}\phi-Y$. '
       'In the above sequence X and Y are:',
       ['o-, p- and m-directing', 'o-, p- and o-, p-directing',
        'm and m directing', 'm and o, p directing']),
  28: ('Which of the following compound gives an explosive on decarboxylation?',
       ['2,4,6-Trinitrobenzoic acid','2,4-Dimethylbenzoic acid',
        'o-Aminobenzoic acid','o-Hydroxybenzoic acid']),
  29: (r'$\mathrm{(CH_3)_3C{-}NC}\xrightarrow{\mathrm{reduction}}?$ ',
       ['', '', '', 'None']),
  30: ('Reaction of RCN with sodium and alcohol leads to the formation of:',
       [r'$\mathrm{RCONH_2}$',r'$\mathrm{RCOO^{-}NH_4^{+}}$',
        r'$\mathrm{RCH_2NH_2}$',r'$\mathrm{R(CH_2)_3NH_2}$']),
  31: (r'$\mathrm{C_6H_5NO_2}\xrightarrow{\mathrm{Sn/HCl}}A'
       r'\xrightarrow[0^\circ\mathrm C]{\mathrm{NaNO_2/HCl}}B$. '
       'Benzene from B is suitably obtained by using:',
       ['Ethanol',r'$\mathrm{H_3PO_2}$','Both the above','Methanol']),
  32: ('Which reagent is used to get iodobenzene from benzene diazonium '
       r'hydrogen sulphate $[\mathrm{C_6H_5N_2HSO_4}]$?',
       [r'$\mathrm{CuBr},\ \Delta$',r'$\mathrm{Cu}$ powder + HI',
        r'$\mathrm{KI},\ \Delta$','None']),
  33: ('Which of the following is used as a solvent in the Friedel–Crafts reaction?',
       ['Toluene','Nitrobenzene','Benzene','Aniline']),
  34: ("In Sandmeyer's reaction, the –N=N–X group of diazonium salt is replaced by:",
       ['Halide group','Nitro group','–OH group',r'$\mathrm{-NHNH_2}$ group']),
  35: ('Which of the following when heated with KOH and primary amine gives '
       'carbylamine test?',
       [r'$\mathrm{CHCl_3}$',r'$\mathrm{CH_2Cl_2}$',
        r'$\mathrm{CH_3OH}$',r'$\mathrm{CCl_4}$']),
}
# PDF p.4 geometry. Each answer crop excludes its numerical marker and
# includes all upper AND lower methyl substituents.
AMINES_I_Q26_REACTION_PANEL = (77,355,262,421)
AMINES_I_Q29_PANELS = [(347,114,444,162), (347,163,444,211),
                      (347,211,448,257)]
