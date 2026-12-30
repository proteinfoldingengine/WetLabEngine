"""F16 / Q02-R28-PARTICIPATION-FRONTIER. Exact controls, Python 3 + SymPy."""
import sympy as s
from itertools import combinations
assert __debug__
Q=s.Rational
x,y,a,z=s.symbols('x y a z', real=True)
def block(b,t):
    return s.Matrix([[1,b],[b,t]])
assert block(a*z,y).det()==y-a**2*z**2
# Six rational unit-direction parameters, including the two endpoints.
U=[(1,0),(Q(12,13),Q(5,13)),(Q(4,5),Q(3,5)),
   (Q(3,5),Q(4,5)),(Q(5,13),Q(12,13)),(0,1)]
rays=[s.Matrix([c,d,1])/s.sqrt(2) for c,d in U]
assert all(v.dot(v)==1 for v in rays)
assert all(0<u.dot(v)<1 for u,v in combinations(rays,2))
assert s.Matrix.hstack(*rays).rank()==3
S=s.diag(1+x,1+2*x-y,1)
for (c,d),v in zip(U,rays):
    assert s.expand(2*(v.dot(S*v)-1)-x-d*d*(x-y))==0
print('Six distinct nonorthogonal rays, spanning score block, score identities PASS')
def witness(k,b,t,upper=True):
    zz=[t]+[t**(2**i) for i in range(1,k)]
    f=b*b*t**(2**k) if upper else t
    blocks=[block(zz[i-1],zz[i]) for i in range(1,k)]+[block(b*zz[-1],f)]
    assert all(M.det()>=0 for M in blocks)
    first=[1+t,1+2*t-f,1,t-f,1-t]
    C=8+2*k
    pad=C-sum(first)-sum(M.trace() for M in blocks)
    assert min(first)>=0 and pad>=1
    rho=s.diag(*first,*blocks,pad)/C
    assert rho.trace()==1
    scores=[s.factor(v.dot(rho[:3,:3]*v)-Q(1,C)) for v in rays]
    assert scores[0]==t/(2*C)
    assert scores[-1]==(2*t-f)/(2*C)
    if t:
        assert scores[-1]/scores[0]==(2-b*b*t**(2**k-1) if upper else 1)
        if f<t:
            assert len(set(scores))==6
    else:
        assert set(scores)=={0}
    return rho
for k in range(1,5):
    for b in [0,Q(1,2),1]:
        for t in [s.Integer(0),Q(1,8),Q(1,2),s.Integer(1)]:
            for upper in [True,False]:
                witness(k,b,t,upper)
            if t:
                f=b*b*t**(2**k)
                assert block(b*t**(2**(k-1)),f-t/1000).det()<0
        if k>=2:
            R=witness(k,b,s.Integer(0))
            T=witness(k,b,Q(1,2))
            assert R*T!=T*R
    print('k =',k,'power =',2**k,'both endpoints, trace, PSD blocks and below-bound rejection PASS')
# A, B rank-one, nonorthogonal. Admix e1 with a little e0.
A=s.diag(1,0,0)
v=s.Matrix([1,1,0])/s.sqrt(2)
B=v*v.T
for n in (3,10,100):
    r=s.diag(Q(1,n),1-Q(1,n),0)
    assert (r*B).trace()/(r*A).trace()==Q(n,2)
print('Unrestricted rank-one ratios 3/2, 5, 50 PASS')
