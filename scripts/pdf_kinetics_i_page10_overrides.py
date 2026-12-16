"""Chemical Kinetics Exercise I PDF p.10 Q94–101; printed key on p.11.

Q97's existing four complete graph crops already follow printed choices (1)–(4).
Their axis labels are in the images, so the extracted option text must be empty.
"""
KINETICS_I_PAGE10 = {
    94: ('For a reaction in which case the activation energies of forward and reverse '
         'reactions are equal :–',
         [r'$\Delta H=0$', r'$\Delta S=0$', 'The order is zero', 'There is no catalyst']),
    95: ('The energy of activation of a forward reaction is 50 kcal. The energy of '
         'activation of its backward reaction is :–',
         ['Equal to 50 kcal.', 'Greater than 50 kcal.', 'Less than 50 kcal.',
          'Either greater or less than 50 kcal.']),
    96: (r'An exothermic reaction $X\rightarrow Y$ has an activation energy '
         r'$30\,\mathrm{kJ\,mol^{-1}}$. If energy change ($\Delta H$) during the '
         'reaction is –20 kJ, then the activation energy for the reverse reaction is :–',
         ['10 kJ', '20 kJ', '50 kJ', '–30 kJ']),
    97: ('Which of the following plot is in accordance with the arrhenius equation :–',
         ['', '', '', '']),
    98: ('The rate of reaction increases with increase in temperature because :–',
         ['Collision is increased', 'Energy of products decreases',
          r'Fraction of molecules possessing energy $\geq E_{\mathrm{Th}}$ '
          '(Threshold energy) increases',
          'Mechanism of a reaction is changed']),
    99: (r'For a certain gaseous reaction, rise of temperature from $25^\circ\mathrm C$ '
         r'to $35^\circ\mathrm C$ doubles the rate of reaction. What is the value '
         'of activation energy :–',
         [r'$\dfrac{10}{2.303R\times298\times308}$',
          r'$\dfrac{2.303\times10}{298\times308R}$',
          r'$\dfrac{0.693R\times10}{290\times308}$',
          r'$\dfrac{0.693R\times298\times308}{10}$']),
    100: ('For producing the effective collisions, the colliding molecules must possess :–',
          ['A certain minimum amount of energy',
           'Energy equal to or greater than threshold energy',
           'Proper orientation',
           'Threshold energy as well as proper orientation of collision']),
    101: ('The half life for a reaction ............ of temperature :–',
          ['Independent', 'Increases with increase', 'Decreases with increase',
           'Increases or decreases with increase']),
}
KINETICS_I_PAGE10_PRINTED_KEYS = 'ADCCCDDC'
