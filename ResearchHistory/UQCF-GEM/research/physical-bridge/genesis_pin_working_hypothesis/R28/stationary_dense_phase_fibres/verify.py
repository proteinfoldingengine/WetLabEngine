import sympy as S
from itertools import combinations, permutations
I=S.I
R=S.Rational
simp=S.simplify
D=lambda q:S.diag(q,1)
A=lambda t:S.Matrix([[S.sqrt(t),-S.sqrt(1-t)],[S.sqrt(1-t),S.sqrt(t)]])
zero=lambda M: all(simp(e)==0 for e in M)
unit=lambda U:zero(U*U.H-S.eye(U.rows))
mod=lambda x:simp(x*S.conjugate(x))
F=lambda g,h,z:tuple(simp(h[b]*D(z)*g[b].H) for b in range(2))
# Cross-product factorization, no divisions by candidate entries.
a,b,c,d,z,w=S.symbols('a b c d z w')
assert S.expand((a*z+b)*(c*w+d)-(c*z+d)*(a*w+b)-(z-w)*(a*d-b*c))==0
print('Cross-product factorization: PASS')
# Complete double coset membership, including zeros, via shared bipartite phase propagation.
def same(X,Y):
    adj={k:[] for k in range(4)}
    for P,Q in zip(X,Y):
        for i in range(2):
            for j in range(2):
                p,q=P[i,j],Q[i,j]
                if simp(mod(p)-mod(q))!=0:return False
                if simp(p)==0:continue
                v=simp(q/p)
                adj[i].append((j+2,v));adj[j+2].append((i,simp(1/v)))
    # row variable L, column variable inverse R; L / invR = v.
    f={}
    for root in adj:
        if root in f:continue
        f[root]=S.Integer(1); stack=[root]
        while stack:
            u=stack.pop()
            for v,k in adj[u]:
                candidate=simp(f[u]/k)
                if v in f:
                    if simp(f[v]-candidate)!=0:return False
                else:f[v]=candidate;stack.append(v)
    return True
L1=S.diag(I,-1); L2=S.diag((3+4*I)/5,1); q=I
P=A(R(3,5)); Q=A(R(4,5))
g=(P,L1*P*D(q));h=(Q,L2*Q*D(q))
assert all(unit(U) and all(e!=0 for e in U) for U in (*g,*h))
assert same(F(g,h,I),F(g,h,-I))
assert not same(F(g,h,I),F(g,h,1))
assert not same(F(g,(Q,L2*Q*D(-I)),I),F(g,(Q,L2*Q*D(-I)),-I))
assert not same(F(g,(Q,A(R(2,3))),I),F(g,(Q,A(R(2,3))),-I))
# Zeros of candidate edges: equal-anchor relative 1 gives identity in block A.
assert same(F(g,g,1), (S.eye(2),S.eye(2)))
assert not same(F(g,g,1),F(g,g,-1))
# Actual complete class membership under representative gauges.
J=(D(I),D(I)); K=(D(-I),D(-I))
for X in (F(g,h,I),F(g,h,-I),F(g,g,1)):
    assert same(X,tuple(J[b]*X[b]*K[b] for b in range(2)))
print('Distinct dense anchor fibres: shared twist ambiguous; unequal twist and nonreplica injective; zeros and gauges PASS')
# Four-role table with locally fitting triangles but rank-four first-block Bloch Gram.
G=S.eye(4)
for i,a in enumerate([R(1,3),R(1,4),R(1,5)],1):G[0,i]=G[i,0]=a
assert G.det()==1-R(1,9)-R(1,16)-R(1,25)>0
assert G.rank()==4
L=[S.eye(2),L1,L2,D(-1)]
def rep(i,j):
    U=A((1+G[i,j])/2)
    return (U,L[j]*U*L[i].H)
# Reversal uses adjoint of the chosen representative.
def edge(i,j):return rep(i,j) if i<j else tuple(U.H for U in rep(j,i))
def spin(n):
    x,y,z=n;a=S.sqrt((1+z)/2); b=(x+I*y)/(2*a)
    return S.Matrix([[a,b],[-S.conjugate(b),a]])
# Every triple has explicit Bloch vectors by Gram construction.
rho=S.diag(R(1,3),R(1,3),R(1,6),R(1,6))
for i,j,k in combinations(range(4),3):
    a,b,c=G[i,j],G[i,k],G[j,k]; s=S.sqrt(1-a*a); x=(c-a*b)/s
    ns=[S.Matrix([0,0,1]),S.Matrix([s,0,a]),S.Matrix([x,S.sqrt(1-x*x-b*b),b])]
    assert all(simp(ns[u].dot(ns[v])-G[f,g0])==0 for u,f in enumerate((i,j,k)) for v,g0 in enumerate((i,j,k)))
    vs={role:(spin(n),L[role]*spin(n)) for role,n in zip((i,j,k),ns)}
    for U,V in vs.values():
        W=S.diag(U,V);assert unit(W) and zero(W*rho*W.H-rho)
    for f,g0 in combinations((i,j,k),2):
        X=tuple(simp(vs[g0][b]*vs[f][b].H) for b in range(2))
        assert same(X,edge(f,g0)) and all(simp(e)!=0 for U in X for e in U)
    # Static distinct images and invertible conjugation on a native record.
    E=S.diag(1,0,1,0); W=S.diag(*vs[j]); T=simp(W.H*E*W)
    assert T!=E and zero(W*T*W.H-E)
for p in permutations(range(4)):
    H=G.extract(p,p);assert H.det()==G.det() and H.rank()==4
    assert all(H.extract(t,t).det()>0 for t in combinations(range(4),3))
assert all(all(simp(e)!=0 for U in edge(i,j) for e in U) for i,j in combinations(range(4),2))
assert len({G[0,j] for j in (1,2,3)})==3
W=S.diag(D(I),D(I)); E=S.diag(1,0,1,0);assert zero(W.H*E*W-E) and zero(W*rho*W.H-rho)
print('Four full-support triple lifts, unequal anchors, 24 rank relabelings, exact rho, reversibility, silent identity PASS; det G =',G.det())
