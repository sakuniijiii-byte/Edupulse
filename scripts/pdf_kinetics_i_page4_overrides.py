"""Chemical Kinetics Exercise I PDF p.4 Q20–31 and p.11 printed key.

Q20's complete rate-data table is a stem figure, not duplicated extracted text.
The printed Q30 key is retained without inferring order from stoichiometry.
"""
KINETICS_I_PAGE4 = {
    20: (r'For a chemical reaction $A+B\rightarrow\mathrm{product}$, the order is one with respect '
         'to each A and B. Value of x and y from the given data is :–',
         ['0.20, 0.80', '0.80, 0.40', '0.80, 0.20', '0.40, 0.20']),
    21: (r'The rate law for the single step reaction $2A+B\rightarrow2C$, is given by –',
         [r'$\mathrm{Rate}=K[A][B]$', r'$\mathrm{Rate}=K[A]^2[B]$',
          r'$\mathrm{Rate}=K[2A][B]$', r'$\mathrm{Rate}=K[A]^2[B]^0$']),
    22: (r'For a reaction of the type $A+B\rightarrow\mathrm{products}$, it is observed that '
         'doubling the concentration of A causes the reaction rate to increase four times but '
         'doubling the amount of B does not effect the rate. The rate equation is –',
         [r'$\mathrm{Rate}=K[A][B]$', r'$\mathrm{Rate}=K[A]^2$',
          r'$\mathrm{Rate}=K[A]^2[B]$', r'$\mathrm{Rate}=K[A]^2[B]^2$']),
    23: ('Point out incorrect statement.',
         ['Rate law is an experimental value', 'Law of mass action is a theoretical proposal',
          'Rate law is more informative than law of mass action for developing mechanism',
          'Rate law is always different from the expression of law of mass action.']),
    24: (r'For an elementary process $2X+Y\rightarrow Z+W$, the molecularity is –',
         ['2', '1', '3', 'Unpredictable']),
    25: (r'For a reaction $A+B\rightarrow\mathrm{products}$, the rate of the reaction was doubled '
         'when the concentration of A was doubled, the rate was again doubled when the concentration '
         'of both A & B were doubled the order of the reaction with respect to A & B are:–',
         ['1, 1', '2, 0', '1, 0', '0, 1']),
    26: (r'For the reaction $A+B\rightarrow\mathrm{products}$, it is found that the order w.r.t. A '
         r'is 1 and the order w.r.t. B is $\frac12$. When the concentration of both A and B are '
         'increased four times, the rate will increase by a factor of :–',
         ['16', '8', '6', '4']),
    27: (r'The rate law for a reaction $A+B\rightarrow\mathrm{product}$ is '
         r'$\mathrm{rate}=K[A]^1[B]^2$. Then which one of the following statement is false :–',
         ['If [B] is kept constant while [A] is doubled, the reaction will proceed twice as fast',
          'If [A] is kept constant while [B] is reduced to one quarter, the rate will be halved',
          'If [A] and [B] are both doubled, the reaction will proceed 8 times as fast',
          'This is a third order reaction']),
    28: (r'For a chemical reaction $A\rightarrow B$, the rate of reaction doubles when the '
         'concentration of A is increased 8 times. The order of reaction w.r.t. A is :–',
         ['3', r'$\frac12$', r'$\frac13$', 'Zero']),
    29: ('The rate constant of a first order reaction depends on the :–',
         ['Concentration of the reactant', 'Concentration of the product', 'Time', 'Temperature']),
    30: (r'Consider the following reaction, $\mathrm{KClO_3}+6\mathrm{FeSO_4}+3\mathrm{H_2SO_4}'
         r'\rightarrow\mathrm{KCl}+3\mathrm{Fe_2(SO_4)_3}+3\mathrm{H_2O}$. '
         'Which of the statements regarding this reaction is incorrect?',
         ['It is a complex reaction', 'It is a tenth order reaction',
          'It is completed in several steps', 'Order of this reaction can be determined experimentally']),
    31: (r'Following mechanism has been proposed for a reaction $2A+B\rightarrow D+E$. '
         r'$A+B\rightarrow C+D$ .........(slow); $A+C\rightarrow E$ .........(fast). '
         'The rate law expression for the reaction is –',
         [r'$r=K[A]^2[B]$', r'$r=K[A][B]$', r'$r=K[A]^2$', r'$r=K[A][C]$']),
}
KINETICS_I_PAGE4_PRINTED_KEYS = 'CBBDCCBBCDBB'
