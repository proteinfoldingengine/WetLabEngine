"""Deterministic symbolic checks for Q02-LOOP-R. No sampling."""
from itertools import combinations
import sympy as s

if not __debug__:
    raise RuntimeError("Assertions required")
I, Q, M, diag, eye = s.I, s.Rational, s.Matrix, s.diag, s.eye
x = s.Symbol("x", real=True)

def clean(A):
    return A.applyfunc(lambda z: s.simplify(s.expand_complex(z)))

def sq(z):
    return s.simplify(s.expand_complex(z*z.conjugate()))

def char(A):
    return s.factor((x*eye(A.rows)-A).det(method='berkowitz'))

p = [Q(8,9), Q(1,24), Q(5,72)]
S = diag(*p)
F = M([[1,1,1,1],[1,1,I,I],[I,-I,I,-I]])
G = clean(F.H*S*F)
# Conjugate 13 after aligning row zero, then undo that gauge.
H = G.copy()
H[1,3] = s.cancel(G[1,3].conjugate()*G[0,3]/G[0,3].conjugate())
H[3,1] = H[1,3].conjugate()
d = Q(295,21710592)
assert G.det()==0 and s.simplify(H.det())==d
# The signed phases relative to gauge row 0 are +/- atan(1/136).
for A,signs in [(G,[1,-1,-1]),(H,[1,1,-1])]:
    for (i,j),sign in zip([(1,2),(1,3),(2,3)],signs):
        b=s.expand_complex(A[0,i]*A[i,j]*A[j,0])
        assert s.re(b)>0 and s.im(b)/s.re(b)==Q(sign,136)
assert s.im(G[0,1]*G[1,2]*G[2,0])==Q(155,31104)
for A in (G,H):
    assert A==A.H
    assert len({A[i,i] for i in range(4)})==1 and A[0,0]==1
    assert all(s.simplify(A[:i,:i].det())>0 for i in (1,2,3))
    for i,j,k in combinations(range(4),3):
        assert s.simplify(A.extract([i,j,k],[i,j,k]).det())==Q(5,243)
    for i in range(4):
        assert sorted(sq(A[i,j]) for j in range(4) if j!=i)==sorted([Q(31,36)**2,Q(530,576),Q(3490,5184)])
    minors = [char(A.minor_submatrix(i,i)) for i in range(4)]
    assert all(s.simplify(v-minors[0])==0 for v in minors)
    assert s.discriminant(char(A),x)>0

for a in (s.S.One,Q(1,2)):
    L,T = [eye(4)+a*(A-eye(4)) for A in (G,H)]
    assert (L.rank(),T.rank())==((3,4) if a==1 else (4,4))
    for k in range(1,4):
        for J in combinations(range(4),k):
            assert s.simplify(L.extract(J,J).det()-T.extract(J,J).det())==0
    assert s.simplify(char(T)-char(L)-a**4*d)==0
    gamma=(1-a)/4+a*(67+s.sqrt(4105))/144
    assert s.simplify(char(L).subs(x,4*gamma))==0 and gamma>Q(1,2)
    # Exact strict bracket of the largest T eigenvalue by Sylvester's criterion.
    lower=gamma-a*Q(79,10**9)
    upper=gamma-a*Q(77,10**9)
    assert s.simplify(char(T).subs(x,4*lower))<0
    B=4*upper*eye(4)-T
    assert all(s.simplify(B[:i,:i].det())>0 for i in range(1,5))
    bound=(2*gamma-1)*s.sqrt(4*a*Q(77,10**9)/(3*gamma))
    assert bound > (Q(27553,10**8) if a==1 else Q(4765,10**8))
    print("scale",a,"ranks",L.rank(),T.rank(),"14 matching proper minors")
    print("gamma G",gamma.evalf(13),"gamma H between",lower.evalf(13),upper.evalf(13))
    print("forced max distance from each reference >",s.floor(bound*10**8)/s.Float(10**8))

# Anchor construction in one E=3, R=4 space, rows correspond to E.
eta=Q(59,89344)
assert s.simplify(H.det()/G[:3,:3].det())==eta
z=clean((F[:,:3].H*S).inv()*H[:3,3])
assert [sq(v) for v in z]==[1-eta/p[0],1,1]
def diagonal_flag(y):
    return diag(*[s.sqrt(p[i])*y[i] for i in range(3)]).row_join(s.zeros(3,1))
flags=[diagonal_flag(F[:,i]) for i in range(4)]
alt=diagonal_flag(z)
alt[0,3]=s.sqrt(eta)
flags.append(alt)
K=clean(M(5,5,lambda i,j:s.trace(flags[i].H*flags[j])))
assert K[:4,:4]==G
assert K.extract([0,1,2,4],[0,1,2,4])==H
assert all(clean(f*f.H)==S for f in flags)
# f.H*f is the transpose of the R marginal, harmless for spectra.
R=[clean(f.H*f) for f in flags]
assert all(r==diag(*p,0) for r in R[:4])
assert s.simplify(char(R[4]-R[3])-x**2*(x**2-p[0]*eta))==0
print("outside anchor span",eta,"R trace distance",s.sqrt(p[0]*eta).evalf(13))
assert s.sqrt(eta/2)*(p[2]-p[1])/s.sqrt(p[0]) > Q(53536,10**8)
print("universal anchored lower bound",(s.sqrt(eta/2)*(p[2]-p[1])/s.sqrt(p[0])).evalf(13))
# Signed triangle and the boundary for keeping a single pair identical.
for u in (1,-1,I,(1+I*s.sqrt(3))/2):
    A=M([[1,Q(1,2),Q(1,2)],[Q(1,2),1,u/2],[Q(1,2),s.conjugate(u)/2,1]])
    assert s.simplify(A.det()-(1+s.re(u))/4)==0
    y=s.sympify(u)/2
    h=(y-Q(1,4))/(I*s.sqrt(3)/2)
    m=max(sq(Q(1,2)+h),sq(Q(1,2)-h))
    assert s.simplify(m-(2-s.re(u)+s.sqrt(3)*abs(s.im(u)))/3)==0
    assert (m>1)==(u==I)
print("triangle 0, pi, pi/2, pi/3 checked")
print("PASS")
