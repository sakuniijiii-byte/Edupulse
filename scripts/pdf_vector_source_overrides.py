"""PDF-page-reviewed Physics vector transcriptions.

The publisher prints vector arrows, hats and fraction baselines as separately
positioned glyphs. Sorted PDF text leaves them orphaned and changes the math.
These overrides are copied from the printed pages (Exercise I pp. 3–8,
Exercise II p. 9, Exercise III p. 10), not inferred from the answer keys.
The original extraction remains in each question's source_transcription.
Values are (stem, four choices); None preserves existing PDF-checked choices.
"""

VECTOR_SOURCE_OVERRIDES = {
    (1, 16): (
        r'If $\hat n$ is a unit vector in the direction of the vector $\vec A$, then :-',
        [r'$\hat n=\frac{\vec A}{|\vec A|}$',
         r'$\hat n=\vec A|\vec A|$',
         r'$\hat n=\frac{|\vec A|}{\vec A}$',
         'None of the above'],
    ),
    (1, 21): (
        'Two vectors $\\vec A$ and $\\vec B$ lie in a plane, another vector '
        '$\\vec C$ lies outside this plane, then the resultant of these three '
        'vectors i.e. $\\vec A+\\vec B+\\vec C$ :',
        ['can be zero', 'cannot be zero',
         'lies in the plane containing $\\vec A$ & $\\vec B$',
         'lies in the plane containing $\\vec B$ & $\\vec C$'],
    ),
    (1, 22): (
        'In vector diagram shown in figure where $\\vec R$ is the resultant '
        'of vectors $\\vec A$ and $\\vec B$. If $R=\\frac{B}{\\sqrt2}$, '
        'then value of angle $\\theta$ is :',
        [r'$30^\circ$', r'$45^\circ$', r'$60^\circ$', r'$75^\circ$'],
    ),
    (1, 23): (
        'The resultant of $\\vec A$ and $\\vec B$ makes an angle $\\alpha$ '
        'with $\\vec A$ and $\\beta$ with $\\vec B$, then :',
        [r'$\alpha<\beta$', r'$\alpha<\beta$ if $A<B$',
         r'$\alpha<\beta$ if $A>B$', r'$\alpha<\beta$ if $A=B$'],
    ),
    (1, 24): (
        'Two vectors $\\vec A$ and $\\vec B$ are such that '
        '$\\vec A+\\vec B=\\vec C$ and $A^2+B^2=C^2$. '
        'Which of the following statements, is correct ?',
        ['$\\vec A$ is parallel to $\\vec B$',
         '$\\vec A$ is anti-parallel to $\\vec B$',
         '$\\vec A$ is perpendicular to $\\vec B$',
         '$\\vec A$ and $\\vec B$ are equal in magnitude'],
    ),
    (1, 34): (
        'If $\\vec A+\\vec B=\\vec C$ and $A+B=C$, then the angle '
        'between $\\vec A$ and $\\vec B$ is :',
        ['0', r'$\frac\pi4$', r'$\frac\pi2$', r'$\pi$'],
    ),
    (1, 35): (
        'The resultant of $\\vec A$ & $\\vec B$ is $\\vec R_1$. '
        'On reversing the vector $\\vec B$, the resultant becomes '
        '$\\vec R_2$. What is the value of $R_1^2+R_2^2$?',
        [r'$A^2+B^2$', r'$A^2-B^2$', r'$2(A^2+B^2)$', r'$2(A^2-B^2)$'],
    ),
    (1, 36): (
        'Given that $\\vec P+\\vec Q=\\vec P-\\vec Q$. This can be true when:',
        [r'$\vec P=\vec Q$', r'$\vec Q=\vec 0$',
         'Neither $\\vec P$ nor $\\vec Q$ is a null vector',
         '$\\vec P$ is perpendicular to $\\vec Q$'],
    ),
    (1, 38): (
        'The vectors $\\vec A$ and $\\vec B$ are such that '
        '$|\\vec A+\\vec B|=|\\vec A-\\vec B|$. '
        'The angle between vectors $\\vec A$ and $\\vec B$ is -',
        [r'$90^\circ$', r'$60^\circ$', r'$75^\circ$', r'$45^\circ$'],
    ),
    (1, 39): (
        'If vectors $\\vec A$ and $\\vec B$ are such that '
        '$|\\vec A+\\vec B|=|\\vec A|=|\\vec B|$, then '
        '$|\\vec A-\\vec B|$ may be equated to', None,
    ),
    (1, 43): (
        "If a unit vector is represented by $0.5\\hat i-0.8\\hat j+c\\hat k$ "
        "then the value of 'c' is :",
        ['1', r'$\sqrt{0.11}$', r'$\sqrt{0.01}$', r'$\sqrt{0.39}$'],
    ),
    (1, 44): (
        'Vector $\\vec P$ makes angles $\\alpha$, $\\beta$ & $\\gamma$ '
        'with the X, Y and Z axes respectively, then '
        '$\\sin^2\\alpha+\\sin^2\\beta+\\sin^2\\gamma=$',
        ['0', '1', '2', '3'],
    ),
    (1, 45): (
        'The direction cosines of a vector $\\hat i+\\hat j+\\sqrt2\\hat k$ are :-',
        [r'$\frac12,\ \frac12,\ 1$',
         r'$\frac1{\sqrt2},\ \frac1{\sqrt2},\ \frac12$',
         r'$\frac12,\ \frac12,\ \frac1{\sqrt2}$',
         r'$\frac1{\sqrt2},\ \frac1{\sqrt2},\ \frac1{\sqrt2}$'],
    ),
    (1, 46): ('The unit vector along $\\hat i+\\hat j$ is :', None),
    (1, 47): (
        'The unit vector parallel to the resultant of the vectors '
        '$\\vec A=4\\hat i+3\\hat j+6\\hat k$ and '
        '$\\vec B=-\\hat i+3\\hat j-8\\hat k$ is :',
        [r'$\frac17[3\hat i+6\hat j-2\hat k]$',
         r'$\frac17[3\hat i+6\hat j+2\hat k]$',
         r'$\frac1{49}[3\hat i+6\hat j+2\hat k]$',
         r'$\frac1{49}[3\hat i+6\hat j-2\hat k]$'],
    ),
    (1, 48): (
        'If $\\vec A+\\vec B$ is a unit vector along x-axis and '
        '$\\vec A=\\hat i-\\hat j+\\hat k$, then what is $\\vec B$?',
        [r'$\hat j+\hat k$', r'$\hat j-\hat k$',
         r'$\hat i+\hat j+\hat k$', r'$\hat i+\hat j-\hat k$'],
    ),
    (1, 51): (
        'What is the angle between $\\vec A$ and the resultant of '
        '$(\\vec A+\\vec B)$ and $(\\vec A-\\vec B)$ ?',
        [r'$0^\circ$', r'$\tan^{-1}\left(\frac AB\right)$',
         r'$\tan^{-1}\left(\frac BA\right)$',
         r'$\tan^{-1}\left(\frac{A-B}{A+B}\right)$'],
    ),
    (1, 52): (
        'If $\\hat n=a\\hat i+b\\hat j$ is perpendicular to the vector '
        '$(\\hat i+\\hat j)$, then the value of a and b may be :',
        ['1, 0', '–2, 0', '3, 0', r'$\frac1{\sqrt2},\ -\frac1{\sqrt2}$'],
    ),
    (1, 53): (
        'Given that $A=B$. What is the angle between '
        '$(\\vec A+\\vec B)$ and $(\\vec A-\\vec B)$ ?',
        [r'$30^\circ$', r'$60^\circ$', r'$90^\circ$', r'$180^\circ$'],
    ),
    (1, 55): (
        'The magnitudes of vectors $\\vec A$, $\\vec B$ and $\\vec C$ '
        'are respectively 12, 5 and 13 units and '
        '$\\vec A+\\vec B=\\vec C$, then the angle between '
        '$\\vec A$ and $\\vec B$ is :',
        ['0', r'$\pi/3$', r'$\pi/2$', r'$\pi/4$'],
    ),
    (1, 56): (
        'If vectors $\\vec P$, $\\vec Q$ and $\\vec R$ have magnitudes '
        '5, 12 and 13 units and $\\vec P+\\vec Q=\\vec R$, '
        'the angle between $\\vec Q$ and $\\vec R$ is :', None,
    ),
    (1, 57): (
        'A vector perpendicular to $(4\\hat i-3\\hat j)$ may be :',
        [r'$4\hat i+3\hat j$', r'$7\hat k$',
         r'$6\hat i$', r'$3\hat i-4\hat j$'],
    ),
    (1, 58): (
        'A force $(3\\hat i+2\\hat j)\\,\\mathrm N$ displaces an object '
        'through a distance $(2\\hat i-3\\hat j)\\,\\mathrm m$. '
        'The work $(W=\\vec F\\cdot\\vec S)$ done is:',
        ['zero', '12 J', '5 J', '13 J'],
    ),
    (1, 59): (
        'If $\\vec P\\cdot\\vec Q=PQ$, then angle between '
        '$\\vec P$ and $\\vec Q$ is :',
        [r'$0^\circ$', r'$30^\circ$', r'$45^\circ$', r'$60^\circ$'],
    ),
    (1, 60): (
        'The resultant of $\\vec A$ and $\\vec B$ is perpendicular to '
        '$\\vec A$. What is the angle between $\\vec A$ and $\\vec B$ ?',
        [r'$\cos^{-1}(A/B)$', r'$\cos^{-1}(-A/B)$',
         r'$\sin^{-1}(A/B)$', r'$\sin^{-1}(-A/B)$'],
    ),
    (1, 61): (
        'What is the component of $(3\\hat i+4\\hat j)$ along '
        '$(\\hat i+\\hat j)$ ?', None,
    ),
    (1, 62): (
        'The vector $\\vec B=5\\hat i+2\\hat j-S\\hat k$ is perpendicular '
        'to the vector $\\vec A=3\\hat i+\\hat j+2\\hat k$ if $S=$',
        ['1', '4.7', '6.3', '8.5'],
    ),
    (1, 63): (
        'What is the projection of $\\vec A$ on $\\vec B$ ?', None,
    ),
    (1, 65): (
        'The angle between the two vectors '
        '$\\vec A=3\\hat i+4\\hat j+5\\hat k$ and '
        '$\\vec B=3\\hat i+4\\hat j-5\\hat k$ will be :',
        ['zero', r'$180^\circ$', r'$90^\circ$', r'$45^\circ$'],
    ),
    (1, 66): (
        'Let $\\vec A=\\hat i A\\cos\\theta+\\hat j A\\sin\\theta$, '
        'be any vector. Another vector $\\vec B$ which is normal to '
        '$\\vec A$ is :',
        [r'$\hat i B\cos\theta+\hat j B\sin\theta$',
         r'$\hat i B\sin\theta+\hat j B\cos\theta$',
         r'$\hat i B\sin\theta-\hat j B\cos\theta$',
         r'$\hat i A\cos\theta-\hat j A\sin\theta$'],
    ),
    (1, 67): (
        'The vector $\\vec P=a\\hat i+a\\hat j+3\\hat k$ and '
        '$\\vec Q=a\\hat i-2\\hat j-\\hat k$ are perpendicular to '
        'each other. The positive value of a is :',
        ['3', '2', '1', 'zero'],
    ),
    (1, 68): (
        'A force $\\vec F=(3\\hat i+4\\hat j)\\,\\mathrm N$ acts on a '
        'body and displaces it by $\\vec S=(3\\hat i+4\\hat j)\\,\\mathrm m$. '
        'The work done $(W=\\vec F\\cdot\\vec S)$ by the force is :',
        ['10J', '12J', '19J', '25J'],
    ),
    (1, 69): ('What is the projection of $3\\hat i+4\\hat k$ on the y-axis ?',
              ['3', '4', '5', 'zero']),
    (1, 70): (
        'If a vector $(2\\hat i+3\\hat j+8\\hat k)$ is perpendicular to '
        'the vector $(4\\hat j-4\\hat i+\\alpha\\hat k)$, '
        'then the value of $\\alpha$ is :',
        ['–1', '1/2', '–1/2', '1'],
    ),
    (1, 71): (
        'If $\\vec A=3\\hat i+4\\hat j$ and '
        '$\\vec B=6\\hat i+8\\hat j$ and A and B are the magnitudes '
        'of $\\vec A$ and $\\vec B$, then which of the following is not true ?',
        [r'$\vec A\times\vec B=\vec0$', r'$\frac AB=\frac12$',
         r'$\vec A\cdot\vec B=48$', r'$A=5$'],
    ),
    (1, 72): (
        'A vector $\\vec F_1$ is along the positive X-axis. If its vector '
        'product with another vector $\\vec F_2$ is zero then '
        '$\\vec F_2$ may be :-',
        [r'$4\hat j$', r'$-(\hat i+\hat j)$',
         r'$(\hat i+\hat k)$', r'$-4\hat i$'],
    ),
    (1, 73): (
        'If $\\hat i$, $\\hat j$ and $\\hat k$ are unit vectors along '
        'X, Y & Z axis respectively, then tick the wrong statement :',
        [r'$\hat i\cdot\hat i=1$', r'$\hat i\times\hat j=\hat k$',
         r'$\hat i\cdot\hat j=0$', r'$\hat i\times\hat k=-\hat i$'],
    ),
    (1, 74): (
        'Two vectors $\\vec P$ and $\\vec Q$ are inclined to each other '
        'at angle $\\theta$. Which of the following is the unit vector '
        'perpendicular to $\\vec P$ and $\\vec Q$ ?', None,
    ),
    (1, 75): (
        'The magnitude of the vector product of two vectors '
        '$\\vec A$ and $\\vec B$ may not be :',
        ['Greater than AB', 'Less than AB', 'Equal to AB', 'Equal to zero'],
    ),
    (1, 76): (
        'If $\\vec P\\times\\vec Q=\\vec R$, then which of the following '
        'statements is not true ?',
        [r'$\vec R\perp\vec P$', r'$\vec R\perp\vec Q$',
         r'$\vec R\perp(\vec P+\vec Q)$',
         r'$\vec R\perp(\vec P\times\vec Q)$'],
    ),
    (1, 77): (
        'Which of the following vector identities is false ?',
        [r'$\vec P+\vec Q=\vec Q+\vec P$',
         r'$\vec P+\vec Q=\vec Q\times\vec P$',
         r'$\vec P\cdot\vec Q=\vec Q\cdot\vec P$',
         r'$\vec P\times\vec Q\ne\vec Q\times\vec P$'],
    ),
    (1, 78): (
        'What is the value of $(\\vec A+\\vec B)\\cdot'
        '(\\vec A\\times\\vec B)$ ?',
        ['0', r'$A^2-B^2$', r'$A^2+B^2+2AB$', 'none of these'],
    ),
    (1, 79): (
        'If $\\vec A\\times\\vec B=\\vec0$ and '
        '$\\vec B\\times\\vec C=\\vec0$, then the angle '
        'between $\\vec A$ and $\\vec C$ may be :',
        ['zero', r'$\frac\pi4$', r'$\frac\pi2$', 'None'],
    ),
    (1, 80): (
        'If the vectors $(\\hat i+\\hat j+\\hat k)$ and $3\\hat i$ '
        'form two sides of a triangle, then area of the triangle is :',
        [r'$\sqrt3$ unit', r'$2\sqrt3$ unit',
         r'$\frac3{\sqrt2}$ unit', r'$3\sqrt2$ unit'],
    ),
    (1, 81): (
        'For a body, angular velocity '
        '$\\vec\\omega=\\hat i-2\\hat j+3\\hat k$ and radius vector '
        '$\\vec r=\\hat i+\\hat j+\\hat k$, then its velocity '
        '$(\\vec v=\\vec\\omega\\times\\vec r)$ is:',
        [r'$-5\hat i+2\hat j+3\hat k$',
         r'$-5\hat i+2\hat j-3\hat k$',
         r'$-5\hat i-2\hat j+3\hat k$',
         r'$-5\hat i-2\hat j-3\hat k$'],
    ),
    (1, 82): (
        'Area of a parallelogram, whose diagonals are '
        '$3\\hat i+\\hat j-2\\hat k$ and '
        '$\\hat i-3\\hat j+4\\hat k$ will be :',
        ['14 unit', r'$5\sqrt3$ unit',
         r'$10\sqrt3$ unit', r'$20\sqrt3$ unit'],
    ),
    (1, 83): (
        'The angle between vectors $(\\vec A\\times\\vec B)$ and '
        '$(\\vec B\\times\\vec A)$ is:',
        [r'$\pi$ rad', r'$\frac\pi2$ rad', r'$\frac\pi4$ rad', 'zero'],
    ),
    (1, 84): (
        'A vector $\\vec A$ points vertically upward and $\\vec B$ '
        'points towards north. The vector product '
        '$\\vec A\\times\\vec B$ is',
        ['zero', 'along west', 'along east', 'vertically downward'],
    ),
    (1, 85): (
        'If $|\\vec A\\times\\vec B|=|\\vec A\\cdot\\vec B|$, '
        'then the angle between $\\vec A$ and $\\vec B$ will be :',
        [r'$30^\circ$', r'$45^\circ$', r'$60^\circ$', r'$75^\circ$'],
    ),
    (1, 86): (
        'If $|\\vec A\\times\\vec B|=\\sqrt3\\,\\vec A\\cdot\\vec B$, '
        'then the value of $|\\vec A+\\vec B|$ is :',
        [r'$\left(A^2+B^2+\frac{AB}{\sqrt3}\right)^{1/2}$',
         r'$A+B$', r'$(A^2+B^2+\sqrt3 AB)^{1/2}$',
         r'$(A^2+B^2+AB)^{1/2}$'],
    ),
    (1, 87): (
        'Two vectors $\\vec A$ and $\\vec B$ are such that '
        '$\\vec A+\\vec B=\\vec A-\\vec B$. '
        'Then select incorrect atternative',
        [r'$\vec A\cdot\vec B=0$', r'$\vec A\times\vec B=\vec0$',
         r'$\vec A=\vec0$', r'$\vec B=\vec0$'],
    ),
    (1, 88): (
        'If three vectors satisfy the relation '
        '$\\vec A\\cdot\\vec B=0$ and $\\vec A\\cdot\\vec C=0$, '
        'then $\\vec A$ can be parallel to',
        [r'$\vec C$', r'$\vec B$',
         r'$\vec B\times\vec C$', r'$\vec B\cdot\vec C$'],
    ),
    (2, 3): (
        'A particle moving with velocity $\\vec V$ is acted by three '
        'forces shown by the vector triangle PQR. The velocity of the '
        'particle will :',
        ['increase', 'decrease', 'remain constant',
         'change according to the smallest force $\\overrightarrow{QR}$'],
    ),
    (2, 5): (
        'Two adjacent side of a parallelogram are represented by the two '
        'vectors $3\\hat i+4\\hat j+5\\hat k$ and '
        '$\\hat i-\\hat j-\\hat k$. The area of parallelogram is',
        [r'$\sqrt{74}$', r'$\sqrt{94}$', r'$\sqrt{104}$', r'$\sqrt{114}$'],
    ),
    (3, 7): (
        'Given that $\\vec A+\\vec B+\\vec C=\\vec0$. Out of these three '
        'vectors two are equal in magnitude and the magnitude of the third '
        'vector is $\\sqrt2$ times that of either of the two having equal '
        'magnitude. Then the angles between vectors are :',
        [r'$30^\circ,\ 60^\circ,\ 90^\circ$',
         r'$45^\circ,\ 45^\circ,\ 90^\circ$',
         r'$45^\circ,\ 60^\circ,\ 90^\circ$',
         r'$90^\circ,\ 135^\circ,\ 135^\circ$'],
    ),
    (3, 8): (
        'The resultant of two vectors $\\vec P$ and $\\vec Q$ is '
        '$\\vec R$. If $\\vec Q$ is doubled then the new resultant '
        'vector is perpendicular to $\\vec P$. Then $R$ is equal to :', None,
    ),
    (3, 9): (
        'Given that $P=Q=R$. If $\\vec P+\\vec Q=\\vec R$ then the angle '
        'between $\\vec P$ & $\\vec R$ is $\\theta_1$. If '
        '$\\vec P+\\vec Q+\\vec R=\\vec0$ then the angle between '
        '$\\vec P$ & $\\vec R$ is $\\theta_2$. What is the relation '
        'between $\\theta_1$ and $\\theta_2$ ?',
        [r'$\theta_1=\theta_2$', r'$\theta_1=\frac{\theta_2}{2}$',
         r'$\theta_1=2\theta_2$', 'None of the above'],
    ),
    (3, 11): (
        'A unit radial vector $\\hat r$ makes angles of $\\alpha=30^\\circ$ '
        'relative to the x-axis, $\\beta=60^\\circ$ relative to the '
        'y-axis, and $\\gamma=90^\\circ$ relative to the z-axis. '
        'The vector $\\hat r$ can be written as :', None,
    ),
}
