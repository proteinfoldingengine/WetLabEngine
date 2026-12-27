import sympy as s
from itertools import permutations
A,B,C,x,y,z=s.symbols('A B C x y z',real=True)
K=s.Matrix([[0,x,y],[-x,0,z],[-y,-z,0]])
H=s.diag(A,B,C)+s.I*K
assert s.expand(H.det()-(A*B*C-C*x*x-B*y*y-A*z*z))==0
t=s.symbols('t')
assert s.expand((s.I*K).charpoly(t).as_expr()-t*(t*t-x*x-y*y-z*z))==0
R=s.Matrix([[25,20,16],[20,25,20],[16,20,25]])/75
print('R eigenvalues:',R.eigenvals())
D=2*s.sqrt(33+12*s.sqrt(6))/25
print('diameter', D, D.evalf())
for p in permutations(range(3)):
 P=s.eye(3)[:,list(p)]
 assert (P*H*P.T).det().expand()==H.det().expand()
print('symbolic determinant, skew spectrum, six permutation controls passed')
