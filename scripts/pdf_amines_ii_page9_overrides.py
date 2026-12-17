"""Source-checked Amines Exercise II PDF p.9 Q19–23 (printed key p.10)."""
AMINES_II_PAGE9 = {
    19: ('Which of the following is suitable to synthesize chlorobenzene?',
         [r'Phenol, $\mathrm{NaNO_2}$, HCl, CuCl', '', '',
          r'Benzene, $\mathrm{Cl_2}$, anhydrous $\mathrm{FeCl_3}$']),
    20: ('Match List I (amines) with List II ($pK_b$ values):\n'
         'List I: (a) N-methylmethanamine; (b) ammonia; '
         '(c) N-methylaniline; (d) benzenamine.\n'
         'List II: (i) 9.30; (ii) 9.38; (iii) 4.75; (iv) 3.27.\n'
         'Choose the correct answer:',
         ['(a)–(iv), (b)–(iii), (c)–(i), (d)–(ii)',
          '(a)–(iii), (b)–(iv), (c)–(i), (d)–(ii)',
          '(a)–(i), (b)–(iv), (c)–(iii), (d)–(ii)',
          '(a)–(iv), (b)–(ii), (c)–(i), (d)–(iii)']),
    21: ('The major product (P) formed in the following reaction sequence is:',
         ['', '', '', '']),
    22: ('Match List I (reactions) with List II (products formed):\n'
         'List I: (a) Gabriel synthesis; (b) Kolbe synthesis; '
         '(c) Williamson synthesis; (d) Etard reaction.\n'
         'List II: (i) benzaldehyde; (ii) ethers; '
         '(iii) primary amines; (iv) salicylic acid.\n'
         'Choose the correct answer:',
         ['(a)–(iii), (b)–(i), (c)–(ii), (d)–(iv)',
          '(a)–(ii), (b)–(iii), (c)–(i), (d)–(iv)',
          '(a)–(iv), (b)–(iii), (c)–(i), (d)–(ii)',
          '(a)–(iii), (b)–(iv), (c)–(ii), (d)–(i)']),
    23: ('The product formed from the following reaction sequence is:',
         ['', '', '', '']),
}
# Coordinates in PDF points, excluding printed option markers; Q19 B and C
# include their reagent text after the benzene/aniline artwork in one image.
AMINES_II_Q19_CHOICE_PANELS = [(90,119,164,152), (90,153,218,199)]
# Full nitrobenzene -> (P) sequence: Sn/HCl, acetylation, bromination, OH-.
AMINES_II_Q21_REACTION = (62,514,291,585)
