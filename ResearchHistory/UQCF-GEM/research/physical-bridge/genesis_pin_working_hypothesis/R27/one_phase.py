"""R27 single signed triangle. Exact arithmetic, no numerical decisions."""
from sympy import Matrix, diag, Rational as R, I, sqrt, expand, simplify, N, re, im
from itertools import permutations
r,a,b=R(31,36),sqrt(530)/24,sqrt(3490)/72
z=(136+I)/sqrt(18497)
G=Matrix([[1,r,a],[r,1,b*z],[a,b*z.conjugate(),1]])
assert G.det().simplify()>0 and 1-r*r>0
assert simplify(r*a*b*z-(R(2635,3888)+I*R(155,31104)))==0
T=diag(b,a,r)
A=(T*G.inv()*T).applyfunc(simplify)
P,Q,D=-re(A[0,1]),-re(A[0,2]),re(A[1,2])
U,V,W=-im(A[0,1]),im(A[0,2]),-im(A[1,2])
h,j=W-U,W-V
gap=simplify(sum(A)-1)
bound=simplify(gap/(2*(h+j)))
assert all(t>0 for t in [D,W,P-2*D-W,Q-2*D-W,h,j,gap,bound-R(567,10**7)])
print('P Q D U V W',P,Q,D,U,V,W)
print('gap, sine lower bound',N(gap,14),N(bound,14))
def phase(t):return expand((1+I*t)**2/(1+t*t))
p=phase(R(1,4096))
def sign(x):
    s=simplify(im(x))
    return 1 if s>0 else -1 if s<0 else 0
for X,Y,expected in [(1,z.conjugate(),(0,1,0)),(z,1,(1,0,0)),
                     (p.conjugate(),z.conjugate(),(-1,1,1)),
                     (z,p,(1,-1,1)),(z,z.conjugate(),(1,1,-1))]:
    v=Matrix([1,X,Y])
    q=simplify((v.H*A*v)[0])
    assert q<1 and simplify(X*X.conjugate())==simplify(Y*Y.conjugate())==1
    g=G.row_join(T*v).col_join((T*v).H.row_join(Matrix([[1]])))
    assert simplify(g.det()-G.det()*(1-q))==0
    signs=tuple(sign(g[i,k]*g[k,l]*g[l,i]) for i,k,l in [(0,1,3),(0,3,2),(1,2,3)])
    assert signs==expected
    print(signs,'1-q',N(1-q,10))
M=g.applyfunc(abs)
autos=[s for s in permutations(range(4)) if M.extract(s,s)==M]
assert len(autos)==4 and len({s[3] for s in autos})==4
print('edge-preserving relabelings',autos)
