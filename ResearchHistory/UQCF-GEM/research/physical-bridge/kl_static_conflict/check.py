"""Eight-chart static conflict. Python 3.10+, SymPy. No time parameter."""
from pathlib import Path
import sys
from itertools import product
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"kl_branch_origin"))
from scan import a, replay, show
p=(-1,0,0,1,2)
allrows=[r for r in product(a['legal'](p),repeat=2)
         if set().union(*r)==set(range(5))]
charts=[r for r in allrows if sum(map(len,r))==7]
edges=sum(len(replay(p,r)) for r in allrows)
assert (len(allrows),edges,len(charts))==(25,40,8)
assert not any(z in charts for r in charts for z in replay(p,r))
print("stock charts",len(allrows),"withdrawals",edges,"within count seven",0)
def split(r):
    assert all(sum(k in row for row in r)==1 for k in (3,4))
    return not any(3 in row and 4 in row for row in r)
def perm(fn):
    return s.eye(8)[:,[charts.index(fn(r)) for r in charts]]
def j(r):
    return tuple(tuple(sorted((0,2,1,4,3)[v] for v in row)) for row in r)
H,J=perm(lambda r:r[::-1]),perm(j)
I=s.eye(8)
O=s.zeros(8)
S=s.diag(*[int(split(r)) for r in charts])
T=I-S
Z=S-T
def dist(r,t):
    return sum(len(set(x)^set(y)) for x,y in zip(r,t))
d=min(dist(r,t) for r in charts for t in charts if r!=t)
B=s.Matrix(8,8,lambda i,k:int(dist(charts[i],charts[k])==d))
def match(left):
    if not left:
        yield I*0
        return
    i=min(left)
    for k in sorted(left-{i}):
        if B[i,k]:
            for M in match(left-{i,k}):
                M[i,k]=M[k,i]=1
                yield M
Ms=list(match(set(range(8))))
assert len(Ms)==2 and sum(Ms,O)==B
F,=[x for x in Ms if x*Z==-Z*x]
G,=[x for x in Ms if x*Z==Z*x]
assert (F*G)**2==H and G==S*H*J+T*J
assert d==2 and B**4 != O
assert (sum((B**n for n in range(8)),s.zeros(8))).applyfunc(lambda x:int(x!=0))==s.ones(8)
print("minimum bit distance",d,"vertices",len(charts),"perfect matchings",len(Ms))
for i,r in enumerate(charts):
    print(show(r), "split" if split(r) else "together",
          "F",show(charts[list(F[:,i]).index(1)]),"G",show(charts[list(G[:,i]).index(1)]))
def proj(h,b):
    return (I+h*H)*(I+b*J)/4
for h,b in product((1,-1),repeat=2):
    P=proj(h,b)
    assert P**2==P and P.rank()==2
    assert (P*S).rank()==(P*T).rank()==1
    assert (P*S*F*T*P).rank()==1
    rho=P/2
    assert rho.trace()==1 and (rho*rho).trace()==s.Rational(1,2)
    assert all(x*rho==rho*x for x in (F,G,Z,H,J))
    # Explicit pure chart density stationary under all scalar sector phases.
    pure=P*S
    assert pure.trace()==1 and pure**2==pure
    assert pure*F!=F*pure
    for V in (I-2*proj(1,1),I-2*proj(-1,-1),H*J):
        assert V*pure*V.T==pure and V*F==F*V and V*Z==Z*V
    if h==-1:
        assert (F*G+G*F)*P==O
    else:
        assert (F*G-G*F)*P==O
print("four 2D symmetry sectors: pure fixed witness, mixed invariant purity 1/2")
# Exact dimension of the matrix space which commutes with all four operators.
K=s.Matrix.vstack(*(s.kronecker_product(I,x)-s.kronecker_product(x.T,I)
                     for x in (H,J,F,Z)))
assert 64-K.rank()==4
print("commutant dimension",64-K.rank())
# Saturation of the variance and simultaneous pure-invariance bounds.
for Q in (S*proj(1,1),S*proj(-1,1)):
    P=Q+F*Q*F
    rho=(P+(F+Z)*P/s.sqrt(2))/2
    assert (rho*rho-rho).applyfunc(s.simplify)==O and rho.trace()==1
    assert [s.simplify((rho*x).trace()**2) for x in (F,Z)]==[s.Rational(1,2)]*2
print("minimum variance sum 1, minimum worst-case pure-state trace distance 1/sqrt(2) attained")
phases=[1,-1,s.I,-s.I]+[(1+s.I*s.Integer(i)) / (1-s.I*s.Integer(i)) for i in range(2,7)]
for z,eps,eta in product(phases,(1,-1),(1,-1)):
    V=z*T*F*S+s.conjugate(z)*S*F*T
    W=(eps*S+eta*T)*G
    for x in (V,W):
        assert x.H==x and (x*x-I).applyfunc(s.simplify)==O
        assert x*H==H*x and x*J==J*x
    assert V*Z+Z*V==O
    assert ((V*W)**2-eps*eta*H).applyfunc(s.simplify)==O
print("phase/sign controls",len(phases)*4,"passed")
