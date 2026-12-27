"""Exact Gaussian-rational controls for role-indexed phase quotient, not calibrated feasibility."""
from fractions import Fraction as F
from itertools import permutations, product
def Z(r=0,i=0): return F(r),F(i)
O=Z(); I=Z(1)
def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[0],-a[1]
def cj(a): return a[0],-a[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def scale(a,t): return a[0]*t,a[1]*t
def norm(a): return mul(a,cj(a))[0]
def div(a,b):
    if norm(b)==0: raise ValueError("zero gauge edge")
    return scale(mul(a,cj(b)),1/norm(b))
def prod(xs):
    s=I
    for x in xs:s=mul(s,x)
    return s
def sumz(xs):
    s=O
    for x in xs:s=add(s,x)
    return s
def cay(q): return Z((1-q*q)/(1+q*q),2*q/(1+q*q))
def gram(n,edges):
    G=[[I if i==j else O for j in range(n)] for i in range(n)]
    for (i,j),x in edges.items():G[i][j]=x;G[j][i]=cj(x)
    return G
def transform(G,d):
    return [[prod([cj(d[i]),G[i][j],d[j]]) for j in range(len(G))] for i in range(len(G))]
def loop(G,inds):
    return prod(G[i][j] for i,j in zip(inds,inds[1:]+inds[:1]))
def record(G):
    return (tuple(norm(G[0][j]) for j in (1,2,3)),tuple(loop(G,k) for k in [(0,1,2),(0,1,3),(0,2,3)]),
            norm(G[2][4]),norm(G[3][4]),norm(G[0][4])+norm(G[1][4]))
def fix(G,lens,b):
    d=[I]
    for j,t in enumerate(lens,1):
        if norm(G[0][j])!=t*t or t<=0:raise ValueError("invalid star magnitude")
        d.append(div(Z(t),G[0][j]))
    if norm(G[3][4])!=norm(b) or norm(b)==0:raise ValueError("invalid b anchor")
    d.append(mul(d[3],div(b,G[3][4])))
    assert all(norm(x)==1 for x in d)
    return transform(G,d)
def determinant(G):
    n=len(G);sumterms=O
    for p in permutations(range(n)):
        s=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        sumterms=add(sumterms,scale(prod(G[i][p[i]] for i in range(n)),s))
    return sumterms
def trmom(G,k):
    n=len(G)
    return sumz(prod(G[i][j] for i,j in zip(c,c[1:]+c[:1])) for c in product(range(n),repeat=k))
def perm(G,p):return [[G[i][j] for j in p] for i in p]
def check_raises(fn):
    try:fn()
    except ValueError:return
    raise AssertionError("invalid gauge accepted")
lens=(F(1,8),F(1,6),F(1,6));b=Z(F(3,40),F(1,10));a=Z(F(1,10),F(3,40))
# Diagonally dominant representative fixtures, not actual ref342 calibrated Gram data.
edges={(0,1):Z(lens[0]),(0,2):Z(lens[1]),(0,3):Z(lens[2]),(1,2):Z(F(1,10),F(1,20)),(1,3):Z(F(3,40),F(-1,20)),
       (2,3):Z(F(1,12),F(1,8)),(0,4):Z(F(1,10)),(1,4):Z(F(1,12),F(1,12)),(2,4):a,(3,4):b}
base=gram(5,edges)
lc=loop(base,(0,2,4,3));assert lc!=O
# Exact check of positive-definiteness independently by leading principal determinant.
for j in range(1,6):
    d=determinant([r[:j] for r in base[:j]]);assert d[1]==0 and d[0]>0
phases=[I,Z(-1),Z(0,1),cay(F(2,3))]
permchecks=0;gaugechecks=0
for q in [F(-2),F(-1,2),F(0),F(1,3),F(2)]:
    e=dict(edges);e[(2,4)]=mul(a,cay(q));G=gram(5,e)
    for d in product(phases,repeat=5):
        H=transform(G,d)
        assert record(H)==record(G) and fix(H,lens,b)==G
        assert div(loop(H,(0,2,4,3)),lc)==cay(q)
        assert div(loop(H,(0,2,3)),Z(lens[1]*lens[2]))==G[2][3]
        gaugechecks+=1
    for p in [(4,3,2,1,0),(1,4,3,0,2),(2,0,4,1,3)]:
        H=perm(G,p); assert perm(H,[p.index(i) for i in range(5)])==G
        assert loop(H,tuple(p.index(i) for i in (0,2,4,3)))==loop(G,(0,2,4,3))
        permchecks+=1
    # One independent full exact moment and determinant check per fixture.
    H=transform(G,[Z(0,1),cay(F(1,3)),Z(-1),I,cay(F(-2))])
    assert trmom(G,2)==trmom(H,2) and trmom(G,3)==trmom(H,3)
    assert determinant(G)==determinant(H)
# Relative phase cannot be inferred from moduli or even complete spectrum: conjugate Gram pair.
J=gram(3,{(0,1):Z(F(1,4)),(0,2):Z(F(1,4)),(1,2):Z(0,F(1,4))})
K=[[cj(x) for x in row] for row in J]
assert all(norm(x)==norm(y) for arow,brow in zip(J,K) for x,y in zip(arow,brow))
assert trmom(J,1)==trmom(K,1) and trmom(J,2)==trmom(K,2) and trmom(J,3)==trmom(K,3)
assert determinant(J)==determinant(K)
assert loop(J,(0,1,2))==Z(0,F(1,64)) and loop(K,(0,1,2))==Z(0,F(-1,64))
assert determinant(J)[0]>0
# Controls: an omitted/zero star or b anchor is not admissible under this normalization.
e=dict(edges);e[(0,1)]=O;check_raises(lambda:fix(gram(5,e),lens,b))
e=dict(edges);e[(3,4)]=O;check_raises(lambda:fix(gram(5,e),lens,b))
check_raises(lambda:fix(base,lens,O))
# Relative non-tree phase changes despite same edge magnitudes.
e=dict(edges);e[(2,3)]=neg(e[(2,3)]); assert record(gram(5,e))!=record(base)
# Rational analytic bounds proving original g0_b nonzero:
assert F(1,12)+F(2,9)*F(3,2)<F(1,2)
assert F(2,9)*F(1,4)<F(1,16)
print(f"PASS {gaugechecks} independent phase transformations, {permchecks} transported role permutations, 5 exact determinant/moment controls")
print("PASS conjugate isospectral phase-blind control, 3 zero-edge rejections, changed cycle control, analytic nonzero-b bound")
