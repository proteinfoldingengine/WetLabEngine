"""Exact deterministic verifier for SILENT_ANCHOR_RESIDUAL.
Direct 27D reconstruction adapted from inspected [272] silent_fixed_anchor_completion.py,
whose reconstruction derives from [270] anchor_direction_rank.py,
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


# The new reduction, with the actual inherited 27D definitions above.
I2=S.eye(2); Dhalf=S.diag(S.sqrt(a),S.sqrt(b)); Di=Dhalf.inv()
K=2*eta*S.Matrix([[0,0],[1,0]])
L=S.Matrix.hstack(z,x); PL=L*L.H
J=e(2,4)+e(4,2)
zero=S.zeros(2)
def Qweighted(R):
    return simp(Dhalf*R*Dhalf)
def admissible_q(Qm):
    return (Qm==Qm.H and tr(Qm)==1 and
            tr(sx*Qm)==0 and Qm[0,0]>=0 and Qm[1,1]>=0 and
            S.simplify(Qm.det())>=0 and S.simplify(Qm.det())<=a*b)
def unit(v):
    return simp(v/S.sqrt(tr(v.H*v)))
def lift_q(Qm):
    assert admissible_q(Qm)
    # This fixed change identifies precisely the real plane of Hermitian Q
    # with zero real off-diagonal entry, not an extra restriction.
    U=S.diag(1,ii)
    real=simp(U.H*Qm*U)
    eq(real,real.conjugate())
    gap=S.sqrt(S.simplify(1-4*Qm.det()))
    lp=(1+gap)/2; lm=(1-gap)/2
    yes(lp>=a and lm<=b and gap>0)
    ep=unit((real-lp*I2).nullspace()[0])
    em=S.Matrix([-ep[1],ep[0]])
    eq(real*ep,lp*ep);eq(real*em,lm*em)
    c=S.sqrt(S.simplify((a-lm)/gap))
    s=S.sqrt(S.simplify((lp-a)/gap))
    eq(c*c+s*s,1)
    v0=simp(U*(S.sqrt(lp)*c*ep+S.sqrt(lm)*s*em))
    v3=simp(U*(-S.sqrt(lp)*s*ep+S.sqrt(lm)*c*em))
    eq(v0*v0.H+v3*v3.H,Qm)
    eq(tr(v0.H*v0),a);eq(tr(v3.H*v3),b)
    eq(tr(sx*v0*v0.H),0);eq(tr(sx*v3*v3.H),0)
    yes((v0*v0.H).rank()==1 and (v3*v3.H).rank()==1)
    return v0,v3
def anchor_res(R1,X,Y,R5):
    return simp(24*I2-22*(R1.H*R1+R5.H*R5)
                -21*eta*(R1.H*R5+R5.H*R1)-X.H*X-Y.H*Y)
def harmonic1(R1,R5): return S.Rational(3,2)*R1+eta*R5
def harmonic3(R1,R5): return S.Rational(3,2)*R5+eta*R1
def quartet_stock(R1,X,Y,R5):
    for B in (B0,B1):
        eq(tr(B*R1.H*R1),a);eq(tr(B*R5.H*R5),b)
        eq(tr(B*(R1.H*R5+R5.H*R1)),0)
        eq(tr(B*(X.H*X+Y.H*Y)),1)
        eq(tr(B*(X.H*Y+Y.H*X)),0)
def plane_rank(LL,R1,R5):
    return (LL.H*harmonic1(R1,R5)).rank()
def lift(LL,R1,X,Y,R5,require_k=True):
    P=LL*LL.H
    eq(LL.H*LL,I2);eq(P*R1,R1);eq(P*X,X)
    quartet_stock(R1,X,Y,R5)
    yes(plane_rank(LL,R1,R5)==1)
    if require_k: eq((R1+eta*R5).H*X+Y.H*(R5+eta*R1),K)
    Hres=anchor_res(R1,X,Y,R5); Qm=Qweighted(Hres)
    yes(admissible_q(Qm))
    v0,v3=lift_q(Qm)
    r=unit(LL*((LL.H*harmonic1(R1,R5)).H.nullspace()[0]))
    s=unit(harmonic3(R1,R5).H.nullspace()[0])
    A0=simp(r*v0.H*Di); A3=simp(s*v3.H*Di)
    out=[A0,R1,X,A3,Y,R5]
    eq(P*A0,A0)
    eq(harmonic1(R1,R5).H*A0,zero);eq(harmonic3(R1,R5).H*A3,zero)
    eq(A0.H*A0+A3.H*A3,Hres)
    for B in (B0,B1):
        eq(tr(B*A0.H*A0),a);eq(tr(B*A3.H*A3),b)
    return out
def full_check(out,matching_k=True):
    m=mat(out)
    eq(pull(m,G),I2);eq(pull(m,Kzx),zero);eq(pull(m,Kzu),zero)
    if matching_k: eq(pull(m,Kxu),tau(Kxu))
    else: yes(pull(m,Kxu)!=tau(Kxu))
    for n,h in enumerate(H):
        if not matching_k and n>=11: continue
        for B in (B0,B1): eq(stock(m,h,B),stock(I6,h,B))
    # Independently test extra stock even when the signed x/u harmonic is removed.
    for B in (B0,B1):eq(stock(m,J,B),0)
    return m
# Exact spectral boundary, rank one, complex interior and rejecting controls.
U=S.diag(1,ii); Rot=S.Matrix([[3,-4],[4,3]])/5
for eigs in ((1,0),(a,b),(Q(4,5),Q(1,5))):
    for frame in (I2,U*Rot):
        Qm=simp(frame*S.diag(*eigs)*frame.H)
        yes(admissible_q(Qm));lift_q(Qm)
for Qm in (I2/2,S.diag(Q(3,5),Q(2,5)),S.diag(Q(6,5),-Q(1,5)),
           S.diag(a,a),S.Matrix([[a,Q(1,14)],[Q(1,14),b]])):
    yes(not admissible_q(Qm))
# Countercontrol: positive weighted remainder with trace and real coherence
# correct but cannot allocate a rank-one 9/14 anchor.
Qm=I2/2
eq(tr(Qm),1);eq(tr(sx*Qm),0)
yes(Qm.det()>a*b);eq(a*Qm+b*Qm,Qm)
yes((a*Qm).rank()==2)
print("Weighted residual: exact rank-one lifts at rank-one, threshold and interior; mixed/invalid controls rejected.")
# Actual inherited identity and earlier calibrated-stock silent alternative M0.
gp=(1+ii*S.sqrt(2))/S.sqrt(3);gm=S.conjugate(gp)
M0=S.eye(6)[:,[4,1,0,5,2,3]]*S.diag(1,1,1,gp,gm,1)
R=rows(I6);full_check(R);yes(S.Matrix.hstack(*R[:3]).rank()==3)
# Only plane containing R1/R2 for identity is span x,u; harmonic projected rank two.
Lid=S.Matrix.hstack(x,u);eq(plane_rank(Lid,R[1],R[5]),2)
eq(Qweighted(anchor_res(R[1],R[2],R[4],R[5])),D)
R=rows(M0);full_check(R,False);yes(S.Matrix.hstack(*R[:3]).rank()==2)
R1,X,Y,R5=[R[i] for i in (1,2,4,5)]
LL=S.Matrix.hstack(*S.Matrix.hstack(*R[:3]).columnspace())
# The actual columnspace uses unit pointer basis vectors (verify).
eq(LL.H*LL,I2)
eq(plane_rank(LL,R1,R5),1)
yes((R1+eta*R5).H*X+Y.H*(R5+eta*R1)!=K)
out=lift(LL,R1,X,Y,R5,False);newM=full_check(out,False)
yes(S.Matrix.hstack(*out[:3]).rank()==2)
# Verify ALL prior means of the reconstructed M0, not just reduced means.
for h in H:
    for B in (B0,B1):eq(stock(newM,h,B),stock(M0,h,B))
# A common complex pointer unitary preserves actual constraints and residual.
P=S.Matrix([[0,ii,0],[1,0,0],[0,0,-1]])
eq(P.H*P,I)
out2=lift(P*LL,P*R1,P*X,P*Y,P*R5,False)
newM2=full_check(out2,False)
for h in H:
    for B in (B0,B1):eq(stock(newM2,h,B),stock(newM,h,B))
# Logical permutation transforms priors, signed target and residual together.
Sx=sx
q0=Qweighted(anchor_res(R1,X,Y,R5))
qswap=simp(Sx*q0*Sx)
eq(tr(qswap),tr(q0));eq(tr(sx*qswap),0);eq(qswap.det(),q0.det())
eq((Sx*D*Sx).det(),D.det())
for B in (B0,B1):
    eq(tr((Sx*B*Sx)*(Sx*R1.H*R1*Sx)),tr(B*R1.H*R1))
eq((Sx*K*Sx).H,Sx*K.H*Sx)
print("Actual identity: all inherited constraints but no silent plane. Actual M0 quartet lifts all stock means and Gram, but fails oriented K; common complex pointer rotation and logical relabeling checked.")
# Actual reduced four-row data: all original retained means, candidate plane,
# both J means, projected harmonic rank one. Deliberately remove oriented K.
R1=S.Matrix.hstack(x,S.zeros(3,1));R5=S.Matrix.hstack(S.zeros(3,1),u)
X=S.Matrix.hstack(S.zeros(3,1),S.sqrt(Q(3,5))*x)
Y=S.Matrix.hstack(S.sqrt(Q(11,9))*u,S.zeros(3,1))
quartet_stock(R1,X,Y,R5);eq(PL*R1,R1);eq(PL*X,X)
eq(plane_rank(L,R1,R5),1)
eq(Qweighted(anchor_res(R1,X,Y,R5)),I2/2)
yes(not admissible_q(I2/2))
yes((R1+eta*R5).H*X+Y.H*(R5+eta*R1)!=K)
# If the P0/P3 mean constraints alone are used, rank-two Gram splits
# Q0=a Q,Q3=b Q exist. The null harmonic forbids rank-two R0 in L.
eq(a*I2/2+b*I2/2,I2/2)
yes((a*I2/2).rank()==2)
print("Actual-stock K-removed quartet: PSD maximally mixed residual fails mandatory rank-one anchor; no claim that this quartet meets K.")
print("No calibrated silent solution or global exclusion established. Exact assertions:",N)

