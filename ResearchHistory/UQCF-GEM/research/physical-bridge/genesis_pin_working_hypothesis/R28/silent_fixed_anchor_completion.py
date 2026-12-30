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

# Six means, six signed Hermitian generators, one additional real/imaginary mean.
J=e(2,4)+e(4,2)
Flist=[Kzx,Kzu,Kxu]; signs=[-1,-1,1]
gens=[P[1],P[5],HH,P[0],P[3],P[2]+P[4]]
for F,sgn in zip(Flist,signs):
    gens.extend([F+F.H,sgn*ii*(F-F.H)])
gens.append(J)
def flat(M): return M.reshape(36,1)
yes(S.Matrix.hstack(*map(flat,gens[:-1])).rank()==12)
yes(S.Matrix.hstack(*map(flat,gens)).rank()==13)
yes(S.Matrix.hstack(*map(flat,H)).rank()==13)
eq(H[0],P[1]+P[5]+eta*HH)
# Reconstruct first three from A0,A1 and H[0].
eq(H[1]+H[2],4*H[0]+P[1]+P[5])
eq(H[1]-H[2],3*(P[1]-P[5]))
for k,F,sgn,mean,j in zip((3,7,11),Flist,signs,Hmean,(S.zeros(6),S.zeros(6),eta*J)):
    eq(H[k]+H[k+1]-H[k+2]-H[k+3],j)
    eq(H[k],mean+j/4+(F+F.H)/2)
    eq(H[k+1],mean+j/4-(F+F.H)/2)
    eq(H[k+2],mean-j/4+sgn*ii*(F-F.H)/2)
    eq(H[k+3],mean-j/4-sgn*ii*(F-F.H)/2)
eq(tau(J),S.zeros(2))
print("All 15 stocks reconstructed; span rank 13, not 12; x/u extra η(E24+E42).")
# Reduced and full tests, with actual B0,B1 for the omitted stock.
I2=S.eye(2); K=2*eta*S.Matrix([[0,0],[1,0]])
plane=S.Matrix.hstack(z,x); Pr=plane*plane.H
def cross(X,Y):
    return simp(X.H*Y+Y.H*X)
def mean_zero(X,Y):
    return [tr(B*cross(X,Y)) for B in (B0,B1)]
def kernel(C,E,K,H,X,Y):
    eq(Pr*X,X);eq(C.H*X+Y.H*E,K);eq(X.H*X+Y.H*Y,H)
    T=simp(C.H*X)
    A=C.H*C; B=E.H*E
    Ap=A.pinv(); Bp=B.pinv()
    eq(A*Ap*T,T);eq((K-T)*Bp*B,K-T)
    X0=simp(C*Ap*T);Y0=simp(E*Bp*(K-T).H)
    R=simp(H-T.H*Ap*T-(K-T)*Bp*(K-T).H)
    eq(C.H*(X-X0),S.zeros(2));eq(E.H*(Y-Y0),S.zeros(2))
    eq((X-X0).H*(X-X0)+(Y-Y0).H*(Y-Y0),R)
    return T,X0,Y0,R
# Full rank reduced rank-removal: T=0 yields rank2 slack; boundary construct.
C=E=plane
T=S.diag(1/S.sqrt(2),0); X=C*T; Y=-E*T.H+u*S.Matrix([[0,1]])
_,_,_,R=kernel(C,E,S.zeros(2),I2,X,Y)
eq(R,S.diag(0,1));eq(mean_zero(X,Y)[0],-a)
print("Reduced rank-removal example: residual rank 2 becomes 1, but extra stock can fail.")
# Deficient support: both C,E rank 1, K=|u><u| cannot pass support.
C=S.Matrix.hstack(z,S.zeros(3,1)); E=C; A=C.H*C; B=E.H*E
bad=S.diag(0,1)
eq((I2-A)*bad*(I2-B),bad)
yes(bad!=S.zeros(2))
# Deficient positive example with independent residual columns; cross-zero.
X=S.Matrix.hstack(z,x);Y=S.Matrix.hstack(u,S.zeros(3,1))
eq(mean_zero(X,Y)[0],0);eq(mean_zero(X,Y)[1],0)
_,_,_,R=kernel(C,E,S.diag(1,0),S.diag(2,1),X,Y)
eq(R,I2)
print("Deficient support rejects incompatible corner; rank-two residual completion passes both means.")
# Full-rank phase test: construct direct data with known phase and independently evaluate linear conditions.
C=plane; E=S.Matrix.hstack(z,u); n=x
X=S.Matrix.hstack(x,z) # permuted columns; inside L.
Y0=S.Matrix.hstack(z,S.zeros(3,1))
s=S.Matrix([[1,ii]]); k=ii
Y=Y0+n*s*k
KK=simp(C.H*X+Y.H*E); HH0=simp(X.H*X+Y.H*Y)
_,x0,y0,R=kernel(C,E,KK,HH0,X,Y)
eq(x0,X);eq(y0,Y0);eq(R,s.H*s)
for B in (B0,B1):
    zi=tr(B*X.H*n*s); di=-S.re(tr(B*X.H*Y0))
    eq(tr(B*cross(X,Y))/2,S.re(zi*k)-di)
    # verify arbitrary phase parameterization for four cardinal phases.
    for phase in (1,-1,ii,-ii):
        eq(tr(B*cross(X,Y0+n*s*phase))/2,S.re(zi*phase)-di)
# Rank-specific affine circle classifier, using exact real arithmetic.
def phase_ok(L,d):
    rank=L.rank()
    if L.row_join(d).rank()!=rank:return False
    if rank==0:return True
    m=simp(L.pinv()*d)
    q=tr(m.T*m)
    return bool(q==1) if rank==2 else bool(q<=1)
yes(phase_ok(I2,S.Matrix([0,1])));yes(not phase_ok(I2,S.Matrix([0,0])))
yes(phase_ok(S.diag(1,0),S.Matrix([Q(1,2),0])));yes(not phase_ok(S.diag(1,0),S.Matrix([2,0])))
yes(not phase_ok(S.diag(1,0),S.Matrix([0,1])));yes(phase_ok(S.zeros(2),S.zeros(2,1)))
yes(not phase_ok(S.zeros(2),S.Matrix([0,1])))
print("Exact phase equations checked for both priors; affine-circle ranks 0/1/2 and inconsistency tested.")
# Strong synthetic rejecting control: same actual K, actual B's, orthonormal swapped frames, trace saturation.
# This is an abstract fixed-anchor kernel, NOT a claim of admissible inherited anchors.
C=plane; E=plane[:,[1,0]]; H0=eta**2*I2; T=K/2
X=C*T; Y=E*T.H
_,_,_,R=kernel(C,E,K,H0,X,Y);eq(R,S.zeros(2))
eq(tr(H0),tr(K.H*K)/2)
eq(cross(X,Y),eta**2*S.Matrix([[0,1],[1,0]]))
eq(mean_zero(X,Y)[0],-2*eta**2*S.sqrt(3)/7)
eq(mean_zero(X,Y)[1],-6*eta**2/7)
# Both are nonzero; exact trace saturation forces this unique reduced solution (see proof).
yes(all(v!=0 for v in mean_zero(X,Y)))
# Common complex pointer-frame unitary preserves the kernel including cross.
U=S.diag(1,ii,-1);eq(U.H*U,I)
eq(cross(U*X,U*Y),cross(X,Y));eq((U*C).H*(U*X)+(U*Y).H*(U*E),K)
print("Synthetic exact reduced-only kernel: unique trace-saturating completion fails both stock means.")
# Inherited nulls. Actual full stocks checked directly for identity and M0.
gp=(1+ii*S.sqrt(2))/S.sqrt(3);gm=S.conjugate(gp)
M0=I6[:,[4,1,0,5,2,3]]*S.diag(1,1,1,gp,gm,1)
for M in (I6,M0):
    Rr=rows(M)
    for h in H:
        for prior in (B0,B1):eq(stock(M,h,prior),stock(I6,h,prior))
    eq(pull(M,G),I2);eq(pull(M,Kzx),S.zeros(2));eq(pull(M,Kzu),S.zeros(2))
    pL=S.Matrix.hstack(*Rr[:2]).columnspace()
    LL=S.Matrix.hstack(*pL); PP=simp(LL*(LL.H*LL).inv()*LL.H)
    C=simp(PP*(Rr[1]+eta*Rr[5]));E=simp(Rr[5]+eta*Rr[1])
    HH0=simp(24*I2-22*(Rr[1].H*Rr[1]+Rr[5].H*Rr[5])-21*eta*(Rr[1].H*Rr[5]+Rr[5].H*Rr[1])-Rr[0].H*Rr[0]-Rr[3].H*Rr[3])
    eq(C[:,1],S.zeros(3,1));eq(tr(E[:,0].H*E[:,0]),eta**2);eq(HH0[1,1],1)
    yes(4*eta**2>eta**2*HH0[1,1])
eq(pull(I6,Kxu),tau(Kxu));yes(pull(M0,Kxu)!=tau(Kxu))
yes(S.Matrix.hstack(*rows(I6)[:3]).rank()==3);yes(S.Matrix.hstack(*rows(M0)[:3]).rank()==2)
print("Inherited fixed identity and M0 anchors cannot complete silently even in the reduced kernel.")
print("No universal silent exclusion or existence; no physical occurrence. Exact assertions:",N)
