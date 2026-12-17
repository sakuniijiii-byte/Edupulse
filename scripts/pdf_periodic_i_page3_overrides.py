"""Periodic Table Exercise I PDF p.3 Q15–25, printed p.10 key."""
PERIODIC_I_PAGE3_KEYS = 'BBACBBCBDBB'
PERIODIC_I_PAGE3_STEMS = {
    16: 'Elements having an ns²np⁶ valence-shell configuration lie in:',
    17: ('X has configuration 1s²2s²2p⁶3s²3p⁵ and Z has configuration 1s²2s²2p⁵. '
         'What is the position of X with respect to Z in the periodic table?'),
    19: 'What is the electron configuration of the element in the 6th period and 14th group?',
    23: 'Which electron configuration represents a d-block element?',
    24: ('Select the correct match: P = ns²np⁴; Q = (n−1)d²ns²; '
         'R = (n−2)f⁷(n−1)d¹ns²; S = (n−1)d¹⁰ns²np⁵. '
         '(A) Group 17, p-block; (B) Group 4, d-block; '
         '(C) Group 16, p-block; (D) Group 3, f-block.'),
    25: 'Which of the following matches is incorrect?',
}
PERIODIC_I_PAGE3_OPTIONS = {
    16: {'A':'Group 0 and periods 1–7', 'B':'Group 18 and periods 2–6',
         'C':'Group 18 and periods 1–6', 'D':'All are correct'},
    19: {'A':'7s²7p²', 'B':'4f¹⁴5d¹⁰6s²6p²',
         'C':'5f¹⁴6d¹⁰7s²7p⁰', 'D':'4f¹⁴5d¹⁰6s²6p⁴'},
    23: {'A':'1s²2s²2p⁶3s²3p⁶3d¹⁰4s²4p⁶',
         'B':'1s²2s²2p⁶3s²3p⁶3d¹⁰4s²4p¹',
         'C':'1s²2s²2p⁶3s²3p⁶4s²',
         'D':'1s²2s²2p⁶3s²3p⁶3d¹⁰4s²'},
    25: {'A':'[Ar] 3d⁵4s¹ → 4th period, group 6',
         'B':'[Kr] 4d¹⁰ → 5th period, group 12',
         'C':'[Rn] 6d²7s² → 7th period, group 3',
         'D':'[Xe] 4f¹⁴5d²6s² → 6th period, group 4'},
}
