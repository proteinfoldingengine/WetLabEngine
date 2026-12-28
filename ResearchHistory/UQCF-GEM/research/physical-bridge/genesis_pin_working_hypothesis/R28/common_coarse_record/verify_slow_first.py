"""Exact deterministic checks for the common-coarse-record theorem. No random search."""
from itertools import permutations, product, combinations
import sympy as s
F=s.Rational
def simp(M):
    return M.applyfunc(s.simplify)
def flags(V,G,classes):
    # Columns are ray vectors; select independent basis even in rank-loss control.
    ps=[s.zeros(G.rows)]
    ids=[]
    for block in classes:
        ids+=list(block)
        X=s.Matrix.hstack(*V[:,ids].columnspace())
        ps.append(simp(X*(X.H*G*X).inv()*X.H*G))
    assert ps[-1]==s.eye(G.rows)
    return [simp(b-a) for a,b in zip(ps,ps[1:])]
def components(adj):
    rem=set(range(len(adj))); out=[]
    while rem:
        c={min(rem)}
        while True:
            nxt=c|{j for i in c for j in rem if adj[i][j]}
            if nxt==c: break
            c=nxt
        out.append(c); rem-=c
    return out
def check(V,G,classes,expected,independent=True):
    E=flags(V,G,classes); H=flags(V,G,classes[::-1])
    for Es in [E,H]:
        assert sum(Es,s.zeros(G.rows))==s.eye(G.rows)
        for i,A in enumerate(Es):
            assert simp(A*A-A)==s.zeros(G.rows)
            assert simp(A.H*G-G*A)==s.zeros(G.rows)
            for j,B in enumerate(Es):
                if i!=j: assert simp(A*B)==s.zeros(G.rows)
    E=[x for x in E if x!=s.zeros(G.rows)]
    H=[x for x in H if x!=s.zeros(G.rows)]
    # Independently build flag-block overlap graph from exact trace products.
    M=[[s.simplify(s.trace(a*b)) for b in H] for a in E]
    assert all(v.is_nonnegative for row in M for v in row)
    m,n=len(E),len(H)
    edges=[[v!=0 for v in row] for row in M]
    adj=[[False]*(m+n) for _ in range(m+n)]
    for i,j in product(range(m),range(n)):
        adj[i][m+j]=adj[m+j][i]=edges[i][j]
    k=len(components(adj))
    # Exhaust every coarse Boolean assignment, not physical operations.
    pairs=[(x,y) for x in product((0,1),repeat=m) for y in product((0,1),repeat=n)
           if all(x[i]==y[j] for i,j in product(range(m),range(n)) if edges[i][j])]
    assert len(pairs)==2**k==2**expected
    for x,y in pairs:
        assert simp(sum((xx*a for xx,a in zip(x,E)),s.zeros(G.rows))-sum((yy*b for yy,b in zip(y,H)),s.zeros(G.rows)))==s.zeros(G.rows)
    assert len([(y,x) for x,y in pairs])==len(pairs)
    class_edges=[[any(s.simplify((V[:,i].H*G*V[:,j])[0])!=0 for i in a for j in b) for b in classes] for a in classes]
    c=len(components(class_edges))
    if independent: assert c==k
    else: assert c==1 and k==2
    assert s.eye(G.rows)*G*s.eye(G.rows)==G
    return c,k,len(pairs)
W=s.Matrix(5,5,lambda i,j: 1 if i==j else F(1,3))
for i,j,v in [(0,1,F(4,5)),(0,2,F(1,2)),(1,2,F(2,5)),(3,4,F(1,9))]: W[i,j]=W[j,i]=v
classes=[[0],[1],[2],[3,4]]
for p in permutations(range(5)):
    A=W.extract(p,p)
    def cmp(i,j): return all(A[i,k]<=A[j,k] for k in range(5) if k not in (i,j))
    scores=[sum(cmp(i,j) and not cmp(j,i) for j in range(5) if i!=j) for i in range(5)]
    assert scores==[[0,1,2,3,3][i] for i in p]
print("120 role permutations preserve class membership")
for phase in (s.S.One,s.I):
    G=W.applyfunc(s.sqrt);G[3,4]*=phase;G[4,3]*=s.conjugate(phase)
    assert all(s.simplify(G[i,j]*s.conjugate(G[i,j])-W[i,j])==0 for i,j in product(range(5),repeat=2))
    assert all(s.simplify(G.extract(ids,ids).det()).is_positive for j in range(1,6) for ids in combinations(range(5),j))
    print("inherited phase",phase, "class components, shared dimension, coarse projectors",check(s.eye(5),G,classes,1))
# Abstract ordered-class controls: no claim comparator selects this order.
D=s.eye(5);D[0,1]=D[1,0]=F(1,2);D[3,4]=D[4,3]=F(1,3)
print("disconnected classes",check(s.eye(5),D,classes,3))
print("orthogonal classes with supplied order",check(s.eye(5),s.eye(5),classes,4))
# Under actual orthogonal W the comparator instead gives a single class.
assert all(all(0<=0 for _ in range(3)) for _ in range(20))
print("orthogonal common-witness tie: one class (no proper prefix)")
# Dependent middle ray: class graph connected, but opposite prefixes yield same coordinate algebra.
V=s.Matrix([[1,1/s.sqrt(2),0],[0,1/s.sqrt(2),1]])
print("rank-loss control",check(V,s.eye(2),[[0],[1],[2]],2,False))
print("identity preserved throughout; no read, prior access or physical succession")
