"""Basic Mathematics & Vectors PDF p.3 Q12–22, printed p.8 grid."""
PHYSICS_I_PAGE3_KEY = 'DDCDABDCDBB'
PHYSICS_I_PAGE3 = {
 12: (r'The frequency of a simple pendulum of length $\ell$ under gravity $g$ is $f=\frac{1}{2\pi}\sqrt{\frac g\ell}$. Which graph is a straight line?',
      [r'$f$ versus $\ell$',r'$f$ versus $\sqrt\ell$',r'$f^2$ versus $\ell$',r'$f^2$ versus $1/\ell$']),
 13: (r'Find the sum $1+\frac14+\frac1{16}+\frac1{64}+\cdots$:',
      [r'$\frac87$',r'$\frac65$',r'$\frac54$',r'$\frac43$']),
 14: ('For the two function machines shown, which input–output statement is correct?',
      [r'$z=2x+3$',r'$z=2(x+3)$',r'$z=\sqrt{2x+3}$',r'$z=\sqrt{2(x+3)}$']),
 15: ('Which of the following statements is false?',
      ['Mass, speed and energy are scalars','Momentum, force and torque are vectors',
       'Distance is a scalar while displacement is a vector',
       'A vector has only magnitude whereas a scalar has both magnitude and direction']),
 16: (r'If $\hat n$ is a unit vector in the direction of $\vec A$, then:',
      [r'$\hat n=\frac{\vec A}{|\vec A|}$',r'$\hat n=\vec A|\vec A|$',
       r'$\hat n=\frac{|\vec A|}{\vec A}$','None of the above']),
 17: ('A physical quantity which has a direction:',
      ['must be a vector','may be a vector','must be a scalar','none of the above']),
 18: ('Which physical quantity is an axial vector?', ['displacement','force','velocity','torque']),
 19: ('Forces which meet at one point but whose lines of action do not lie in one plane are called:',
      ['non-coplanar and non-concurrent forces','coplanar and non-concurrent forces',
       'non-coplanar and concurrent forces','coplanar and concurrent forces']),
 20: ('The direction of the angular velocity vector is:',
      ['Along the tangent of a circular path','Along the direction of the radius vector',
       'Opposite to the direction of the radius vector','Along the axis of rotation']),
 21: (r'Two vectors $\vec A$ and $\vec B$ lie in a plane, and $\vec C$ lies outside it. Their resultant $\vec A+\vec B+\vec C$:',
      ['can be zero','cannot be zero',r'lies in the plane containing $\vec A$ and $\vec B$',
       r'lies in the plane containing $\vec B$ and $\vec C$']),
 22: (r'In the diagram, $\vec R$ is the resultant of $\vec A$ and $\vec B$. If $R=B/\sqrt2$, find $\theta$:',
      [r'$30^\circ$',r'$45^\circ$',r'$60^\circ$',r'$75^\circ$']),
}
# One uninterrupted input→double/add→square-root→output diagram in the stem.
PHYSICS_I_Q14_MACHINE = (49, 409, 291, 454)
