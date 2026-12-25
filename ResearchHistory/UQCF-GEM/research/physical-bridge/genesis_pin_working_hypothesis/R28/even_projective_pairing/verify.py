import sympy as s
from itertools import product
I=s.I
eye=s.eye(2)
X=s.Matrix([[0,1],[1,0]])
Z=s.diag(1,-1)
J=X*Z
T=s.kronecker_product
P=[T(A,B) for A,B in product((eye,X,Z,J),repeat=2)]
PG=[T(X,eye),T(Z,eye),T(eye,X),T(eye,Z)]
WZ=s.diag(1,I,-1,-I)
WX=s.zeros(4)
for j in range(4): WX[(j+1)%4,j]=1
W=[WX**a*WZ**b for a,b in product(range(4),repeat=2)]
def simplify(M): return M.applyfunc(s.simplify)
def vec(M): return s.Matrix(list(M))
def scalar(M):
    a=s.simplify(M[0,0])
    assert simplify(M-a*s.eye(4))==s.zeros(4)
    return a
def phases(group):
    return {scalar(A*B*A.H*B.H) for A,B in product(group,repeat=2)}
def span(group): return s.Matrix.hstack(*(vec(A) for A in group)).rank()
assert span(P)==span(W)==16
assert phases(P)=={1,-1}
assert phases(W)=={1,-1,I,-I}
basis=[]
for a in range(4):
    for b in range(a,4):
        M=s.zeros(4); M[a,b]=M[b,a]=1
        basis.append(M)
def coords(M): return s.Matrix([M[a,b] for a in range(4) for b in range(a,4)])
def congr(U): return s.Matrix.hstack(*(coords(U.T*M*U) for M in basis))
C=[congr(U) for U in PG]
sol=[]
for ch in product((1,-1),repeat=4):
    ker=s.Matrix.vstack(*(A-v*s.eye(10) for A,v in zip(C,ch))).nullspace()
    if ker:
        assert len(ker)==1
        q=sum((v*M for v,M in zip(ker[0],basis)),s.zeros(4))
        assert q.det()!=0
        assert simplify(q.H*q)==s.eye(4)
        sol.append((ch,q))
assert len(sol)==10
# Independent direct tensor construction of nine symmetric x symmetric plus J x J.
direct=[Q for Q in P if Q.T==Q]
assert len(direct)==10
def sig(Q,groups):
    j=next((a,b) for a,b in product(range(4),repeat=2) if Q[a,b])
    return tuple(s.simplify((U.T*Q*U)[j]/Q[j]) for U in groups)
assert {sig(Q,PG) for Q in direct}=={ch for ch,q in sol}
for q in direct:
    assert q.H*q==s.eye(4)
    for U in P: assert U.T*q*U in (q,-q)
A,B=congr(WX),congr(WZ)
assert A*B==-B*A
# A common eigenvector cannot have nonzero eigenvalues in this sector.
assert A.det()!=0 and B.det()!=0
# rephase and change the common coordinates via a fixed unitary permutation.
V=s.eye(4)[[2,0,3,1],:]
GP=[I*V*U*V.T for U in PG]
assert len({sig(V*Q*V.T,GP) for Q in direct})==10
for Q in direct:
    q=V*Q*V.T
    for U in GP: assert U.T*q*U in (q,-q)
# Reducible identity and order-three 3+1 diagonal: maximal ranks 3,2,1.
assert congr(s.eye(4))==s.eye(10)
# Use a formal residue class, avoiding algebraic-root numerical comparisons.
weights=(0,0,0,1)
supports=[[(a,b) for a in range(4) for b in range(a,4) if (weights[a]+weights[b])%3==k] for k in range(3)]
assert list(map(len,supports))==[6,3,1]
maxr=[]
for entries in supports:
    M=s.zeros(4)
    for a,b in entries: M[a,b]=M[b,a]=s.Symbol('q%d%d'%(a,b))
    assert s.expand(M.det())==0
    maxr.append(M.rank())
assert maxr==[3,2,1]
# Fixed prior scope seed. Orthogonality and orbit spanning checked exactly.
seed=s.Matrix([1+2*I,3+5*I,7+11*I,13+17*I])
n=s.simplify((seed.H*seed)[0])
rays=[U*seed for U in P]
def mag(u,v): return s.simplify((u.H*v)[0]*s.conjugate((u.H*v)[0])/n**2)
vals=[mag(seed,u) for u in rays[1:]]
sp=s.Matrix.hstack(*rays).rank()
assert sp==4 and all(v!=1 for v in vals)
connected=all(v>0 for v in vals)
unique=len(set(vals))==15
# Pairwise color identity reconstructs entire 16x16 stock orbit (not just first row).
labels=list(product(range(4),repeat=2))
def bitxor(a,b): return a^b
index={lab:i for i,lab in enumerate(labels)}
allvals=[s.Integer(1)]+vals
assert all(mag(rays[a],rays[b])==allvals[index[tuple(bitxor(x,y) for x,y in zip(labels[a],labels[b]))]] for a,b in product(range(16),repeat=2))
# In each factor indexing 0=I,1=X,2=Z,3=XZ, XOR is multiplication modulo phase.
print('Weyl and Pauli ordinary span: 16,16; commutator phases: 4,2; 256 ordered pairs each')
print('Weyl congruence anticommutator: exact; common lines 0')
print('Pauli common lines: 10; tensor controls 10; ranks 4 each')
print('Gauge/permutation control passed; identity dim 10; reducible 3+1 max ranks',maxr)
print('Pauli orbit rank',sp,'connected',connected,'distinct overlap colors',len(set(vals)))
print('Pauli orbit full projective unitary group certified exactly 16 translations:',bool(connected and unique))
print('No physical transformation or event inferred.')
