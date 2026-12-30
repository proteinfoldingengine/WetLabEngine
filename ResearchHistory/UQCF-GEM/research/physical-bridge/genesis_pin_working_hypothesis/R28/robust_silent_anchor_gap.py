"""Exact deterministic verifier for ROBUST_SILENT_ANCHOR_GAP.
Direct 27D reconstruction adapted from inspected [270] anchor_direction_rank.py,
evidence bd9ec53f4b3bb6611fec811ad557b202a2b56776. No search or sampled claims.
"""
import sympy as S
from itertools import combinations
from fractions import Fraction
Q=S.Rational; ii=S.I; eta=1/S.sqrt(3)
I=S.eye(3); I6=S.eye(6); z,x,u=[I[:,i] for i in range(3)]
a,b=Q(9,14),Q(5,14)
D=S.diag(a,b); Ds=S.diag(S.sqrt(a),S.sqrt(b)); sx=S.Matrix([[0,1],[1,0]])
B0=S.Matrix([[a,-S.sqrt(3)/7],[-S.sqrt(3)/7,b]])
B1=S.Matrix([[a,-Q(3,7)],[-Q(3,7),b]])
N=0
def simp(m): return m.applyfunc(S.simplify)
def eq(x,y):
    global N
    d=x-y
    assert (simp(d)==S.zeros(*d.shape) if isinstance(d,S.MatrixBase) else S.simplify(d)==0), (x,y)
    N+=1
def yes(x):
    global N
    assert bool(x)
    N+=1
def tr(A):return S.simplify(S.trace(A))
def proj(v): return v*v.H
def e(i,j):return I6[:,i]*I6[:,j].T
def tau(A):return S.Matrix(2,2,lambda i,j:tr(A[3*i:3*i+3,3*j:3*j+3]))
def pull(M,H):return simp(tau(M.H*H*M))
def stock(M,H,B):return tr(pull(M,H)*B)
def rows(M):return [S.Matrix.hstack(M[i,:3].T,M[i,3:].T) for i in range(6)]
def mat(R):return S.Matrix.vstack(*[r[:,0].T.row_join(r[:,1].T) for r in R])
def diagnostic(M,B):
    Y=M*S.kronecker_product(B,proj(z))*M.H
    return S.simplify(Q(17,108)*tr(G[:3,:3]*Y[:3,:3]))
# Direct inherited 27D reconstruction: no six-slot stock matrix supplied.
basis=[I/S.sqrt(3),S.diag(1,-1,0)/S.sqrt(2),S.diag(1,1,-2)/S.sqrt(6)]
for i,j in combinations(range(3),2):
    F=I[:,i]*I[:,j].T
    basis.extend([(F+F.H)/S.sqrt(2),ii*(F-F.H)/S.sqrt(2)])
ks=[S.sqrt(Q(8,3))*basis[0]]+[f/S.sqrt(24) for f in basis[1:]]
W=S.Matrix.hstack(*[S.Matrix([k[r,i] for k in ks]) for i in (1,2) for r in range(3)])
n=(z+x+u)/S.sqrt(3)
V=S.Matrix.hstack(*[S.kronecker_product(W[:,j],n if j<3 else z) for j in range(6)])
G=simp(V.H*V); G24=S.diag(1,22,1,1,1,22)+21*eta*(e(1,5)+e(5,1))
eq(24*G,G24); eq(tau(G),S.eye(2)); yes(G.det()>0)
rays=[z,x,u]+[(p+c*q)/S.sqrt(2) for p,q in combinations((z,x,u),2) for c in (1,-1,ii,-ii)]
def direct(r):
    t=S.Matrix([tr(f.H*(6*proj(r)-I)/(3*S.sqrt(3))) for f in basis])
    eq(tr(t.H*t),1)
    return simp(18*V.H*S.kronecker_product(proj(t),I)*V)
H=[direct(r) for r in rays]; P=[e(i,i) for i in range(6)]
HH=e(1,5)+e(5,1); Hmean=[sum(H[k:k+4],S.zeros(6))/4 for k in (3,7,11)]
A0=(H[1]+H[2]-4*H[0]); A1=(H[1]-H[2])/3
eq((A0+A1)/2,P[1]);eq((A0-A1)/2,P[5]);eq((H[0]-P[1]-P[5])/eta,HH)
eq(4*(Hmean[0]-Q(9,4)*P[1]-P[5]-Q(3,2)*eta*HH),P[0])
eq(4*(Hmean[1]-P[1]-Q(9,4)*P[5]-Q(3,2)*eta*HH),P[3])
eq(4*(Hmean[2]-Q(9,4)*(P[1]+P[5]+eta*HH)),P[2]+P[4])
Kzx=Q(3,2)*e(1,0)+eta*e(5,0); Kzu=Q(3,2)*e(5,3)+eta*e(1,3)
Kxu=Q(3,2)*(e(1,2)+e(4,5)+eta*(e(4,1)+e(5,2)))
for k,F,sgn in [(3,Kzx,-1),(7,Kzu,-1),(11,Kxu,1)]:
    eq(H[k]-H[k+1],F+F.H);eq(H[k+2]-H[k+3],sgn*ii*(F-F.H))
eq(tau(Kzx),S.zeros(2));eq(tau(Kzu),S.zeros(2));eq(tau(Kxu),S.Matrix([[0,0],[3*eta,0]]))
for prior in (B0,B1):
    yes(prior.det()>0);eq(tr(prior),1)

# Independent exact rational arithmetic for the uniform analytic estimates.
eL,eU=Q(4,7),Q(7,12)
yes(eL*eL<eta*eta);yes(eta*eta<eU*eU)
d=Q(1,400); Xcap=Q(1,20); Ucap=Q(7,100)
eq(Xcap**2,d);yes(a*d/b<Ucap**2)
yes(1/(a*b)<Q(21,10)**2)
cross=(Q(21,10)+22*(Ucap+Xcap)+21*eU*Ucap*Xcap)/(21*eL)
eq(cross,Q(38263,96000));yes(cross<Q(2,5))
yes(2*eU*Xcap/3<Q(1,50))
yes(3*Ucap/(2*eL)<Q(3,16))
yes(1-d-Q(1,50)**2>Q(99,100)**2)
plane=Q(3,16)**2+((Q(2,5)+Q(1,50)*Q(3,16))/Q(99,100))**2
eq(plane,Q(505525,2509056));yes(plane<Q(9,20)**2)
cu=Ucap+eU*Q(9,20); ex=Xcap+eU
eq(cu,Q(133,400));eq(ex,Q(19,30))
bound=cu**2/a+ex**2/b
eq(bound,Q(103607,80000));eq(4*eta**2-bound,Q(9179,240000));yes(bound<4*eta**2)
def admitted(M):
    R=rows(M)
    for h in H:
        for prior in (B0,B1):eq(stock(M,h,prior),stock(I6,h,prior))
    for k0 in (3,7,11):
        for h in (H[k0]-H[k0+1],H[k0+2]-H[k0+3]):eq(pull(M,h),tau(h))
    eq(pull(M,G),S.eye(2))
    N0=sum((R[i].H*R[i] for i in (0,2,3,4)),S.zeros(2))
    eq(tr(D*N0),2)
    lam=S.simplify(1-stock(M,P[1]-P[5],S.diag(1,0)))
    eq(lam,S.simplify(b/a*tr(R[1][:,1].H*R[1][:,1])+tr(R[5][:,0].H*R[5][:,0])))
    return R,lam
zero=S.zeros(3,1)
R,lam=admitted(I6);eq(lam,0);yes(S.Matrix.hstack(*R[:3]).rank()==3)
def family(t):
    c=S.sqrt(1-t); s=S.sqrt(t); alpha=S.sqrt(a/b); beta=S.sqrt(b/a)
    g1=eta*c+ii*alpha*s; h1=eta*c+ii*beta*s
    Z=eta*(1+Q(14,15)*t)+ii*S.sqrt(Q(38,45)*t-Q(196,675)*t*t)
    g=S.simplify(S.expand_complex(Z/S.conjugate(g1)))
    h=S.simplify(S.expand_complex(S.conjugate((2*eta-Z)/h1)))
    Lx=1+Q(88,9)*t; Lu=1-Q(88,5)*t
    cc=S.sqrt((1+22*t)/(1+44*t)); ss=S.sqrt(22*t/(1+44*t))
    R=[S.Matrix.hstack(cc*S.sqrt(Lx)*z,ii*ss*S.sqrt(Lu)*z),
       S.Matrix.hstack(c*x,ii*alpha*s*u),S.Matrix.hstack(g*u,zero),
       S.Matrix.hstack(ii*ss*S.sqrt(Lx)*z,cc*S.sqrt(Lu)*z),
       S.Matrix.hstack(zero,h*x),S.Matrix.hstack(ii*beta*s*x,c*u)]
    return mat(R)
for t in (Q(1,1000),Q(1,100)):
    M=family(t);R,lam=admitted(M);eq(lam,14*t/9);yes(S.Matrix.hstack(*R[:3]).rank()==3)
    yes((lam<d) if t==Q(1,1000) else (lam>d))
    if t==Q(1,1000):
        U=I[:,[1,2,0]]
        R,lam=admitted(M*S.kronecker_product(S.eye(2),U));eq(lam,Q(7,4500));yes(S.Matrix.hstack(*R[:3]).rank()==3)
# Frozen M0 is silent, near pure anchors, Gram and actual stocks but fails signed Kxu.
gp=(1+ii*S.sqrt(2))/S.sqrt(3);gm=S.conjugate(gp)
M0=I6[:,[4,1,0,5,2,3]]*S.diag(1,1,1,gp,gm,1)
for h in H:
    for prior in (B0,B1):eq(stock(M0,h,prior),stock(I6,h,prior))
eq(pull(M0,G),S.eye(2));eq(pull(M0,Kzx),S.zeros(2));eq(pull(M0,Kzu),S.zeros(2));yes(pull(M0,Kxu)!=tau(Kxu))
eq(stock(M0,P[1]-P[5],S.diag(1,0)),1)
eq(diagnostic(M0,B0),0);eq(diagnostic(M0,B1),0)
# Frozen rank-two control: correct signed Kxu, stock means and Gram, wrong Kzx.
RR=[S.Matrix.hstack(x,zero),S.Matrix.hstack(x,zero),S.Matrix.hstack(u,zero),
    S.Matrix.hstack(zero,u),S.Matrix.hstack(zero,x),S.Matrix.hstack(zero,u)]
M2=mat(RR)
for h in P[0:2]+[P[3],P[5],P[2]+P[4],HH]:
    for prior in (B0,B1):eq(stock(M2,h,prior),stock(I6,h,prior))
eq(pull(M2,G),S.eye(2));eq(pull(M2,Kxu),tau(Kxu));yes(pull(M2,Kzx)!=S.zeros(2))
eq(stock(M2,P[1]-P[5],S.diag(1,0)),1)
eq(diagnostic(M2,B0),0);eq(diagnostic(M2,B1),0)
print("Every silent fully calibrated M has anchor leakage > 1/400, equivalently W < 399/400.")
print("Cauchy upper bound 103607/80000 < 4/3 by 9179/240000; exact, not sharp.")
print("Nonextremal admitted t=1/1000 leakage 7/4500 lies strictly inside neighborhood; t=1/100 outside.")
print("Identity and common pointer permutation pass; silent M0 fails Kxu; silent rank-two control fails Kzx.")
print("No full witness-free exclusion, empirical occurrence or adoption. Exact assertions:",N)

