"""Alcohols I final pages 5–6, Q29–39 and the complete p.6 answer grid.

The publisher prints Q29 choice (1)'s lower branch as CH (not CH3),
and Q32 choice (3) as (C2H5)2O → O. Keep their actual diagrams.
"""
ALCOHOLS_I_PAGE5 = {
  29: (r'$\mathrm{CH_3{-}CH(OH){-}CH_3}'
       r'\xrightarrow{\mathrm{PBr_3}}X'
       r'\xrightarrow{\mathrm{Mg/ether}}Y'
       r'\xrightarrow{\mathrm{H_2O/H^+}}\mathrm{Product}$. '
       'The final product is:',
       ['', r'$\mathrm{CH_3CH_2CH_2OH}$', '', r'$\mathrm{CH_3CH_2CH_3}$']),
  30: ('In the reaction sequence '
       r'$A\xrightarrow{\mathrm{HBr}}B'
       r'\xrightarrow{\mathrm{C_2H_5ONa}}\mathrm{Ethoxyethane}$, '
       'A and B are:',
       [r'$\mathrm{C_2H_6,\ C_2H_5Br}$',r'$\mathrm{CH_4,\ CH_3Br}$',
        r'$\mathrm{CH_2{=}CH_2,\ C_2H_5Br}$',r'$\mathrm{CH{\equiv}CH,\ CH_2{=}CHBr}$']),
  31: (r'$\mathrm{CH_3CH_2OH+PhCH_2OH}'
       r'\xrightarrow[140^\circ\mathrm C]{\mathrm{H^+}}$. '
       'Which of the following is not obtained?',
       [r'$\mathrm{CH_3CH_2{-}O{-}CH_2CH_3}$',
        r'$\mathrm{PhCH_2{-}O{-}CH_2Ph}$',
        r'$\mathrm{PhCH_2{-}O{-}CH_2CH_3}$',
        r'$\mathrm{PhCH_2{-}O{-}CH_2{-}O{-}CH_3}$']),
  34: ('A student tried two reactions for preparing tert-butyl ethyl ether, '
       'as shown below. Which reaction will give better yield of tert butyl ether?',
       ['Only I', 'Only II', 'Both I & II', 'Neither I nor II']),
}
ALCOHOLS_I_PAGE6 = {
  38: ('In the Williamson synthesis of ethers given by the general equation '
       r'$\mathrm{R{-}X+R\prime ONa\longrightarrow R{-}O{-}R\prime}$, '
       'the yield from R–X follows the sequence:',
       [r'$\mathrm{CH_3X}>1^\circ>2^\circ>3^\circ$',
        r'$\mathrm{CH_3X}<1^\circ<2^\circ<3^\circ$',
        r'$\mathrm{CH_3X}<1^\circ<2^\circ>3^\circ$',
        r'$\mathrm{CH_3X}>1^\circ<2^\circ<3^\circ$']),
}
# A single intact labelled pair of preparative reactions, PDF p.5.
ALCOHOLS_I_Q34_STEM = (304, 234, 522, 350)
