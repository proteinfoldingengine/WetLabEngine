import sympy as s
X=s.Matrix([[0,3,0],[3,0,4],[0,4,0]]);I=s.eye(3)
L=(5*I-X)/10; R=I-L; E=R; F=I/4+E/2
assert X.charpoly().as_expr()==s.Symbol('lambda')**3-25*s.Symbol('lambda')
J=s.Rational(3,4)*R
for a in [J,E-J,F-J,I-E-F+J]:
    assert a.is_positive_semidefinite
assert (E*F)[0,2]==s.Rational(3,50) and J[0,2]==0 and J[1,1]==s.Rational(3,8)
P0=I-X**2/25
assert P0[0,2]==-s.Rational(12,25) and P0.rank()==1
p,q,r,t=s.symbols('p q r t', real=True)
A=p*L+q*R;B=r*L+t*R;C=p*r*L+q*t*R
assert s.simplify((A*B-C)-(p-q)*(t-r)*L*R)==s.zeros(3)
print('Independent symbolic matrix check: eigenvalues, 4 positive atoms, ambient corner, middle projector, general product defect passed.')
