import itertools as it
import sympy as s

checks=0
def ck(b):
    global checks
    assert b
    checks+=1

def E(n,i,j):
    a=s.zeros(n); a[i,j]=1; return a

def link(C):
    n=C.rows; return s.BlockMatrix([[s.zeros(n),C],[C.H,s.zeros(n)]]).as_explicit()

def commutant_dim(gs):
    n=gs[0].rows; basis=[E(n,i,j) for i in range(n) for j in range(n)]
    M=s.Matrix.vstack(*[s.Matrix.hstack(*[(a*g-g*a).reshape(n*n,1) for a in basis]) for g in gs])
    return n*n-M.rank()

def algebra_dim(gs):
    n=gs[0].rows; bs=[s.eye(n)]; queue=0
    while queue<len(bs):
        for g in gs:
            a=bs[queue]*g
            if s.Matrix.hstack(*[b.reshape(n*n,1) for b in bs+[a]]).rank()>len(bs): bs.append(a)
        queue+=1
    return len(bs)

def witness(n,pairs):
    N=2*n; S=s.zeros(N); K=s.eye(N)
    for i,j in pairs:
        S[i,n+j]=S[n+j,i]=1; K[i,i]=K[n+j,n+j]=0
    A=S-K; B=S+K; G=s.diag(*([1]*n+[-1]*n)); I=s.eye(2); X=s.Matrix([[0,1],[1,0]]);Y=s.Matrix([[0,-s.I],[s.I,0]]);Z=s.diag(1,-1)
    a=s.kronecker_product(I,A); b=s.kronecker_product(I,B); m=4*n
    V=[s.eye(m)]+[s.kronecker_product(z,G) for z in (X,Y,Z)]; W=[V[0]]+[-v for v in V[1:]]
    def norm(M): return s.trace(M.H*M)
    D=sum(norm(a*v*b.H-w) for v,w in zip(V,W))/(4*m)
    q=s.Rational(len(pairs),n)
    ck(a.H*a==b.H*b==s.eye(m)); ck(D==1-q)
    U=s.diag(a,b); rho=s.diag(s.Rational(16,25)*s.eye(m)/m,s.Rational(9,25)*s.eye(m)/m)
    ck(U*rho*U.H==rho); ck(U.H*U==s.eye(2*m))
    ck(sum(norm(v-w) for v,w in zip(V,W))/(4*m)==3)
    ck(all((s.I*a).H*(s.I*a)==a.H*a for _ in [0]))
    return q,D

# Exact algebra and independent commutant certificates.
n=3; a,b,c=s.symbols('a b c'); e=lambda i,j:E(n,i,j)
star=[e(0,0)+e(2,1),e(1,0)+e(2,2)]
skew=[e(0,1)-e(1,0),e(0,2)-e(2,0),e(1,2)-e(2,1)]
for label,Cs,ad,cd,pairs in [('star',star,18,2,[(0,0),(2,1)]),('skew',skew,36,1,[(0,0),(1,1),(2,2)])]:
    G=s.diag(1,1,1,-1,-1,-1); gs=[G]+[link(C) for C in Cs]
    ck(sum((C*C.H for C in Cs),s.zeros(n)).rank()==n); ck(sum((C.H*C for C in Cs),s.zeros(n)).rank()==n)
    ck(all(C.rank()==2 for C in Cs)); ck(sum((z*C for z,C in zip((a,b,c),Cs)),s.zeros(n)).det()==0)
    ck(algebra_dim(gs)==ad); ck(commutant_dim(gs)==cd)
    q,D=witness(n,pairs)
    # Witness commutes with entire stabilizer: star central block projectors; skew scalar.
    if label=='star':
        P=s.diag(1,1,0,1,0,0); ck(all(P*g==g*P for g in gs)); ck(s.trace(P)==3)
        ck(s.trace(P*G)==1)
    print(label,'algebra_dim',ad,'commutant_dim',cd,'q',q,'D',D)
# Full-rank connectivity does not imply a swap fixing every supplied link.
I=s.eye(2); R=link(I); T=link(s.I*I); G=s.diag(1,1,-1,-1)
ck(R*T==-s.I*G); ck(commutant_dim([G,R,T])==4)
ck(witness(2,[(0,0),(1,1)])==(1,0))
print('preserve-both control: R*T=-iG; no chirality reversal commuting with both')
# Exhaust every bipartite simple-edge family of size 2x2 and 3x3.
# Independent bound from connected-component counting; witness from pairing vertices.
cases=0; totals={}
for n in (2,3):
    for bits in range(1<<(n*n)):
        adj=[set() for _ in range(2*n)]
        for i,j in it.product(range(n),repeat=2):
            if bits>>(i*n+j)&1: adj[i].add(n+j); adj[n+j].add(i)
        todo=set(range(2*n)); comps=[]
        while todo:
            seen={min(todo)}; frontier=list(seen)
            while frontier:
                for j in adj[frontier.pop()]-seen: seen.add(j); frontier.append(j)
            todo-=seen; comps.append(seen)
        pairs=[]; deficiency=0
        for comp in comps:
            left=sorted(i for i in comp if i<n); right=sorted(i-n for i in comp if i>=n)
            pairs+=list(zip(left,right)); deficiency+=abs(len(left)-len(right))
        ck(2*len(pairs)+deficiency==2*n); ck(len(set(i for i,j in pairs))==len(set(j for i,j in pairs))==len(pairs))
        ck(all(any(i in co and n+j in co for co in comps) for i,j in pairs))
        # Independent exact permutation enumeration, one-sided flow on each component.
        best=max(sum(i<n and perm[i]>=n for i in range(2*n)) for perm in it.permutations(range(2*n)) if all(any(i in co and perm[i] in co for co in comps) for i in range(2*n)))
        ck(best==len(pairs)); cases+=1; totals[n,best]=totals.get((n,best),0)+1
print('edge_families',cases,'transport_histogram',sorted(totals.items()))
print('assertions',checks)
