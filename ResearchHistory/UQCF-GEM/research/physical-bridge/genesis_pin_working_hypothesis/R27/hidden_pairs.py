"""Joint preservation and conditional refinement for the R27 seven-ray family."""
if not __debug__: raise RuntimeError("Enable assertions")
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from overlap_cost import s,V,G,edges,flats,combinations,realrow,allrows,Counter
from sympy.polys.matrices import DomainMatrix
def ints(row):
    m=s.ilcm(*[int(x.q) for x in row])
    return [int(m*x) for x in row]
M=[list(map(ints,r)) for r in allrows]
bias=[ints(realrow(V[:,i]*V[:,i].H)) for i in range(4)]
def solve(k):
    A=DomainMatrix.from_list([x for j in k for x in M[j]],s.ZZ)
    B=A.nullspace().to_list()
    sig=[tuple(sum(v*x for v,x in zip(row,y)) for row in B) for y in bias]
    groups=tuple(tuple(j for j in range(4) if sig[j]==sig[i]) for i in range(4) if sig.index(sig[i])==i)
    return B,groups
# Normalize integer nullspace generators for explicit small witnesses.
from math import gcd
assert all(G[i,i]==72 for i in range(4))
def evaluated(B):
    return DomainMatrix.from_list([[sum(v*x for v,x in zip(r,y)) for r in B] for y in bias],s.ZZ).rank()
keys=sorted({u for k in flats for u in combinations(k,7)})
from functools import lru_cache
@lru_cache(None)
def stats(k):
    B,g=solve(k)
    return len(B),g,evaluated(B)
from math import gcd
W=s.diag(64,3,5)
D=s.diag(8,s.sqrt(3),s.sqrt(5))
def herm(z):
    Y=s.diag(*list(z[:3]))
    for n,(i,j) in enumerate(combinations(range(3),2)):
        Y[i,j]=(z[3+n*2]+s.I*z[4+2*n])/2
        Y[j,i]=Y[i,j].conjugate()
    return Y
def clean(x):return x.applyfunc(s.simplify)
count=0
for k in keys:
    n,g,r=stats(k)
    if r==1:continue
    count+=1
    a,b=sorted(g,key=lambda e:edges.index(e) not in k)
    assert edges.index(a) in k and edges.index(b) not in k
    basis=solve(k)[0]
    Y=next(herm(z) for z in basis if len(set(clean(V.H*herm(z)*V).diagonal()[:4]))>1)
    y=clean(V.H*Y*V)
    ha,hb=y[a[0],a[0]]/72,y[b[0],b[0]]/72
    H=clean((D.inv()*Y*D.inv()-ha*s.eye(3))/(hb-ha))
    assert clean(V[:,a].H*D*H*D*V[:,a])==s.zeros(2)
    J=D*V[:,b]
    Z=clean((J.H*J).inv()*J.H*H*J)
    gap=s.factor(s.simplify(Z.trace()**2-4*Z.det()))
    m=H.nullspace()[0]
    assert (n,r)==(2,2) and H.rank()==2
    U=D*V[:,a]
    assert U.row_join(m).rank()==J.row_join(m).rank()==2
    P=clean(m*m.H/(m.H*m)[0])
    L=clean(J*(J.H*J).inv()*J.H)
    gamma=s.simplify(Z.trace())
    assert gamma>1 and gap==gamma**2
    assert clean(L*H*L-gamma*(L-P))==s.zeros(3)
    assert clean(J.H*(s.eye(3)-P)*J).diagonal().applyfunc(s.simplify)==s.Matrix([[72/gamma]*2])
    t=s.symbols('t')
    poly=s.cancel(H.charpoly(t).as_expr()/t)
    assert poly.subs(t,0)<0 and poly.subs(t,gamma)<=0
    lo,hi=sorted(s.solve(poly,t),key=float)
    # Sharp retained fraction for the affected pair.
    bound=s.sqrt(hi*(hi-gamma))/(hi-lo)+s.sqrt((-lo)*(gamma-lo))/(hi-lo)
    S=-poly.coeff(t,1)
    p=poly.subs(t,0)
    base=S*S-2*p-gamma*S
    rad=p*poly.subs(t,gamma)
    den=S*S-4*p
    def above(x):
        z=x*x*den-base
        return z<0 or 4*rad>z*z
    assert above(s.Rational(54663518,100000000))
    if gamma>10:assert not above(s.Rational(54663519,100000000))
    else:assert above(s.Rational(95,100))
    ok={i for i in range(len(edges)) if all(sum(row[j]*z[j] for j in range(9))==0 for row in M[i] for z in basis)}
    assert ok==set(k)
    print(a,b,'gain',gamma,'spectrum polynomial',poly,'minimum fraction',round(float(bound),9),flush=True)
assert count==16
print('PASS',count)
