"""Exact deterministic verifier for SILENT_FIXED_ANCHOR_COMPLETION.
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

# Analytic scalar checks: use weighted anchor masses, not sampled states.
eta2=eta**2
Ax,Bx,Bproj,delta,gx,Au,Bu,cu,cx=S.symbols("Ax Bx Bproj delta gx Au Bu cu cx", real=True)
# Weighted Gram anchor x budget.
expr=22*(Ax+Bx)+42*eta*cx
eq(expr.subs(cx,(delta-Ax-eta2*Bproj)/(2*eta)),Ax+22*Bx-7*Bproj+21*delta)
eq(22-24*b,Q(94,7))
eq((22-24*b-a-22*b)/21,Q(23,98))
eq(Q(23,98)/a,Q(23,63))
# E_u=0: q=-eta*v, c_u=-eta Au, c_x=+eta Au, B_u=eta^2 Au.
eq((22*(Au+Bu)+42*eta*cu).subs({Bu:eta2*Au,cu:-eta*Au}),Q(46,3)*Au)
eq(22-24*a,Q(46,7))
eq((22-24*a)/Q(46,3),Q(3,7))
eq(S.expand((a-Au)*(b-eta2*Au)-eta2*Au**2),a*b-(b+eta2*a)*Au)
eq(a*b/(b+eta2*a),Q(45,112))
yes(Q(45,112)<Q(3,7))
eq(Q(3,7)-Q(45,112),Q(3,112))
print("Exact weighted-Gram bounds: ||C_x||^2 >= 23/63; E_u=0 requires incompatible 3/7 <= Au <= 45/112.")
# Actual row controls, not a sampled search.
gp=(1+ii*S.sqrt(2))/S.sqrt(3);gm=S.conjugate(gp)
M0=I6[:,[4,1,0,5,2,3]]*S.diag(1,1,1,gp,gm,1)
for M in (I6,M0):
    R=rows(M); R0,R1,R2,R3,R4,R5=R
    for h in H:
        for prior in (B0,B1):eq(stock(M,h,prior),stock(I6,h,prior))
    eq(pull(M,G),S.eye(2));eq(pull(M,Kzx),S.zeros(2));eq(pull(M,Kzu),S.zeros(2))
    Ax0=tr(D*R1.H*R1); Bx0=tr(D*R5.H*R5)
    eq(Ax0,a);eq(Bx0,b);eq(tr(D*(R1.H*R5+R5.H*R1)),0)
    span=S.Matrix.hstack(R0,R1).columnspace(); L=S.Matrix.hstack(*span); PL=simp(L*(L.H*L).inv()*L.H)
    C=simp(PL*(R1+eta*R5));E=simp(R5+eta*R1)
    yes(tr(C[:,0].H*C[:,0])>=Q(23,63));yes(E[:,1]!=S.zeros(3,1))
    yes(C.rank()+E.rank()>=3)
eq(pull(I6,Kxu),tau(Kxu));yes(pull(M0,Kxu)!=tau(Kxu))
yes(S.Matrix.hstack(*rows(I6)[:3]).rank()==3);yes(S.Matrix.hstack(*rows(M0)[:3]).rank()==2)
print("Identity passes full calibration but not silence; inherited M0 is silent and fails oriented Kxu. Both pass anchor bounds.")
# Explicit premise-removal controls: weighted anchor means and real cross zero but no logical Gram.
Z=S.zeros(3,1); L=S.Matrix.hstack(z,x); PL=L*L.H
R0=S.Matrix.hstack(z,Z);R3=S.Matrix.hstack(Z,z)
for R1,R5,which in [(S.Matrix.hstack(Z,S.sqrt(a/b)*x),S.Matrix.hstack(Z,u),"C_x"),(S.Matrix.hstack(x,Z),S.Matrix.hstack(S.sqrt(b/a)*u,Z),"E_u")]:
    eq(tr(D*R1.H*R1),a);eq(tr(D*R5.H*R5),b)
    eq(tr(sx*R1.H*R1),0);eq(tr(sx*R5.H*R5),0)
    eq(R1.H*R5,S.zeros(2))
    eq((Q(3,2)*R1+eta*R5).H*R0,S.zeros(2))
    eq((Q(3,2)*R5+eta*R1).H*R3,S.zeros(2))
    C=simp(PL*(R1+eta*R5));E=simp(R5+eta*R1)
    eq(C[:,0] if which=="C_x" else E[:,1],Z)
    W=simp(22*(R1.H*R1+R5.H*R5)+21*eta*(R1.H*R5+R5.H*R1))
    yes((W-24*S.eye(2))[0,0]>0 or (W-24*S.eye(2))[1,1]>0)
print("Dropping Gram admits C_x=0 or E_u=0 with correct anchor stocks/nulls.")
# Rank-one support obstruction: both matrices rank one with allowed nonzero columns.
# General row-space proof in text; concrete support controls.
C=S.Matrix.hstack(x,x);E=S.Matrix.hstack(u,u)
K=2*eta*S.Matrix([[0,0],[1,0]])
AC=C.H*C;BE=E.H*E;I2=S.eye(2)
P=AC*AC.pinv();Qp=BE.pinv()*BE
yes(simp((I2-P)*K*(I2-Qp))!=S.zeros(2))
# Change orientation to an allowed rank-one kernel target; rank-one completion exists with same C,E.
X=S.Matrix.hstack(x,Z);Y=S.zeros(3,2);Kalt=C.H*X+Y.H*E
eq((I2-P)*Kalt*(I2-Qp),S.zeros(2));yes(C.rank()==E.rank()==1)
# Rotate common pointer coordinates; support and norm invariant.
U=S.diag(1,ii,-1);eq(U.H*U,I)
eq((U*C).H*(U*C),AC);eq((U*E).H*(U*E),BE)
eq(tr((U*C)[:,0].H*(U*C)[:,0]),tr(C[:,0].H*C[:,0]))
print("Both rank-one supports reject the actual target in this control; changed target completes. Common pointer rotation invariant.")
print("No fully calibrated silent candidate constructed or excluded in all strata; exact assertions:",N)

