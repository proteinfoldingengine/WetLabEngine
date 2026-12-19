"""Sharp complementary output counts for the R27 seven-ray family."""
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
assert max(map(len,flats))==9
for n,expected in [(7,(2,2)),(6,(3,2)),(5,(4,2)),(4,(4,3)),(3,(4,3)),(2,(4,4))]:
    keys=sorted({u for k in flats for u in combinations(k,n)})
    hist=Counter()
    for k in keys:
        B,groups=solve(k)
        size=tuple(sorted(map(len,groups)))
        rank=evaluated(B)
        hist[size,rank]+=1
        if n==7:assert size in [(4,),(2,2)]
    maxima=max(len(t) for t,r in hist),max(r for t,r in hist)
    assert maxima==expected
    print('Preserved',n,'candidates',len(keys),'max distinct and rank',maxima)
    if n==7:print('Seven-edge partitions',hist)
# Witness effects are proportional to W +/- Y/scale in scaled coordinates.
W=s.diag(64,3,5)
def witness(names,goal):
    k=tuple(edges.index(tuple(map(int,name))) for name in names.split())
    B,groups=solve(k)
    outputs=[]
    for z in B:
        z=[int(x)//gcd(*map(int,z)) for x in z]
        Y=s.diag(*z[:3])
        for n,(i,j) in enumerate(combinations(range(3),2)):
            Y[i,j]=(z[3+2*n]+s.I*z[4+2*n])/2
            Y[j,i]=Y[i,j].conjugate()
        scale=1+sum(map(abs,z))
        assert all((W+sign*Y/scale).is_positive_definite for sign in [1,-1])
        outputs.append((V.H*Y*V).applyfunc(s.expand))
    sig=s.Matrix([[s.simplify(Z[i,i]/G[i,i]) for i in range(4)] for Z in outputs])
    ok=[e for e in edges if all(s.simplify(Z[e]-G[e]*(Z[e[0],e[0]]/G[e[0],e[0]]+Z[e[1],e[1]]/G[e[1],e[1]])/2)==0 for Z in outputs)]
    assert set(ok)=={edges[j] for j in k}
    result=(21-len(ok),len(set(tuple(sig[:,i]) for i in range(4))),sig.rank())
    assert result==goal
    print('Witness',names,'losses, distinct, rank',result)
witness('05 15 23 24 34 45 46',(14,2,2))
witness('01 02 04 12 14 24',(15,3,2))
witness('01 02 13 24 46',(16,4,2))
witness('03 12 34 45',(17,4,3))
witness('01 02',(19,4,4))
P=s.Matrix.hstack(*[(V[:,i]*V[:,i].H/G[i,i]).reshape(9,1) for i in range(7)])
assert P.rank()==6 and P[:,:4].rank()==4
assert (P*s.Matrix([-36]*4+[10,3,131])).applyfunc(s.simplify)==s.zeros(9,1)
print('Input operator ranks 4 and 6. Common linear relation checked.')
print('PASS')
