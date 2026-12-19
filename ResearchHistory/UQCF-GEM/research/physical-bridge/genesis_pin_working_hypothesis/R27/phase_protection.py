"""Exact R27 phase contrasts and simultaneous protection."""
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
W=s.diag(64,3,5)
D=s.diag(8,s.sqrt(3),s.sqrt(5))
Q=D*V
def clean(x):return x.applyfunc(s.simplify)
def proj(v):return clean(v*v.H/(v.H*v)[0])
def herm(z):
    Y=s.diag(*list(z[:3]))
    for n,(i,j) in enumerate(combinations(range(3),2)):
        Y[i,j]=(z[3+n*2]+s.I*z[4+2*n])/2
        Y[j,i]=Y[i,j].conjugate()
    return Y
assert clean(Q[:,:4]*s.Matrix([1,-1,-1,1]))==s.zeros(3,1)
assert Q[:,:4].rank()==3
pairings={4:[(0,1),(2,3)],5:[(0,2),(1,3)],6:[(0,3),(1,2)]}
for line,pairs in pairings.items():
    P=proj(Q[:,line])
    R=s.eye(3)-P
    for i,j in pairs:
        assert Q[:,[i,j,line]].rank()==2
        X=clean(proj(Q[:,i])-proj(Q[:,j]))
        assert clean(P*X*P)==clean(R*X*R)==s.zeros(3)
        x=R*Q[:,i]
        assert x!=s.zeros(3,1) and clean(P*x)==s.zeros(3,1)
        d2=s.simplify(1-G[i,j]*G[j,i]/72**2)
        assert clean(X*X-d2*(P+proj(x)))==s.zeros(3)
        print('Line',line,'pair',i,j,'off-diagonal only, squared distance',d2)
# All partitions of four indices by equality of output states.
from itertools import product
types=set()
for labels in product(range(4),repeat=4):
    if len(set(labels))==1:continue
    separated=[sum(labels[i]!=labels[j] for i,j in pairs) for pairs in pairings.values()]
    assert sum(x>0 for x in separated)>=2
    types.add(tuple(sorted(separated)))
print('Separated edges per pairing, sorted',sorted(types))
# Sharp 1/2 control by a diagonal label channel.
states=[proj(Q[:,i]) for i in range(4)]
M0=clean(s.Matrix(4,4,lambda i,j:(states[i]*states[j]).trace()))
weights=M0.inv()*s.Matrix([-1,1,0,0])
T=clean(sum((w*p for w,p in zip(weights,states)),s.zeros(3)))
assert all((s.eye(3)+j*T/100).is_positive_definite for j in [-1,1])
assert [s.simplify((T*p).trace()) for p in states]==[-1,1,0,0]
print('Binary effect witness: maximum signals by line 1/100, 1/200, 1/200.')
hist=Counter()
for k in keys:
    B,groups=solve(k)
    if len(groups)==1:continue
    assert len(B)==2 and list(map(len,groups))==[2,2]
    Y=next(herm(z) for z in B if len(set(clean(V.H*herm(z)*V).diagonal()[:4]))>1)
    H=clean(D.inv()*Y*D.inv())
    assert H.H==H
    protected=[l for l in pairings if (W*V[:,l]).row_join(Y*V[:,l]).rank()==1]
    assert protected==[3+groups[0][1]]
    assert groups==tuple(pairings[protected[0]])
    poly=H.charpoly().as_poly()
    assert poly.discriminant()!=0
    hist[protected[0]]+=1
print('Protected intersection counts',dict(hist))
assert hist=={4:12,5:2,6:2}
print('PASS')
