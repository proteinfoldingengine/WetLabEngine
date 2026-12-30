"""Actual-prior stock floor counterexamples; exact algebraic controls.
27D reconstruction and effect identities are reused from [266], independently
compared with closed formula and tested on the new explicit family.
"""
import sympy as S
from itertools import combinations
from math import prod
Q=S.Rational; I=S.eye(3); I6=S.eye(6); ii=S.I
z,x,u=[I[:,i] for i in range(3)]; eta=1/S.sqrt(3); n=(z+x+u)/S.sqrt(3)
count=0
def eq(a,b):
    global count
    d=a-b
    assert ((d.applyfunc(S.simplify)==S.zeros(*d.shape)) if isinstance(d,S.MatrixBase) else S.simplify(d)==0), (a,b)
    count+=1
def neq(a,b):
    global count
    d=a-b
    assert ((d.applyfunc(S.simplify)!=S.zeros(*d.shape)) if isinstance(d,S.MatrixBase) else S.simplify(d)!=0), (a,b)
    count+=1
def ck(b):
    global count
    assert bool(b)
    count+=1
def simp(A):return A.applyfunc(S.simplify)
def p(v):return v*v.H
def kron(A,B):return S.kronecker_product(A,B)
def tau(A):return S.Matrix(2,2,lambda i,j:S.trace(A[3*i:3*i+3,3*j:3*j+3]))
def e(i,j):return I6[:,i]*I6[:,j].T
# Reconstruct each physical stock projector directly from the inherited basis.
basis=[I/S.sqrt(3),S.diag(1,-1,0)/S.sqrt(2),S.diag(1,1,-2)/S.sqrt(6)]
for i,j in combinations(range(3),2):
    h=I[:,i]*I[:,j].T
    basis += [(h+h.H)/S.sqrt(2),ii*(h-h.H)/S.sqrt(2)]
ks=[S.sqrt(Q(8,3))*basis[0]]+[a/S.sqrt(24) for a in basis[1:]]
W=S.Matrix.hstack(*[S.Matrix([k[r,i] for k in ks]) for i in (1,2) for r in range(3)])
V=S.Matrix.hstack(*[kron(W[:,j],n if j<3 else z) for j in range(6)])
G=simp(V.H*V)
g=S.diag(1,22,1,1,1,22)/24; g[1,5]=g[5,1]=7/(8*S.sqrt(3))
eq(G,g);eq(tau(G),S.eye(2));ck(G.det().is_positive)
def direct(q):
    t=S.Matrix([S.trace(a.H*(6*p(q)-I)/(3*S.sqrt(3))) for a in basis])
    eq((t.H*t)[0],1)
    return simp(18*V.H*kron(p(t),I)*V)
def formula(q):
    F=I+p(q); phi=[F[r,i] for i in (1,2) for r in range(3)]
    return simp(S.Matrix(6,6,lambda i,j:S.conjugate(phi[i])*phi[j]*(1 if i//3==j//3 else eta)))
rays=[z,x,u]+[(a+alpha*b)/S.sqrt(2) for a,b in combinations((z,x,u),2) for alpha in (1,-1,ii,-ii)]
H=[direct(q) for q in rays]
for h,q in zip(H,rays):eq(h,formula(q))
Hz,Hx,Hu=H[:3]
Fzx,Fzu,Fxu=[sum(H[k:k+4],S.zeros(6))/4 for k in (3,7,11)]
P=[e(i,i) for i in range(6)]
X=Hx+Hu-4*Hz; Y=(Hx-Hu)/3
eq((X+Y)/2,P[1]);eq((X-Y)/2,P[5])
C=e(1,5)+e(5,1)
eq((Hz-P[1]-P[5])/eta,C)
eq(4*(Fzx-Q(9,4)*P[1]-P[5]-Q(3,2)*eta*C),P[0])
eq(4*(Fzu-P[1]-Q(9,4)*P[5]-Q(3,2)*eta*C),P[3])
eq(4*(Fxu-Q(9,4)*(P[1]+P[5]+eta*C)),P[2]+P[4])
K=Q(3,2)*(e(1,2)+e(4,5)+eta*(e(4,1)+e(5,2)))
Kzx=Q(3,2)*e(1,0)+eta*e(5,0)
Kzu=Q(3,2)*e(5,3)+eta*e(1,3)
for k,F,sgn in [(3,Kzx,-1),(7,Kzu,-1),(11,K,1)]:
    eq(H[k]-H[k+1],F+F.H)
    eq(H[k+2]-H[k+3],sgn*ii*(F-F.H))
eq(tau(K),S.Matrix([[0,0],[3*eta,0]]))
eq(tau(Kzx),S.zeros(2));eq(tau(Kzu),S.zeros(2))
D=H[13]-H[14]
px=S.diag(1,0);pu=S.diag(0,1);sx=S.Matrix([[0,1],[1,0]])
sy=S.Matrix([[0,ii],[-ii,0]]); Bi=S.eye(2)/2+sy/4
ck(Bi.det().is_positive)
def pull(m,h):return simp(tau(m.H*h*m))
def response(m,h,B):return S.simplify(S.trace(pull(m,h)*B))
def diagnostic(m,B,zz=z,GG=G):
    N=m*kron(B,p(zz))*m.H
    return S.simplify(Q(17,108)*S.trace(GG[:3,:3]*N[:3,:3]))
eq(response(I6,D,Bi),-3*eta/2)

a,b=Q(9,14),Q(5,14)
B0=S.Matrix([[a,-S.sqrt(3)/7],[-S.sqrt(3)/7,b]])
B1=S.Matrix([[a,-Q(3,7)],[-Q(3,7),b]])
D0=S.diag(a,b)
for B in (B0,B1,Bi):
    eq(S.trace(B),1);ck(B[0,0]>0);ck(B.det().is_positive)
def fam(n):
    m=(14-5*n)/9
    c=S.sqrt((9-5*n)/(14-10*n))
    s=S.sqrt(1-c*c)
    t=2-S.sqrt(2-n)
    v=S.sqrt(2-m-t*t)
    zero=S.zeros(1,3)
    rows=[(c*S.sqrt(m)*u.T,ii*s*S.sqrt(n)*u.T),
          (x.T,zero),
          ((t*z+v*u).T,zero),
          (ii*s*S.sqrt(m)*u.T,c*S.sqrt(n)*u.T),
          (zero,S.sqrt(2-n)*x.T),
          (zero,z.T)]
    return simp(S.Matrix.vstack(*[r.row_join(q) for r,q in rows]))
def actual(m):
    for h in H:
        for B in (B0,B1):
            eq(response(m,h,B),response(I6,h,B))
def harmonics(m):
    for k in (3,7,11):
        for h in (H[k]-H[k+1],H[k+2]-H[k+3]):
            eq(pull(m,h),tau(h))
floor=Q(17,4032)
for B in (B0,B1):eq(diagnostic(I6,B),floor)
N=S.symbols('n',real=True)
m=(14-5*N)/9
eq(a*m+b*N,1)
eq(a*(2-m)+b*(2-N),1)
eq(324*(2-N)-(25-7*N)**2,(1-N)*(49*N+23))
cs=(9-5*N)/(14-10*N)
eq(a*m*cs+b*N*(1-cs),a)
eq(a*m*(1-cs)+b*N*cs,b)
# Test three members: explicit full-rank counterexample, identity comparison,
# and rank-deficient exploratory boundary (allowed logical recoverability).
M=fam(Q(1,25))
for n,Jratio,rank in ((Q(1,25),Q(9,25),6),(S.Integer(1),S.Integer(1),6),(S.Integer(0),6-4*S.sqrt(2),5)):
    A=fam(n);actual(A);harmonics(A)
    eq(pull(A,G),S.eye(2))
    eq(response(A,D,Bi),-3*eta/2)
    ck(A.rank()==rank)
    for B in (B0,B1):eq(diagnostic(A,B),floor*Jratio)
    if n!=1:
        neq(pull(A,P[3]),tau(P[3]))
        neq(response(A,P[3],px),response(I6,P[3],px))
        ck((1-Jratio).is_positive)
# Full coefficient determinant nonzero at rational example; independent row model.
ck(M.det()!=0)
eq(M[2,0],Q(3,5));eq(M[2,2],2*S.sqrt(6)/15);eq(M[4,4],Q(7,5))
eq(pull(M,P[1]),px);eq(pull(M,P[5]),pu)
eq(pull(M,P[2]+P[4]),S.diag(Q(7,15),Q(49,25)))
eq(response(M,P[0],D0),a);eq(response(M,P[3],D0),b)
eq(response(M,P[0],sx),0);eq(response(M,P[3],sx),0)
eq(pull(M,K),tau(K));eq(pull(M,Kzx),tau(Kzx));eq(pull(M,Kzu),tau(Kzu))
# Prior silence matches actual stock and logical Gram but fails signed probe.
gp=(1+ii*S.sqrt(2))/S.sqrt(3);gm=S.conjugate(gp)
M0=I6[:,[4,1,0,5,2,3]]*S.diag(1,1,1,gp,gm,1)
actual(M0);eq(pull(M0,G),S.eye(2));eq(diagnostic(M0,B0),0)
eq(response(M0,D,Bi),3*eta/2)
# Weighted logical swap on all pointers preserves actual faithful priors,
# flips signed orientation and remains silent, but violates global Gram.
Sswap=S.Matrix([[0,S.sqrt(a/b)],[S.sqrt(b/a),0]])
for B in (B0,B1):eq(Sswap*B*Sswap.H,B)
bad=M0*kron(Sswap,I)
actual(bad);eq(response(bad,D,Bi),-3*eta/2)
eq(diagnostic(bad,B0),0);eq(pull(bad,G),S.diag(b/a,a/b))
neq(pull(bad,G),S.eye(2))
# Perturb one cross coefficient: preservation of the signed harmonic fails.
bad2=M.copy();bad2[2,0]=0
neq(response(bad2,D,Bi),-3*eta/2);neq(pull(bad2,G),S.eye(2))
# Covariant simultaneous pointer relabeling changes no response or diagnostic.
U=S.diag(I[:,[1,2,0]],I[:,[1,2,0]])
Mp=U*M*U.H
for h in H:
    for B in (B0,B1,Bi):eq(response(Mp,U*h*U.H,B),response(M,h,B))
eq(pull(Mp,U*G*U.H),S.eye(2))
eq(diagnostic(Mp,B0,U[:3,:3]*z,U*G*U.H),floor*Q(9,25))
print('Full-rank M at n=1/25; actual prior stock equal; all complex phase differences equal; global Gram I2.')
print('Signed probe',response(M,D,Bi),'identity J',floor,'candidate J',diagnostic(M,B0),'ratio',Q(9,25))
print('n=0 rank-5 logical-isometric boundary, ratio',6-4*S.sqrt(2),'; n=1 ratio 1.')
print('Prior silent M0 wrong signed probe; weighted swap silent and signed-correct but Gram diag(5/9,9/5) rejected.')
print('Exact 27D/closed-form comparisons, family algebra, premise-removal, exact controls, co-permutation.')
print('Exact assertions:',count)

