"""Exact, deterministic controls for the witness-free anchor direction theorem.
No stochastic search. Universal result is analytic, not the finite controls.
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
# Universal inequalities: verify algebraic constants independently.
T=S.Matrix([[Q(3,2),eta],[eta,Q(3,2)]])
L=S.Matrix([[22,21*eta],[21*eta,22]])
E=simp(L-Q(15,2)*T.T*T)
eq(E,S.Matrix([[Q(21,8),-Q(3,2)*eta],[-Q(3,2)*eta,Q(21,8)]]))
yes(E[0,0]>0);yes(E.det()>0)
tA=Q(9,4)*a+eta**2*b; tB=Q(9,4)*b+eta**2*a
eq(tA+tB,Q(31,12));eq(tA-tB,Q(23,42))
eq(Q(3,2)*eta*(a+b),S.sqrt(3)/2)
Lmax=24*a/Q(15,2);gap=2*Lmax-(tA+tB)
eq(Lmax,Q(72,35));eq(gap,Q(643,420));yes(gap**2<3)
floor=((tA-tB)**2+3-gap**2)/4
eq(floor,Q(2677,11200));yes(floor>0)
k=Q(3,2)/eta
eq(b/(b+a*k**2),Q(20,263));eq(a/(a+b*k**2),Q(4,19))
def locality(R):
    for i,j,h,mi,mh,frac in ((0,1,5,a,b,Q(20,263)),(3,5,1,b,a,Q(4,19))):
        cols=R[i].columnspace()
        yes(len(cols)>0)
        U=S.Matrix.hstack(*cols)
        P0=simp(U*(U.H*U).inv()*U.H)
        eq(simp(P0*R[h]),simp(-k*P0*R[j]))
        n=tr(D*R[j].H*P0*R[j])
        yes(S.simplify(mi*frac-n)>=0)
        yes(S.Matrix.hstack(R[i],R[j]).rank()>=len(cols)+1)

def forms(M):
    R=rows(M); A=Q(3,2)*R[1]+eta*R[5]; B=Q(3,2)*R[5]+eta*R[1]
    A,B=simp(A*Ds),simp(B*Ds)
    X,Y=simp(A.H*A),simp(B.H*B)
    return R,A,B,X,Y
def means(M):
    for i in (0,1,3,5):
        eq(stock(M,P[i],D),stock(I6,P[i],D));eq(stock(M,P[i],sx),0)
    eq(stock(M,P[2]+P[4],D),1);eq(stock(M,P[2]+P[4],sx),0)
    eq(stock(M,HH,D),0);eq(stock(M,HH,sx),0)
def admitted(M):
    R,A,B,X,Y=forms(M);means(M)
    for h in H:
        for prior in (B0,B1):eq(stock(M,h,prior),stock(I6,h,prior))
    for k in (3,7,11):
        for h in (H[k]-H[k+1],H[k+2]-H[k+3]):eq(pull(M,h),tau(h))
    eq(pull(M,G),S.eye(2));eq(tr(X),tA);eq(tr(Y),tB)
    eq(S.re(tr(A.H*B)),S.sqrt(3)/2)
    eq(simp(A.H*R[0]),S.zeros(2));eq(simp(B.H*R[3]),S.zeros(2))
    F=simp(X+Y);Egram=simp(Lmax*S.eye(2)-F)
    yes(Egram[0,0]>=0);yes(Egram[1,1]>=0);yes(Egram.det()>=0)
    yes(S.simplify((S.sqrt(X.det())+S.sqrt(Y.det()))**2-floor)>=0)
    yes(max(A.rank(),B.rank())==2)
    yes(S.Matrix.hstack(*R).rank()==3);locality(R)
    return R
admitted(I6)
# Nonextremal [269] exact point (expanded selection independent of solver).
t=Q(1,100); c=S.sqrt(1-t); s=S.sqrt(t); alpha=S.sqrt(a/b); beta=S.sqrt(b/a)
g1=eta*c+ii*alpha*s; h1=eta*c+ii*beta*s
Z=eta*(1+Q(14,15)*t)+ii*S.sqrt(Q(38,45)*t-Q(196,675)*t*t)
g=S.simplify(S.expand_complex(Z/S.conjugate(g1)))
h=S.simplify(S.expand_complex(S.conjugate((2*eta-Z)/h1)))
Lx=1+Q(88,9)*t; Lu=1-Q(88,5)*t
C=S.sqrt((1+22*t)/(1+44*t)); S0=S.sqrt(22*t/(1+44*t)); zero=S.zeros(3,1)
R=[S.Matrix.hstack(C*S.sqrt(Lx)*z,ii*S0*S.sqrt(Lu)*z),
   S.Matrix.hstack(c*x,ii*alpha*s*u),S.Matrix.hstack(g*u,zero),
   S.Matrix.hstack(ii*S0*S.sqrt(Lx)*z,C*S.sqrt(Lu)*z),
   S.Matrix.hstack(zero,h*x),S.Matrix.hstack(ii*beta*s*x,c*u)]
M=mat(R);admitted(M);eq(stock(M,P[1]-P[5],S.diag(1,0)),Q(443,450));yes(M.det()!=0)
# Common pointer-axis permutation, all checks hold.
U=I[:,[1,2,0]]
admitted(M*S.kronecker_product(S.eye(2),U))
# Rank-2 compressed model: means + global Gram + oriented Kxu retained;
# both null harmonics fail. R3/R5 cannot be hidden independently of equations.
R2=[S.Matrix.hstack(x,zero),S.Matrix.hstack(x,zero),S.Matrix.hstack(u,zero),
    S.Matrix.hstack(zero,u),S.Matrix.hstack(zero,x),S.Matrix.hstack(zero,u)]
M2=mat(R2);means(M2);eq(pull(M2,G),S.eye(2));eq(pull(M2,Kxu),tau(Kxu))
yes(S.Matrix.hstack(*R2).rank()==2)
yes(pull(M2,Kzx)!=S.zeros(2));yes(pull(M2,Kzu)!=S.zeros(2))
eq(diagnostic(M2,B0),0);eq(diagnostic(M2,B1),0)
# Rank-one anchor model: weighted statistics are retained on D and X by
# imaginary cross phase, but the anchor Gram alone is already too large.
R1=[S.Matrix.hstack(z,zero),S.Matrix.hstack(x,zero),S.Matrix.hstack(u,zero),
    S.Matrix.hstack(zero,z),S.Matrix.hstack(zero,u),S.Matrix.hstack(zero,ii*x)]
M1=mat(R1);means(M1)
_,AA,BB,X,Y=forms(M1);yes(AA.rank()==1);yes(BB.rank()==1)
eq(S.re(tr(AA.H*BB)),S.sqrt(3)/2)
F=simp(X+Y)
eq(tr(F),Q(31,12));yes((Lmax*S.eye(2)-F).det()<0)
yes(pull(M1,G)!=S.eye(2))
# Prior silent M0 has total rank three but tag0 rank two. It is NOT admissible
# because Kxu fails, despite actual prior statistics and global Gram.
gp=(1+ii*S.sqrt(2))/S.sqrt(3);gm=S.conjugate(gp)
M0=I6[:,[4,1,0,5,2,3]]*S.diag(1,1,1,gp,gm,1)
for h in H:
    for prior in (B0,B1):eq(stock(M0,h,prior),stock(I6,h,prior))
eq(pull(M0,G),S.eye(2));eq(pull(M0,Kzx),S.zeros(2));eq(pull(M0,Kzu),S.zeros(2));yes(pull(M0,Kxu)!=tau(Kxu))
r0=rows(M0);yes(S.Matrix.hstack(*r0).rank()==3);yes(S.Matrix.hstack(*r0[:3]).rank()==2)
eq(diagnostic(M0,B0),0);eq(diagnostic(M0,B1),0);locality(r0)
print("Exact weighted bound: (sqrt(det X)+sqrt(det Y))^2 >= 2677/11200.")
print("Both harmonic source combinations cannot have rank <=1; total common pointer span forced to rank 3 by the two null pullbacks.")
print("Identity, nonextremal [269] t=1/100, common pointer permutation; two-dimensional model rejected by null harmonics; rank-one anchor rejected by Gram; prior M0 silent but signed Kxu wrong.")
print("Range(R0) captures <=20/263 of weighted R1 mass; Range(R3) captures <=4/19 of weighted R5 mass. Tag0 rank >=2; exact silence requires rank(R0)=1 and tag0 rank=2.")
print("Full pointer rank does not by itself prove tag0 rank 3 or physical occurrence; M0 retains both null harmonics and is silent but fails Kxu.")
print("Exact assertions:",N)
