"""Exact checks for the dependence and overlap-ratio note. Python 3 + SymPy."""
from itertools import combinations
from sympy import Matrix, I, Rational as Q, eye, symbols, Poly, oo, conjugate, re, im
E=list(combinations(range(4),2))
def herm(diag,upper):
    M=Matrix.diag(*diag)
    for (i,j),z in zip(E,upper):
        M[i,j]=z
        M[j,i]=conjugate(z)
    return M
# Elementary counterexample
D=[6,10,12,14]
for t in [0,Q(1,4)]:
    w=[k+t*s for k,s in enumerate([1,-1,0,0,-1,1],1)]
    L=herm(D,[-z for z in w])
    assert L*Matrix.ones(4,1)==Matrix.zeros(4,1)
    assert all(k>0 for k in w)
    sq=[Q(a*a,D[i]*D[j]) for a,(i,j) in zip(w,E)]
    assert all(a<b for a,b in zip(sq,sq[1:]))
    if t==0: base=sq
    else: assert (sq[0]/sq[2])/(base[0]/base[2])==Q(25,16)
    print('t',t,'squared magnitudes',sq)
# PR 377 original ray configuration
H=herm([0]*4,[w*I*(-1 if k==4 else 1) for k,w in enumerate(range(502,518,3))])
x=symbols('x',real=True)
S=1557699
f=Poly(x**4-S*x*x+606361230864,x)
assert ((x*eye(4)-H).det().expand()-f.as_expr()).expand()==0
assert f.count_roots(891,892)==1 and f.count_roots(892,oo)==0
assert f.discriminant()!=0
# K = B / (2*x^2*(2*x^2-S)) at x=d, where d is the largest root
B=((x*eye(4)-H)*(H**2-(S-x**2)*eye(4))).T.multiply_elementwise(x*eye(4)+H)
def nonzero_at_d(z):
    g=f.gcd(Poly(z.expand(),x))
    return g.count_roots(891,892)==0
assert all(nonzero_at_d(B[i,i]) for i in range(4))
assert all(nonzero_at_d(B[i,i]-B[j,j]) for i,j in E)
T=Matrix([[1,0,I,0,0],[0,1,0,I,0],[-1,-1,-I,-I,0],[-1,-1,0,0,I],[0,1,I,0,-I],[1,0,0,I,I]])
assert T.applyfunc(re).col_join(T.applyfunc(im)).rank()==5
dirs=[herm([0]*4,T[:,j]) for j in range(5)]
assert all(U*Matrix.ones(4,1)==Matrix.zeros(4,1) for U in dirs)
X=[B[i,j].expand() for i,j in E]
J=Matrix(6,6,lambda j,k: (2*re(conjugate(X[j])*T[j,k]) if k<5 else -re(X[j])**2-im(X[j])**2).expand())
det=J.det(method='domain-ge').expand()
assert nonzero_at_d(det)
print('Derivative determinant gcd with defining polynomial:',f.gcd(Poly(det,x)).as_expr())
# Five additional normalized rays in the occupied support.
V=eye(4)
C=[V[:,0]+V[:,1],V[:,0]+V[:,2],V[:,0]+I*V[:,1],V[:,0]+I*V[:,2],V[:,1]+I*V[:,2]]
A=Matrix([[(c.H*U*c)[0] for U in dirs] for c in C])
assert A.rank()==5
print('Added normalization constraints, successive ranks:',[A[:k,:].rank() for k in range(6)])
print('PASS')
