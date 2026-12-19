"""Exact shared-line contractions and compatible edge subsets."""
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
@lru_cache(None)
def forms(k):
    return [herm(z) for z in solve(k)[0]]
def mixing(Y,line):
    j=V[:,line]
    return (W*j).row_join(Y*j).rank()>1
def matched(Y,a,b):
    h=[s.expand((V[:,i].H*Y*V[:,i])[0]) for i in range(4)]
    return h[a[0]]==h[a[1]] and h[b[0]]==h[b[1]]
@lru_cache(None)
def tested(k,a,b,line,require_pair):
    B=solve(k)[0]
    if not require_pair:
        return next((Y for Y in forms(k) if mixing(Y,line)),None)
    def delta(e):
        return [sum((bias[e[0]][j]-bias[e[1]][j])*v[j] for j in range(9)) for v in B]
    C=s.Matrix([delta(a),delta(b)]).nullspace()
    return next((Y for x in C if mixing(Y:=herm(s.Matrix(B).T*x),line)),None)
def preserved(Y):
    Z=(V.H*Y*V).applyfunc(s.expand)
    return {i for i,(l,r) in enumerate(edges) if s.expand(Z[l,r]-G[l,r]*(Z[l,l]/G[l,l]+Z[r,r]/G[r,r])/2)==0}
def small(Y):
    return Y/(10*(1+sum(abs(s.re(x))+abs(s.im(x)) for x in Y)))
hist=Counter()
for k in keys:
    n,g,r=stats(k)
    if r==1:continue
    a,b=sorted(g,key=lambda e:edges.index(e) not in k)
    line=3+g[0][1]
    assert n==2 and all(not mixing(Y,line) for Y in forms(k))
    Y=next(Y for Y in forms(k) if preserved(Y)==set(k))
    A=small(Y)
    print('Original survivors',[edges[i] for i in k],'line',line,flush=True)
    assert matched(A,a,b)
    for mode in [False,True]:
        for size in range(6,1,-1):
            found=False
            for u in combinations(k,size):
                Z=tested(u,a,b,line,mode)
                if Z is None:continue
                B=small(Z)
                assert preserved(B)&set(k)==set(u)
                assert not mode or matched(B,a,b)
                assert all((W+i*A+j*B).is_positive_definite for i in [-1,1] for j in [-1,1])
                found=True
                break
            if found:break
        assert found
        hist[mode,7-size]+=1
        print(a,b,'matched',mode,'additional losses',7-size,'kept',[edges[i] for i in u],flush=True)
print(hist)
assert hist=={(False,3):16,(True,3):16}
# A different six-edge set is not a subset of any eligible seven.
I=s.I
T=s.Matrix([[-1280,-15+15*I,640],[-15-15*I,0,15+15*I],[640,15-15*I,0]])
A=small(T)
assert matched(A,(0,2),(1,3)) and mixing(A,5)
assert (V[:,0].H*A*V[:,0]-V[:,1].H*A*V[:,1]).applyfunc(s.expand)[0]!=0
assert all((W+i*A).is_positive_definite for i in [-1,1])
u=preserved(A)
assert len(u)==6 and not any(u<=set(k) for k in keys if stats(k)[2]>1)
print('Separate 15-loss control', [edges[i] for i in sorted(u)])
print('PASS')
