"""Exact analytic endpoint and coefficient-span test, no random search.
Prospective scope 1844b7c5fbb7810a83d9067e67cda3073777e9ce."""
from inherited import *
k=3*rt(a)/(2*eta*rt(b)); ell=2*eta*rt(a)/(3*rt(b))
eq(ell**2,q(4,15))
dmax=a/4
# The fixed spectra diagonal contribution in real-prior probabilities vanishes
# under stock traces. No A0/A3 cross-effect, so remaining comparison difference
# is exactly linear in the two anchor matrices.
assert all(E[0,3]==E[3,0]==0 for E in effects)
v=sp.symbols('v0:24',real=True)
A=sp.Matrix(3,2,[v[2*i]+I*v[2*i+1] for i in range(6)])
C=sp.Matrix(3,2,[v[12+2*i]+I*v[13+2*i] for i in range(6)])
N=(3*identity[1]/2+eta*identity[5]).H*A
N2=(3*identity[5]/2+eta*identity[1]).H*C
ar=(A,*identity[1:3],C,*identity[4:])
neg=(-A,*identity[1:3],-C,*identity[4:])
lin=[sp.expand(sp.re(tr(B*(pull(E,tuple(r*Wi for r in ar))-pull(E,tuple(r*Wi for r in neg))))/2)) for E in effects for B in priors]
M=sp.Matrix([[sp.simplify(f.coeff(t)) for t in v] for f in lin])
L=sp.Matrix([[sp.simplify(f.coeff(t)) for t in v] for f in [sp.expand(g) for Q in (N,N2) for trQ in (tr(Q),tr(X*Q)) for g in (sp.re(trQ),sp.im(trQ))]])
print('combined linear span ranks',M.rank(),L.rank(),M.col_join(L).rank())
assert M.rank()==L.rank()==M.col_join(L).rank()==8
# Identity anchors yield no linear term; all other spectator terms cancel;
# diagonal A0/A3 contributions are zero independently for both exact stocks.
eq(M*sp.Matrix([sp.re(t) if i%2==0 else sp.im(t) for t in [*identity[0],*identity[3]] for i in (0,1)]),sp.zeros(30,1))
def audit(label,A,C,expect):
    rr=(A,*identity[1:3],C,*identity[4:])
    A,R,U,C,V,S=rr
    N=((3*R/2+eta*S).H*A).applyfunc(sp.simplify)
    N2=((3*S/2+eta*R).H*C).applyfunc(sp.simplify)
    Mlist=[(A.H*A,a),(R.H*R,a),(C.H*C,b),(S.H*S,b),(R.H*S+S.H*R,0),(U.H*U+V.H*V,1),(U.H*V+V.H*U,0)]
    ns=sum(sp.simplify(tr(M)-t)==0 and sp.simplify(tr(X*M))==0 for M,t in Mlist)
    prob=sum(sp.simplify(tr(B*(pull(E,tuple(r*Wi for r in rr))-pull(E,base))))==0 for E in effects for B in priors)
    K=((R+eta*S).H*U+V.H*(S+eta*R)).applyfunc(sp.simplify)
    G=(24*pull(gram,rr)-24*D).applyfunc(sp.simplify)==sp.zeros(2)
    rank=sp.Matrix.vstack(*(sp.Matrix(1,6,list(r)) for r in rr)).rank()
    vals=(prob,ns,G,K==target,A.rank(),N.rank(),N2==sp.zeros(2),rank,suff_leak(rr,z))
    print(label,vals,tuple(J(rr,B,z) for B in priors))
    assert vals==expect,(vals,expect)
    return rr,N,N2
C=z*sp.Matrix([[rt(3)/4,0]])+x*sp.Matrix([[rt(q(15,112)),0]])-u*sp.Matrix([[0,ell*rt(q(15,112))]])
lo=[]
for eps in (-1,1):
    r=rt(dmax);t=-eps*r;p=rt(dmax/(1+k*k))
    A=z*sp.Matrix([[r,t]])+(x-eps*k*u)*sp.Matrix([[p,eps*p]])
    eq(A.H*A,sp.diag(a/2,a/2));eq(C.H*C,D-A.H*A)
    rr,N,N2=audit('endpoint eps='+str(eps),A,C,(30,7,True,True,2,1,False,6,a/2))
    eq(tr(N));eq(tr(X*N));eq(tr(N2));eq(tr(X*N2));assert N2.rank()==2
    eq(fro2(A*sp.Matrix([1,-eps])/rt(2)),a/2)
    actual=[J(rr,B,z) for B in priors]
    for B,c,j in zip(priors,(rt(3)/7,q(3,7)),actual):eq(j,q(17,2592)*(a/2+eps*c*a/(2*rt(a*b))))
    assert (actual[1]-actual[0])*eps>0
    if eps==-1:lo=actual
    rot=tuple(P*r for r in rr)
    for E in effects:eq(pull(E,rot),pull(E,rr))
    eq(pull(gram,rot),pull(gram,rr))
    for B in priors:eq(J(rot,B,P*z),J(rr,B,z))
assert all(x>0 for x in lo)
assert a/2<q(41,126)
audit('identity',identity[0],identity[3],(30,7,True,True,1,0,True,6,a))
audit('silent rank equal',rows[0],rows[3],(30,7,True,True,2,2,True,5,0))
# Removing C breaks stock and Gram, but not all comparison conditions necessarily.
rr=(A,*identity[1:3],sp.zeros(3,2),*identity[4:])
eq(24*pull(gram,rr),24*D-C.H*C)
assert C.H*C!=sp.zeros(2)
for delta in (q(1,1000),):
    d=dmax+delta
    assert a-2*d<2*d # violates AM-GM necessitated by Re(conj(r)t)=-eps*d
print('sharp relaxed s²=',a/2,'simultaneous J minima=',tuple(lo),'strict below old floor; covariance, identity, rank-equal silence, removed A3 and above-bound controls')
