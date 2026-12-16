"""Redox Reactions Exercise I printed PDF p.5 Q53–66, p.7 answer grid."""
REDOX_I_PAGE5_PRINTED_KEYS = 'CAACBBBBDACCAA'
REDOX_I_PAGE5_REPAIRS = {
 53: (r'In the reaction : $\mathrm{A^{-n_2}}+x\mathrm{e^-}'
      r'\rightarrow\mathrm{A^{-n_1}}$, here x will be',
      [r'$n_1+n_2$', r'$n_2-n_1$', r'$n_1-n_2$', r'$-n_1-n_2$']),
 54: ('What would be the equivalent weight of the reductant in the reaction :\n'
      r'$\mathrm{[Fe(CN)_6]^{3-}}+\mathrm{H_2O_2}+2\mathrm{OH^-}'
      r'\rightarrow2\mathrm{[Fe(CN)_6]^{4-}}+2\mathrm{H_2O}+\mathrm{O_2}$' '\n'
      '[Given : Fe = 56, C = 12, N = 14, O = 16, H = 1]',
      ['17', '212', '34', '32']),
 55: (r'Equivalent weight of $\mathrm{FeC_2O_4}$ in the change : '
      r'$\mathrm{FeC_2O_4}\rightarrow\mathrm{Fe^{3+}}+\mathrm{CO_2}$ is :',
      ['M/3', 'M/6', 'M/2', 'M/1']),
 56: (r'The number of mole of oxalate ions oxidised by one mole of '
      r'$\mathrm{MnO_4^-}$ is :', ['1/5', '2/5', '5/2', '5']),
 57: (r'In a reaction 4 mole of electrons are transferred to one mole of '
      r'$\mathrm{HNO_3}$ when it acts as an oxidant. The possible reduction product is :',
      [r'(1/2) mole $\mathrm{N_2}$', r'(1/2) mole $\mathrm{N_2O}$',
       r'1 mole of $\mathrm{NO_2}$', r'1 mole $\mathrm{NH_3}$']),
 58: (r'The equivalent weight of $\mathrm{MnSO_4}$ is half of its '
      r'molecular weight when it is converted to :-',
      [r'$\mathrm{Mn_2O_3}$', r'$\mathrm{MnO_2}$',
       r'$\mathrm{MnO_4^-}$', r'$\mathrm{MnO_4^{2-}}$']),
 59: (r'In the following change, $3\mathrm{Fe}+4\mathrm{H_2O}'
      r'\rightarrow\mathrm{Fe_3O_4}+4\mathrm{H_2}$. '
      'If the atomic weight of iron is 56, then its equivalent weight will be :-',
      ['42', '21', '63', '84']),
 60: (r'$\mathrm{Cr_2O_7^{2-}}+\mathrm{I^-}+\mathrm{H^+}'
      r'\rightarrow\mathrm{Cr^{3+}}+\mathrm{I_2}+\mathrm{H_2O}$' '\n'
      'The equivalent weight of the reductant in the above equation is :– '
      '(At. wt. of Cr=52, I=127)', ['26', '127', '63.5', '10.4']),
 61: (r'How many moles of $\mathrm{KMnO_4}$ are reduced by 1 mole '
      'of ferrous oxalate in acidic medium:-',
      [r'$\frac15$', r'$\frac53$', r'$\frac13$', r'$\frac35$']),
 62: ('Which one of the following is a redox reaction ?',
      [r'$\mathrm{H_2}+\mathrm{Br_2}\rightarrow2\mathrm{HBr}$',
       r'$2\mathrm{NaCl}+\mathrm{H_2SO_4}\rightarrow\mathrm{Na_2SO_4}+2\mathrm{HCl}$',
       r'$\mathrm{HCl}+\mathrm{AgNO_3}\rightarrow\mathrm{AgCl}+\mathrm{HNO_3}$',
       r'$\mathrm{NaOH}+\mathrm{HCl}\rightarrow\mathrm{NaCl}+\mathrm{H_2O}$']),
 63: ('Which of the following is not a redox change ?',
      [r'$2\mathrm{H_2S}+\mathrm{SO_2}\rightarrow2\mathrm{H_2O}+3\mathrm{S}$',
       r'$2\mathrm{BaO}+\mathrm{O_2}\rightarrow2\mathrm{BaO_2}$',
       r'$\mathrm{BaO_2}+\mathrm{H_2SO_4}\rightarrow\mathrm{BaSO_4}+\mathrm{H_2O_2}$',
       r'$2\mathrm{KClO_3}\rightarrow2\mathrm{KCl}+3\mathrm{O_2}$']),
 64: (r'In the reaction, $\mathrm{Cl_2}+\mathrm{OH^-}'
      r'\rightarrow\mathrm{Cl^-}+\mathrm{ClO_4^-}+\mathrm{H_2O}$, chlorine is :',
      ['Oxidised', 'Reduced', 'Oxidised as well as reduced', 'Neither oxidised nor reduced']),
 65: ('Which is a redox reaction :',
      [r'$2\mathrm{CuI_2}\rightarrow\mathrm{CuI}+\mathrm{I_2}$',
       r'$\mathrm{NaCl}+\mathrm{AgNO_3}\rightarrow\mathrm{AgCl}+\mathrm{NaNO_3}$',
       r'$\mathrm{NH_4Cl}+\mathrm{NaOH}\rightarrow\mathrm{NH_3}+\mathrm{NaCl}+\mathrm{H_2O}$',
       r'$\mathrm{Cr_2(SO_4)_3}+6\mathrm{KOH}'
       r'\rightarrow2\mathrm{Cr(OH)_3}+3\mathrm{K_2SO_4}$']),
 66: ('Which of the following example does not represent disproportionation -',
      [r'$\mathrm{MnO_2}+4\mathrm{HCl}\rightarrow'
       r'\mathrm{MnCl_2}+\mathrm{Cl_2}+2\mathrm{H_2O}$',
       r'$2\mathrm{H_2O_2}\rightarrow2\mathrm{H_2O}+\mathrm{O_2}$',
       r'$4\mathrm{KClO_3}\rightarrow3\mathrm{KClO_4}+\mathrm{KCl}$',
       r'$3\mathrm{Cl_2}+6\mathrm{NaOH}\rightarrow'
       r'5\mathrm{NaCl}+\mathrm{NaClO_3}+3\mathrm{H_2O}$']),
}
