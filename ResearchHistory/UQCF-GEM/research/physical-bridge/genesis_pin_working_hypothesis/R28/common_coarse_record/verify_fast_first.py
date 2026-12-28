"""Division-free exact Gram-Schmidt and exhaustive coarse-bit graph control."""
import sympy as s
from itertools import permutations, product, combinations
F=s.Rational
def expand(M): return M.applyfunc(s.expand)
def ip(a,b,G): return s.expand((a.H*G*b)[0])
def normscale(v,G):
    # remove huge rational common factors without changing the ray
    v=expand(v)
    ds=[x for z in v for x in s.expand(z).as_ordered_terms() if x!=0]
    coeff=[t.as_coeff_Mul()[0] for t in ds]
    c=s.gcd_list(coeff)
    return expand(v/c) if c else v
def blocks(V,G,classes):
    prior=[];out=[]
    for cl in classes:
        block=[]
        for j in cl:
            v=V[:,j]
            for u in prior:
                v=normscale(ip(u,u,G)*v-ip(u,v,G)*u,G)
            if v!=s.zeros(G.rows,1):
                assert ip(v,v,G)!=0
                assert all(ip(u,v,G)==0 for u in prior)
                prior.append(v);block.append(v)
        if block: out.append(block)
    assert len(prior)==G.rows
    return out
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
def check(V,G,classes,expected,dependent=False):
    E=blocks(V,G,classes);H=blocks(V,G,classes[::-1])
    # A block product is nonzero iff any basis-vector overlap is nonzero.
    edges=[[any(ip(u,v,G)!=0 for u in a for v in b) for b in H] for a in E]
    m,n=len(E),len(H)
    adj=[[False]*(m+n) for _ in range(m+n)]
    for i,j in product(range(m),range(n)): adj[i][m+j]=adj[m+j][i]=edges[i][j]
    k=len(components(adj))
    pairs=[(x,y) for x in product((0,1),repeat=m) for y in product((0,1),repeat=n)
           if all(x[i]==y[j] for i,j in product(range(m),range(n)) if edges[i][j])]
    rev=[(y,x) for y in product((0,1),repeat=n) for x in product((0,1),repeat=m)
           if all(y[j]==x[i] for j,i in product(range(n),range(m)) if edges[i][j])]
    assert set(pairs)==set(rev) and len(pairs)==2**k==2**expected
    class_edges=[[any(ip(V[:,i],V[:,j],G)!=0 for i in a for j in b) for b in classes] for a in classes]
    c=len(components(class_edges))
    assert c==k if not dependent else c==1 and k==2
    assert s.eye(G.rows)*G*s.eye(G.rows)==G
    return c,k,len(pairs)
W=s.Matrix(5,5,lambda i,j: 1 if i==j else F(1,3))
for i,j,v in [(0,1,F(4,5)),(0,2,F(1,2)),(1,2,F(2,5)),(3,4,F(1,9))]: W[i,j]=W[j,i]=v
classes=[[0],[1],[2],[3,4]]
def scores(A):
    n=A.rows
    def cmp(i,j): return all(A[i,k]<=A[j,k] for k in range(n) if k not in (i,j))
    return [sum(cmp(i,j) and not cmp(j,i) for j in range(n) if i!=j) for i in range(n)]
for p in permutations(range(5)):
    assert scores(W.extract(p,p))==[[0,1,2,3,3][i] for i in p]
print("120 role permutations preserve class membership",flush=True)
for phase in (s.S.One,s.I):
    G=W.applyfunc(s.sqrt);G[3,4]*=phase;G[4,3]*=s.conjugate(phase)
    assert all(s.expand(G[i,j]*s.conjugate(G[i,j])-W[i,j])==0 for i,j in product(range(5),repeat=2))
    assert all(s.simplify(G.extract(ids,ids).det()).is_positive for j in range(1,6) for ids in combinations(range(5),j))
    print("inherited phase",phase, "class components, shared dimension, coarse projectors",check(s.eye(5),G,classes,1),flush=True)
D=s.eye(5);D[0,1]=D[1,0]=F(1,2);D[3,4]=D[4,3]=F(1,3)
print("disconnected classes",check(s.eye(5),D,classes,3),flush=True)
print("orthogonal classes with supplied order",check(s.eye(5),s.eye(5),classes,4),flush=True)
assert scores(s.eye(5))==[0]*5
print("orthogonal common-witness tie: one class (no proper prefix)",flush=True)
V=s.Matrix([[1,1/s.sqrt(2),0],[0,1/s.sqrt(2),1]])
print("rank-loss control",check(V,s.eye(2),[[0],[1],[2]],2,True),flush=True)
print("identity preserved throughout; no read, prior access or physical succession",flush=True)
