"""Exact checks for plane visibility in R27. SymPy and assertions required."""
import contextlib,io
from itertools import combinations, product
import sympy as s
if not __debug__: raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from cycle_weakening import C,L,S,K,M,t
I=s.I
R=s.Rational
x,y=s.symbols('x y',real=True)
T=I*s.Matrix([[0,x,y],[-x,0,x+y],[-y,-x-y,0]])
H=S+I*t*K
D=H.inv()*T
assert s.simplify(D.trace())==0 and T.det()==0
d2=(131*y**2+3*(x+y)**2)/(30*(131-3*t**2))
assert s.factor((D*D).trace()/2-d2)==0
edges=list(combinations(range(4),2))
def plane(i,j):
    B=C[:,[i,j]]
    return s.simplify(B*(B.T*H*B).inv()*B.T)
planes=[plane(*ij) for ij in edges]
rays=[C[:,i]*C[:,i].T/L[i] for i in range(7)]
def rank(L):
    return s.Matrix.hstack(*(X.reshape(9,1) for X in L)).rank()
assert rank(rays)==6
for B in planes:
    assert s.simplify(B*H*B-B)==s.zeros(3)
    assert s.simplify((B*H).trace())==2
a=2*t/(3*(47-t*t))
b=6*t/(1703-9*t*t)
scores=[s.factor((B*T).trace()) for B in planes]
target=[0,a*y,b*(x+y),-b*(x+y),-a*y,0]
assert all(s.simplify(j-k)==0 for j,k in zip(scores,target))
assert all((P*T).trace().expand()==0 for P in rays)
print("Plane contrasts",list(zip(edges,scores)))
for z in (0,R(1,2),1):
    pp=[B.subs(t,z) for B in planes]
    r=rank(rays+pp)
    assert r==(9 if z else 6)
    print('t',z,'rank all seven rays plus planes',r)
    if z:
        for idx in combinations([1,2,3,4],3):
            assert rank(rays+[pp[j] for j in idx])==9
        m=s.factor(30*(131-3*t*t)/(3/b**2+131/a**2))
        print("Sharp minimum peak squared ratio",m.subs(t,z).factor(),s.N(s.sqrt(m.subs(t,z)),12))
# Frame involution swaps both pairs, fixes intersection lines, negates T.
U=M*s.diag(-1,1,1)*M.inv()
assert U**2==s.eye(3) and s.expand(U.H*H*U)==H and s.expand(U.H*T*U+T)==s.zeros(3)
for i,P in enumerate(rays):
    assert U*P*U.H==rays[i^1 if i<4 else i]
for ij,P in zip(edges,planes):
    assert s.simplify(U*P*U.H-plane(*(i^1 for i in ij)))==s.zeros(3)
print("Involution checks passed")
# Combinatorial certificate. Two nonempty locally balanced supports on four vertices
# must meet. No quantum realizability assumed for all patterns.
def support(sig):
    A=s.zeros(4)
    for (i,j),v in zip(edges,sig):
        A[i,j],A[j,i]=v,-v
    if any((1 in A.row(i))!=(-1 in A.row(i)) for i in range(4)): return None
    return frozenset(e for e,v in zip(edges,sig) if v)
ss={support(sig) for sig in product((-1,0,1),repeat=6)}-{None,frozenset()}
assert all(len(p&q)>0 for p in ss for q in ss)
print("Nonempty supports",len(ss),"ordered pairs checked",len(ss)**2)
# Prior eight-score example.
z=R(1,2)
relative=[s.factor(v.subs({t:z,x:-1,y:R(3,134)})) for v in scores]
assert sum(k!=0 for k in relative)==4
print("Prior isospectral example plane coefficients before common scale",relative)
print("PASS")
