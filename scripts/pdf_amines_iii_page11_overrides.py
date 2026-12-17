"""Amines Exercise III PDF p.11 Q1–8, compared with printed p.16 key."""
AMINES_III_PRINTED_KEY_ROWS = ('DCDBBCCADCACDAC', 'BDDACDACAADCDAB', 'BDBACACDC')
AMINES_III_PAGE11 = {
  1: ('In the reaction sequence shown below, identify A:',
      [r'$\mathrm{CH_3COOH}$',r'$\mathrm{CH_3CH_2CH_2COOH}$','',r'$\mathrm{CH_3CH_2COOH}$']),
  2: ('The final product C obtained in the following reaction is:', ['', '', '', '']),
  3: ('Identify A, B and C respectively in the following reaction sequence:',
      ['Ethane amine, methane nitrile and diethyl amine',
       'Carbyl amino ethane, ethane amine and primary amine',
       'Ethyl isocyanide, ethyl amine and methyl isocyanate',
       'Carbylamino ethane, ethanamine and ethyl methyl amine']),
  4: ('In the reaction sequence shown below, B and C are respectively:',
      ['Benzoic acid + aniline','Phthalic acid + ethylamine',
       'Phthalic acid + aniline','Benzoic acid + ethylamine']),
  5: ('The end-product in the following reaction sequence would be:',
      ['Ethyl cyanide','Ethyl amine','Methyl amine','Acetamide']),
  6: ('A compound of molecular mass 180 g/mol is acetylated to give a '
      'compound of molecular mass 390 g/mol. How many amino groups are in the compound?',
      ['2','4','5','6']),
  7: ('Which of the following tests can be used to identify a primary amino '
      'group in an organic compound?',
      ['Iodoform test',"Victor Meyer's test",'Carbylamine reaction',
       "Libermann's reaction"]),
  8: ('Which of the following reactions does not give only a primary amine?',
      ['', '', '', '']),
}
# PDF point bounds: complete reaction rows, then Q2's four whole molecules
# in A–D order. The printed option-number markers lie outside these crops.
AMINES_III_Q1_REACTION = (76,102,291,126)
AMINES_III_Q2_PANELS = [(77,306,285,379),
  (90,382,173,456),(204,382,279,456),
  (90,456,173,529),(204,456,282,529)]
AMINES_III_Q3_REACTION = (72,553,295,603)
AMINES_III_Q5_REACTION = (329,288,526,311)
AMINES_III_Q8_CHOICE_PANELS = [(346,617,450,638), (346,638,453,659),
                               (345,659,485,694), (346,694,490,755)]
