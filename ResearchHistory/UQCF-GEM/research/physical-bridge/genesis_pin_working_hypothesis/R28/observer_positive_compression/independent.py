import sympy as s
a,b,t,u,v=s.symbols('a b t u v',real=True)
M=s.Matrix([[1,a,0],[a,1,b],[0,b,1]])
lam=s.symbols('lambda')
assert s.expand(M.det()-(1-a*a-b*b))==0
assert s.expand(M.charpoly(lam).as_expr()-(lam-1)*((lam-1)**2-a*a-b*b))==0
assert M.subs({a:1/s.sqrt(2),b:1/s.sqrt(2)}).eigenvals()=={0:1,1:1,2:1}
assert M.subs({a:1,b:1}).eigenvals()=={1:1,1-s.sqrt(2):1,1+s.sqrt(2):1}
# Explicit Kraus/Gram factorization at rational boundary. Real-part map sends Hermitian PSD to real PSD.
V=s.Matrix([[1,0],[s.Rational(3,5),s.Rational(4,5)],[0,1]])
assert V*V.T==M.subs({a:s.Rational(3,5),b:s.Rational(4,5)})
# Offdiagonal support/diagonal argument uses rank-one (e_i+t e_j)(...)^T.
# Choi minor for general real Hermitian-output functional with real and imaginary coefficients.
z=(u+s.I*v)/2
C=s.Matrix([[0,z],[s.conjugate(z),0]])
assert s.simplify(C.det()+(u*u+v*v)/4)==0
# Missing-edge probe: orthogonal phases with equal real tridiagonal expectations.
p=s.Matrix([1,0,s.I])/s.sqrt(2); q=s.conjugate(p)
assert (p.H*q)[0]==0
A=s.Matrix([[1,a,0],[a,2,b],[0,b,3]])
assert s.simplify((p.H*A*p-q.H*A*q)[0])==0
print('8 independent symbolic checks; characteristic polynomial, exact optimum, Gram factor, CP obstruction, hidden phase')
