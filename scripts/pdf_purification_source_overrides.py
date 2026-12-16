"""Source-PDF pp.2–5: all three Purification and Analysis exercises."""
PURIFICATION_PRINTED_KEYS = {1:'BCABDBDBCDBCBDAAAABABB',2:'ABCCABCA',3:'CBA'}
PURIFICATION_REPAIRS = {
 1: {
  2: {
    2: ('Distillation under reduced pressure is employed for',
        ['Benzene','Petrol','Glycerol','Organic compounds used in medicine']),
    3: ('The latest technique used for purification of organic compounds is',
        ['Chromatography','Vacuum distillation','Fractional distillation','Crystallisation']),
    4: ('In paper chromatography',
        ['Moving phase is liquid and stationary phase is solid',
         'Moving phase is liquid and stationary phase is liquid',
         'Moving phase is solid and stationary phase is solid',
         'Moving phase is solid and stationary phase is liquid']),
    11: ('Dumas method involves the determination of nitrogen content in '
         'the organic compound in form of',
         [r'$\mathrm{NH_3}$',r'$\mathrm{N_2}$','NaCN',r'$(\mathrm{NH_4})_2\mathrm{SO_4}$']),
  },
  3: {
   13: ('The percentage of sulphur in an organic compound whose 0.32g '
        r'produces 0.233g of $\mathrm{BaSO_4}$ [At.wt.Ba=137, S=32] is',
        ['1.0','10.0','23.5','32.1']),
   15: ('The compound formed in the positive test for nitrogen with the '
        'Lassaigne solution of an organic compound is -',
        [r'$\mathrm{Fe_4[Fe(CN)_6]_3}$',r'$\mathrm{Na_3[Fe(CN)_6]}$',
         r'$\mathrm{Fe(CN)_3}$',r'$\mathrm{Na_4[Fe(CN)_5)NOS]}$']),
   17: ("Kjeldahl's method cannot be used to estimate nitrogen for which of the following compounds?",
        [r'$\mathrm{C_6H_5NO_2}$',r'$\mathrm{C_6H_5NH_2}$',
         r'$\mathrm{CH_3CH_2{-}C{\equiv}N}$',
         r'$\mathrm{NH_2{-}C(=O){-}NH_2}$']),
   19: ('In Carius method, halogen containing organic compound is heated '
        'with fuming nitric acid in the presence of :',
        [r'$\mathrm{HNO_3}$',r'$\mathrm{AgNO_3}$',r'$\mathrm{CuSO_4}$',r'$\mathrm{BaSO_4}$']),
   20: ('In Carius method of estimation of halogen. 0.45 g of an organic '
        'compound gave 0.36 g of AgBr. Find out the percentage of bromine '
        'in the compound.\n'
        r'(Molar masses : AgBr = $188\ \mathrm{g\ mol^{-1}}$: Br = '
        r'$80\ \mathrm{g\ mol^{-1}}$)',
        ['34.04%','40.04%','36.03%','38.04%']),
   22: ("Compound that will give positive Lassaigne's test for both nitrogen and halogen is",
        [r'$\mathrm{N_2H_4.HCl}$',r'$\mathrm{CH_3NH_2.HCl}$',
         r'$\mathrm{NH_4Cl}$',r'$\mathrm{NH_2OH.HCl}$']),
  },
 },
 2: {
  4: {
   1: ("In the Kjeldahl's method for estimation of nitrogen present in a soil sample, "
       'ammonia evolved from 0.75 g of sample neutralized 10 mL of '
       r'1 M $\mathrm{H_2SO_4}$. The percentage of nitrogen in the soil is:',
       ['37.33','45.33','35.33','43.33']),
   3: ('The most suitable method of separation of 1 : 1 mixture of ortho '
       'and para-nitrophenols is :',
       ['Chromatography','Crystallisation','Steam distillation','Sublimation']),
   4: ('Paper chromatography is an example of:',
       ['Column chromatography','Adsorption chromatography',
        'Partition chromatography','Thin layer chromatography']),
   7: ('Match List-I with List-II :\n'
       'List-I | List-II\n'
       '(a) Separation of aniline-water mixture | (i) Fractional distillation\n'
       '(b) Separation of aniline-chloroform mixture | (ii) Distillation under reduced pressure\n'
       '(c) Separation of glycerol from spent-lye | (iii) Distillation\n'
       '(d) Separation of different fractions of crude oil | (iv) Steam distillation\n'
       'Choose the correct answer from the options given below :',
       ['(a)-(iv), (b)-(i), (c)-(iii), (d)-(ii)',
        '(a)-(iv), (b)-(ii), (c)-(iii), (d)-(i)',
        '(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)',
        '(a)-(i), (b)-(iii), (c)-(ii), (d)-(iv)']),
   8: ('Match List-I with List-II\n'
       'List-I (Mixtures/Sample) | List-II (Technique used for purification)\n'
       '(A) Glycerol from spent lye | (I) Steam distillation\n'
       '(B) Chloroform + Aniline | (II) Fractional distillation\n'
       '(C) Fractions of crude oil | (III) Distillation under reduced pressure\n'
       '(D) Aniline + Water | (IV) Distillation\n'
       'Choose the correct answer from the options given below :',
       ['(A)-(III), (B)-(IV),(C)-(II),(D)-(I)',
        '(A)-(IV), (B)-(II),(C)-(I),(D)-(III)',
        '(A)-(I), (B)-(II),(C)-(III),(D)-(IV)',
        '(A)-(I), (B)-(III),(C)-(II),(D)-(IV)']),
  },
 },
 3: {
  5: {
   1: ('An organic compound contains carbon, hydrogen and oxygen. Its '
       'elemental analysis gave C, 38.71% and H, 9.67%. The empirical '
       'formula of the compound would be :-',
       ['CHO',r'$\mathrm{CH_4O}$',r'$\mathrm{CH_3O}$',r'$\mathrm{CH_2O}$']),
   3: ("The Lassaigne's extract is boiled with conc. "
       r'$\mathrm{HNO_3}$ while testing for the halogens. By doing so it :-',
       [r'decomposes $\mathrm{Na_2S}$ and NaCN, if formed',
        'helps in the precipitation of AgCl',
        'increases the solubility product of AgCl',
        r'increases the concentration of $\mathrm{NO_3^-}$ ions']),
  },
 },
}
PURIFICATION_EX2_Q6_AZO_PANEL = (347,107,442,145)
