"""Exact finite-QM controls. No random sampling, external data or archive rerun."""
import sympy as S
from itertools import permutations
Q=S.Rational
I=S.eye(3)
z,x,u=[I[:,k] for k in range(3)]
a=Q(9,14); h=Q(17,108); w=a*h/48
P=lambda q:q*q.H
kr=S.kronecker_product
def vec(M):return S.Matrix(list(M))
def tok(q):return vec((2*P(q)-I/3)/S.sqrt(3))
def inner(a,b):return S.simplify((a.H*b)[0])
C=0
def check(p):
    global C
    assert bool(p)
    C+=1
def eq(a,b):check(S.simplify(a-b)==0)
def mat(A,B):
    check(A.shape==B.shape)
    for v in A-B:eq(v,0)
def norm(v):return inner(v,v)
def tr(M):return S.simplify(S.trace(M))
def proj(v):return v*v.T
def psd2(A):return A[0,0]>=0 and A[1,1]>=0 and A.det()>=0

e1=vec((x*z.H+z*x.H)/S.sqrt(2))
e2=vec(S.I*(x*z.H-z*x.H)/S.sqrt(2))
d=(tok(x)+tok(z))/2
dhat=S.sqrt(3)*d
f=vec((x*u.H+u*x.H)/S.sqrt(2))
basis=S.Matrix.hstack(e1,e2,dhat,f)
mat(basis.H*basis,S.eye(4))
quiet=[z,x,u,(x+u)/S.sqrt(2),(x+S.I*u)/S.sqrt(2),(u+z)/S.sqrt(2),(u+S.I*z)/S.sqrt(2)]
V=S.Matrix.hstack(*map(tok,quiet))
G=V.H*V
check(V.rank()==7)
mat(V.H*S.Matrix.hstack(e1,e2),S.zeros(7,2))
check(G.det()>0)
lam=1/tr(G.inv())
check(lam>0)
# trace(G^-1) is a valid reciprocal frame lower bound; direct exact
# positive-principal-minor check corroborates the weaker bound.
for k in range(1,8):check(S.simplify((G-lam*S.eye(7))[:k,:k].det())>0)
print("quiet rank",V.rank(),"certified lambda",lam)
directions=[S.Matrix([1,0]),S.Matrix([Q(3,5),Q(4,5)]),S.Matrix([Q(3,5),-Q(4,5)])]
c=[Q(7,16),Q(25,32),Q(25,32)]
rho=S.sqrt(Q(2,3))
vs=[]
for v in directions:
    q=(x+(v[0]-S.I*v[1])*z)/S.sqrt(2)
    t=tok(q);vs.append(t)
    mat(t,d+rho*(v[0]*e1+v[1]*e2))
    eq(norm(t),1)
    eq(norm(t-d),Q(2,3))
for perm in permutations(range(3)):
    mat(sum((c[i]*proj(directions[i]) for i in perm),S.zeros(2)),S.eye(2))
    check(all(c[i]>0 for i in perm))
    mat(sum((c[i]*proj(S.diag(1,-1)*directions[i]) for i in perm),S.zeros(2)),S.eye(2))
    check(all(inner(directions[i],directions[j])!=0 for i,j in ((0,1),(0,2),(1,2))))
kap=tr(sum((ci*(d*d.H)/rho**2 for ci in c),S.zeros(9)))
eq(kap,1)
# Clustered directions admit a signed but no positive resolution.
cluster=[directions[0],directions[1],S.Matrix([Q(4,5),Q(3,5)])]
R=S.Matrix([[v[0]**2, v[0]*v[1], v[1]**2] for v in cluster]).T
weights=R.inv()*S.Matrix([1,0,1])
check(any(q<0 for q in weights));mat(sum((weights[i]*proj(cluster[i]) for i in range(3)),S.zeros(2)),S.eye(2))
check(S.Matrix.hstack(proj(cluster[0]).reshape(4,1),proj(cluster[1]).reshape(4,1),proj(cluster[1]).reshape(4,1)).rank()==2)
print("positive weights",c,"cluster signed weights",list(weights),"kappa",kap)
n=(z+x+u)/S.sqrt(3);p0=I-P(z);L0=p0*(I-P(n))*(I-P((z+x)/S.sqrt(2)))*p0
E=kr(P(z),L0.H*L0)
eq(inner(n,L0.H*L0*n),h)
B0=S.diag(a,1-a)
Bs=[B0,S.Matrix([[a,-S.sqrt(12)/14],[-S.sqrt(12)/14,1-a]]),S.Matrix([[a,Q(1,5)+S.I/7],[Q(1,5)-S.I/7,1-a]])]
for B in Bs:check(psd2(B.H*B));check(B.det()>0)
Z=kr(z,n);X=kr(x,n);U=kr(u,z);zero=S.zeros(9,1)
L=w/32
records=[]
for sgn,target in ((1,Q(435,256)),(-1,Q(611,256))):
    k=-L+sgn*S.sqrt(2*L*w)
    h1=w-L/2-k
    h2=w-L/2-Q(3,8)*k
    check(h1>0 and h2>0)
    b1=S.sqrt(h1/(a*h));b2=S.I*S.sqrt(h2/(a*h));bq=sgn*S.sqrt(L/(a*h))
    eq(S.sqrt(2)*a*h*b1*bq,k)
    J=h1+h2+L;eq(J,target*w)
    alpha=S.simplify(J/(a*h));check(0<alpha<1)
    M1=S.Matrix.hstack(b1*Z,zero);M2=S.Matrix.hstack(b2*Z,zero)
    Mq=S.Matrix.hstack(bq*Z,zero);M0=S.Matrix.hstack(S.sqrt(1-alpha)*X,U)
    W=kr(e1,M1)+kr(e2,M2)+kr(dhat,Mq)+kr(f,M0)
    mat(W.H*W,S.eye(2))
    Ms=[M1,M2,Mq,M0]
    def weight(M,B):return tr(E*M*B*M.H)
    masses=[]
    for B in Bs:
        eq(sum(weight(M,B) for M in Ms),J)
        qmass=[weight(kr(tok(q).H,S.eye(9))*W,B) for q in quiet]
        fm=[weight(kr(v.H,S.eye(9))*W,B) for v in vs]
        for q,m in zip(quiet,qmass):eq(m,L*inner(tok(q),dhat)**2)
        for m in fm:eq(m,rho**2*w)
        masses.append(qmass+fm)
        eq(sum(c[i]*fm[i]/rho**2 for i in range(3)),2*w)
        # Positive-frame inequality at exact L; both endpoints bound J.
        check(S.simplify((S.sqrt(2*w)-S.sqrt(L))**2+L)<=J)
        check(J<=S.simplify((S.sqrt(2*w)+S.sqrt(L))**2+L))
        check(L<=sum(qmass)/lam)
    records.append(masses)
    print("sign",sgn,"J/w",S.simplify(J/w),"allocation",alpha)
for A,B in zip(*records):
    for aa,bb in zip(A,B):eq(aa,bb)
# Exact zero quiet limit (same exact focus) and finite interval example.
ell=w/16; mlo=7*w/4;mhi=9*w/4
check(ell<mlo/4)
lo=S.simplify(ell+(S.sqrt(mlo)-S.sqrt(ell))**2)
hi=S.simplify(ell+(S.sqrt(mhi)+S.sqrt(ell))**2)
eq(lo/w,Q(15,8)-S.sqrt(7)/4);eq(hi/w,Q(25,8))
check(0<lo<2*w<hi)
eq((S.sqrt(2*w)-S.sqrt(0))**2,2*w)
Wsilent=kr(f,S.Matrix.hstack(X,U));mat(Wsilent.H*Wsilent,S.eye(2))
for B in Bs:
    for v in vs+list(map(tok,quiet)):eq(tr(E*(kr(v.H,S.eye(9))*Wsilent)*B*(kr(v.H,S.eye(9))*Wsilent).H),0)
# Signed weights must use sign-aware lower/upper endpoints.
check(sum(weights)==2)
for shift in (0,Q(1,4)):
    H=S.diag(w*(1+shift),w*(1-shift))
    vals=[inner(v,H*v) for v in cluster]
    eq(sum(weights[i]*vals[i] for i in range(3)),tr(H))
    eps=w/10
    signed_radius=sum(abs(a)*eps for a in weights)
    check(signed_radius>=sum(weights)*eps)
print("example interval J/w",S.simplify(lo/w),S.simplify(hi/w))
print("all ten projected masses agree across alternate isometries and three priors")
print("exact assertions",C)
