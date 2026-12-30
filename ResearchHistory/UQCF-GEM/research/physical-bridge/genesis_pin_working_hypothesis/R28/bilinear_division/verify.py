"""Fixed exact controls for F16/Q02-R28-BILINEAR-DIVISION. No RNG."""
import sympy as S
from itertools import product
I = S.I
w = (-1+I*S.sqrt(3))/2
def z(x):
    return S.simplify(S.expand_complex(x))
def sm(m):
    return m.applyfunc(z)
def eq(a,b):
    return sm(a-b)==S.zeros(*a.shape)
idx=[(i,j) for i in range(4) for j in range(i,4)]
B=[]
for i,j in idx:
    q=S.zeros(4)
    q[i,j]=q[j,i]=1
    B.append(q)
def coords(q):
    return S.Matrix([q[i,j] for i,j in idx])
def transform(u):
    return S.Matrix.hstack(*(coords(sm(u.T*q*u)) for q in B))
def form(v):
    return sm(sum((c*q for c,q in zip(v,B)),S.zeros(4)))
def spaces(gens, orders):
    mats=[transform(u) for u in gens]
    roots={1:[1],2:[1,-1],3:[1,w,w.conjugate()]}
    out={}
    for inds in product(*(range(n) for n in orders)):
        vals=[roots[n][i] for n,i in zip(orders,inds)]
        stack=S.Matrix.vstack(*(sm(a-v*S.eye(10)) for a,v in zip(mats,vals)))
        # Exact algebraic domain; confirm every returned null vector directly.
        basis=[form(v) for v in stack.nullspace(iszerofunc=lambda x: z(x)==0)]
        assert all(eq(u.T*q*u,v*q) for q in basis for u,v in zip(gens,vals))
        if basis: out[inds]=basis
    return out
def detpoly(bs):
    ts=S.symbols('t:'+str(len(bs)), real=True)
    q=sum((a*b for a,b in zip(ts,bs)),S.zeros(4))
    return S.simplify(S.expand(q.det()))
def unit(q):
    return eq(q.conjugate().T*q,S.eye(4)) and q.T==q
def kron(a,b):return S.kronecker_product(a,b)
J=S.Matrix([[0,1],[-1,0]])
Q0=kron(J,J)
N=S.diag(1,w,1,1)
n=spaces([N],[3])
assert {k:len(v) for k,v in n.items()}=={(0,):6,(1,):3,(2,):1}
assert all(detpoly(bs)==0 for bs in n.values())
# In each support, direct rank-attaining examples (no numerical check).
assert S.diag(1,0,1,1).rank()==3
cross=S.zeros(4);cross[0,1]=cross[1,0]=1
assert cross.rank()==2 and eq(N.T*cross*N,w*cross)
corner=S.diag(0,1,0,0)
assert corner.rank()==1 and eq(N.T*corner*N,w.conjugate()*corner)
print("N: common-space dimensions 6,3,1; maximum ranks 3,2,1; no invertible form.")
R2=S.diag(1,w)
P=kron(R2,S.diag(1,w.conjugate()))
swap=S.Matrix([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]])
p=spaces([P,swap],[3,2])
assert {k:len(v) for k,v in p.items()}=={(0,0):4}
assert unit(Q0) and eq(P.T*Q0*P,Q0) and eq(swap.T*Q0*swap,Q0)
D=S.diag(I,1,1,1)
Q1=sm(D.conjugate()*Q0*D.conjugate())
assert unit(Q1) and eq(P.T*Q1*P,Q1) and eq(swap.T*Q1*swap,Q1)
assert S.Matrix.hstack(coords(Q0),coords(Q1)).rank()==2
assert detpoly(p[(0,0)])!=0
print("P: single four-dimensional character space; two distinct symmetric unitary forms (continuum).")
T=S.Matrix([[1,S.sqrt(2)],[S.sqrt(2),-1]])/S.sqrt(3)
A=kron(R2,S.eye(2))
B2=kron(sm(T*R2*T.T),S.eye(2))
a=spaces([A,B2],[3,3])
assert {k:len(v) for k,v in a.items()}=={(1,1):1}
q=a[(1,1)][0]
assert q.det()!=0 and S.Matrix.hstack(coords(q),coords(Q0)).rank()==1
assert eq(A.T*Q0*A,w*Q0) and eq(B2.T*Q0*B2,w*Q0)
print("#586 R and S certificate: single one-dimensional character space of invertible forms, Q0.")
eye=spaces([S.eye(4)],[1])
assert len(eye[(0,)])==10 and unit(S.eye(4))
print("Identity: ten-dimensional symmetric space, nonunique.")
# Change coordinates by a unitary mixing standard factors; validate form covariance directly.
W=S.Matrix([[1,0,0,1],[0,1,1,0],[0,1,-1,0],[1,0,0,-1]])/S.sqrt(2)
assert eq(W.H*W,S.eye(4))
At=sm(W*A*W.H)
Qt=sm(W.conjugate()*Q0*W.H)
assert unit(Qt) and eq(At.T*Qt*At,w*Qt)
assert eq((I*At).T*Qt*(I*At),-w*Qt)
assert eq(sm(W.T*Qt*W),Q0)
# Premise-removal: nonzero common eigenform in N can be singular; not a valid quadric.
assert n[(0,)] and all(detpoly(bs)==0 for bs in n.values())
print("Unitary transport and global-phase covariance; singular common forms rejected; swap accepted.")
