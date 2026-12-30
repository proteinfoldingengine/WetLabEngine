import itertools as it
import sympy as S
I=S.I; Q=S.Rational; E=S.eye(2)
def clean(M): return M.applyfunc(S.simplify)
def d(v): return S.diag(v,1)
def norm2(v): return S.simplify(v*S.conjugate(v))
def su(a,b): return S.Matrix([[a,b],[-S.conjugate(b),S.conjugate(a)]])
def block(A,B): return S.diag(A,B)
def unit(M): assert clean(M*M.H)==S.eye(M.rows)
def same(A,B): assert clean(A-B)==S.zeros(A.rows,A.cols)
A=su(S.sqrt(3)/2,Q(1,2)); x=I; y=(-3-4*I)/5; w=S.simplify(x*y)
def F(v): return clean(A*d(v)*A.H*d(v).H)
def a(v): return S.simplify(F(v)[0,0])
def gram(edges,n=4):
    G=S.eye(n)
    for (i,j),v in edges.items(): G[j,i]=v; G[i,j]=S.conjugate(v)
    return G
star={(0,j):A[0,0] for j in (1,2,3)}
good={**star,(1,2):a(x),(2,3):a(y),(1,3):a(w)}
bad={**good,(1,3):a(S.conjugate(w))}
assert a(x)*a(y)==Q(1,2) or S.simplify(a(x)*a(y))==Q(1,2)
assert S.simplify(w-S.conjugate(w))!=0
G=gram(good); B=gram(bad)
for i,j in good: assert norm2(good[i,j])==norm2(bad[i,j])
for v in (x,y,w,S.conjugate(w)):
    assert norm2(v)==1; unit(F(v)); assert S.simplify(F(v).det())==1
for M in (G,B):
    for ids in it.combinations(range(4),3):
        T=M.extract(ids,ids); assert S.simplify(T.det())==0
        for i,j in it.combinations(range(3),2): assert S.simplify(T.extract([i,j],[i,j]).det())>0
        # Explicit row-vector realization of each triple, then SU(2) lifts.
        b=T[1,0]; c=T[2,0]; e=T[2,1]; h=S.sqrt(1-norm2(b))
        U=[E,su(b,h),su(c,S.simplify((e-c*S.conjugate(b))/h))]
        for u in U: unit(u); assert S.simplify(u.det())==1
        for i,j in it.product(range(3),repeat=2): assert S.simplify((U[j]*U[i].H)[0,0]-T[j,i])==0
assert S.simplify(G.det())==0 and G.rank()==2
assert S.simplify(B.det())<0
for perm in it.permutations(range(4)):
    for M in (G,B): assert S.simplify(M.extract(perm,perm).det()-M.det())==0
    for ids in it.combinations(perm,3): assert S.simplify(B.extract(ids,ids).det())==0
Z=[1,1,x,w]; V=[S.eye(4)]+[block(clean(d(v).H*A*d(v)),E) for v in Z[1:]]
for i,j in it.product(range(4),repeat=2): assert S.simplify((V[j]*V[i].H)[0,0]-G[j,i])==0
rho=S.diag(Q(3,8),Q(3,8),Q(1,8),Q(1,8)); H=block(d(x),d(x))
# Native matrix units on sector pairs (0,2),(1,3).
N=[]
for sec in ((0,2),(1,3)):
    for i,j in it.product(sec,repeat=2):
        M=S.zeros(4); M[i,j]=1; N.append(M)
for u in V+[H]: unit(u); same(u*rho*u.H,rho)
for M in N: same(H.H*M*H,M); same(S.eye(4)*M,M)
# Fixed simultaneous basis change mixing spectral coordinates.
W=S.Matrix([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])/2
unit(W)
for u in V:
    same((W*u*W.H)*(W*rho*W.H)*(W*u.H*W.H),W*rho*W.H)
for i,j in it.product(range(4),repeat=2):
    L=V[i].H*N[1]*V[i]; R=V[j].H*N[2]*V[j]
    assert S.simplify(S.trace(W*rho*L*R*W.H)-S.trace(rho*L*R))==0
print('All four triples of both tables have exact SU(2) lifts; all 24 relabelings pass.')
print('Good Gram rank 2; bad Gram determinant:',S.simplify(B.det()))
print('Both separate squared-overlap tables and determinant ratios agree.')
print('Exact selected-state, identity, silent-sector and covariance controls pass.')
