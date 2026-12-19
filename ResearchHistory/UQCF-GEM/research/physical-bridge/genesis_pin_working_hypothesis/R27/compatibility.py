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
def normalized(z):
    z=[int(a)//gcd(*map(int,z)) for a in z]
    Y=s.diag(*z[:3])
    for n,(i,j) in enumerate(combinations(range(3),2)):
        Y[i,j]=(z[3+2*n]+s.I*z[4+2*n])/2
        Y[j,i]=Y[i,j].conjugate()
    return Y/(4*(1+sum(map(abs,z))))
@lru_cache(None)
def witness(k):
    B,groups=solve(k)
    generators=list(map(normalized,B))
    # Avoid all accidental equalities among the four biases by polynomial search.
    for a in range(1,6*len(B)+2):
        Y=sum((y*a**j for j,y in enumerate(generators)),s.zeros(3))/sum(a**j for j in range(len(B)))
        Z=(V.H*Y*V).applyfunc(s.expand)
        sig=tuple(Z[i,i]/72 for i in range(4))
        if len(set(sig))==len(groups):
            ok={j for j,(l,r) in enumerate(edges) if s.expand(Z[l,r]-G[l,r]*(Z[l,l]/G[l,l]+Z[r,r]/G[r,r])/2)==0}
            return Y,sig,ok
    raise AssertionError
def code(k):
    return ' '.join(''.join(map(str,edges[i])) for i in k)
hist=Counter()
for k in keys:
    n,g,r=stats(k)
    if r==1:continue
    assert n==2 and sorted(map(len,g))==[2,2] and r==2
    A,base,ok=witness(k)
    assert ok==set(k)
    for goal in [3,4]:
        for count in range(6,2,-1):
            opts=[u for u in combinations(k,count) if len(stats(u)[1])>=goal]
            if opts:break
        assert opts and (count==4 if goal==3 else count in (3,4))
        u=opts[0]
        B,sig,ok2=witness(u)
        assert len(set(zip(base,sig)))>=goal and ok & ok2==set(u)
        assert all((W+i*A+j*B).is_positive_definite for i in [-1,1] for j in [-1,1])
        assert sum((W+A+j*B for j in [-1,1]),s.zeros(3))==2*(W+A)
        hist[goal,7-count]+=1
        print(code(k),'target',goal,'kept',code(u),'options',len(opts),flush=True)
assert len(keys)==226 and hist=={(3,3):16,(4,3):4,(4,4):12}
print('Counts (minimum distinct, additional losses)',hist)
print('PASS')
