from sympy import Matrix, Rational, eye, sqrt, zeros
X=Matrix([[0,1,0],[1,0,1],[0,1,0]])
E=(2*eye(3)+X)/4
F=(E+eye(3))/2
assert E!=F and E*F==F*E and (E*F)[0,2]==Rational(1,32)
assert min(E.eigenvals())>0 and max(F.eigenvals())<1
I=eye(3)
rays=[Matrix([1,0,0]),Matrix([3,4,0]),Matrix([3,-4,0]),Matrix([0,4,3]),Matrix([0,4,-3])]
P=[v*v.T/(v.dot(v)) for v in rays]
D=Matrix.diag(0,1,0)
assert sum(P,zeros(3))==Matrix.diag(43,64,18)/25
assert P[1]*D!=D*P[1] and (I-2*D)**2==I
assert all((A*B)[0,2]==0 for A in [I,D,*P] for B in [I,D,*P] if A*B==B*A)
print("PASS distinct commuting unsharp effect gives 1/32; commuting sharp generators remain tridiagonal")
