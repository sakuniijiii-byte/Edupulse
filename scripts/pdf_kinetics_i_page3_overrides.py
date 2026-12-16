"""Chemical Kinetics Exercise I PDF p.3 Q10–19, printed p.11 key.

Q16–19's four complete data tables are retained as stem figures only; the
PDF-sorted table text must not be duplicated or fused into the prompt.
"""
KINETICS_I_PAGE3 = {
    10: (r'For gaseous reaction, rate = $k[A][B]$. If volume of container is reduced to '
         r'$\frac14$ of initial, then the rate of the reaction will be....... times of initial:-',
         [r'$\frac18$', '8', r'$\frac1{16}$', '16']),
    11: (r'$2A(g)+B(g)\rightarrow\mathrm{Product}$ is an elementary reaction. '
         'If pressure of both A and B is increased three times of the initial pressure, '
         'the rate of forward reaction will be ------ of the previous rate :-',
         ['9 times', '27 times', r'$\frac19$ times', r'$\frac1{27}$ times']),
    12: (r'The rate of certain hypothetical reaction $A+B+C\rightarrow\mathrm{products}$ is given by '
         r'$r=-\frac{d[A]}{dt}=K[A]^{1/2}[B]^{1/3}[C]^{1/4}$. The order of the reaction –',
         ['1', r'$\frac12$', '2', r'$\frac{13}{12}$']),
    13: ('Which of the following rate law has an overall order of 0.5 for reaction involving substances x,y and z ?',
         [r'$\mathrm{Rate}=K(C_x)(C_y)(C_z)$',
          r'$\mathrm{Rate}=K(C_x)^{0.5}(C_y)^{0.5}(C_z)^{0.5}$',
          r'$\mathrm{Rate}=K(C_x)^{1.5}(C_y)^{-1}(C_z)^0$',
          r'$\mathrm{Rate}=K(C_x)(C_z)^0/(C_y)^2$']),
    14: ('A chemical reaction involves two reacting species. The rate of reaction is directly proportional '
         'to square of the concentration of one of them and inversely proportional to the concentration '
         'of the other. The order of reaction is –',
         ['1', '2', 'Zero', 'Unpredictable']),
    15: (r'For the reaction $\mathrm{H_2(g)+Br_2(g)\rightarrow2HBr(g)}$, the experimental data '
         r'suggests, Rate = $K[\mathrm{H_2}][\mathrm{Br_2}]^{1/2}$. The order for this reaction is –',
         ['2', r'$1\frac12$', '1', r'$2\frac12$']),
    16: (r'Select the rate law that corresponds to the data shown for the following reaction '
         r'$A+B\rightarrow C$',
         [r'$\mathrm{Rate}=K[B]^3$', r'$\mathrm{Rate}=K[B]^4$',
          r'$\mathrm{Rate}=K[A][B]^3$', r'$\mathrm{Rate}=K[A]^2[B]^2$']),
    17: (r'Select the rate law that corresponds to data shown for the following reaction '
         r'$2A+B\rightarrow C+D$ :-',
         [r'$\mathrm{Rate}=K[A]^2[B]$', r'$\mathrm{Rate}=K[A][B]^2$',
          r'$\mathrm{Rate}=K[A][B]^3$', r'$\mathrm{Rate}=K[A][B]$']),
    18: (r'For a hypothetical reaction : $A+B\rightarrow C$ the following data were '
         'obtained in three different experiments :– The rate law will be :–',
         [r'$r=K[A]^2[B]$', r'$r=K[A][B]^2$',
          r'$r=K[A][B]$', 'None of these']),
    19: ('Calculate the order of the reaction w.r.t. A and B:',
         ['1 and 0', '1 and 1', '0 and 1', 'None']),
}
KINETICS_I_PAGE3_PRINTED_KEYS = 'DBDCABCBBA'
