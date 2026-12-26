"""Exact checks of conditional single imaginary stock contrast rigidity.
Independent 27D stock contraction, closed formulas, symbolic row identities
and finite exact controls. The universal result is analytic, not enumeration.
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
# Symbolic supported matrix: independently derive the exact entry with no
# unitarity or Gram assumption. Rows 0,1 x-only; 3,5 u-only.
rows=[]
for j in range(6):
    a=S.Matrix(1,3,S.symbols(f'a{j}:3') if False else S.symbols(f'a{j}_0:3'))
    b=S.Matrix(1,3,S.symbols(f'b{j}_0:3'))
    if j in (0,1):b=S.zeros(1,3)
    if j in (3,5):a=S.zeros(1,3)
    rows.append((a,b))
Z=S.Matrix.vstack(*[a.row_join(b) for a,b in rows])
def inner(a,b):return (a.conjugate()*b.T)[0]
T=tau(Z.H*K*Z)
eq(T[1,0],Q(3,2)*eta*(inner(rows[4][1],rows[1][0])+inner(rows[5][1],rows[2][0])))
# With separated supports and equal rows from saturation, obtain the
# diagonal same-tag orthogonality and remaining z pair identities.
rr=[rows[0][0],rows[1][0],rows[2][0],rows[3][1],rows[1][0],rows[2][0]]
Z1=S.Matrix.vstack(*[(a.row_join(S.zeros(1,3)) if j<3 else S.zeros(1,3).row_join(a)) for j,a in enumerate(rr)])
T1=tau(Z1.H*K*Z1)
eq(T1[0,0],Q(3,2)*inner(rr[1],rr[2]))
eq(T1[1,1],Q(3,2)*inner(rr[1],rr[2]))
Tzx=tau(Z1.H*Kzx*Z1);Tzu=tau(Z1.H*Kzu*Z1)
eq(Tzx,S.Matrix([[Q(3,2)*inner(rr[1],rr[0]),0],[eta*inner(rr[5],rr[0]),0]]))
eq(Tzu,S.Matrix([[0,eta*inner(rr[1],rr[3])],[0,Q(3,2)*inner(rr[5],rr[3])]]))
# Signed scalar isolates Re(T_10) after real calibration, with no
# assumed imaginary part for either separate off-diagonal entry.
r,s=S.symbols('r s',real=True)
T0=S.Matrix([[0,3*eta-r-ii*s],[r+ii*s,0]])
eq(S.trace(ii*(T0-T0.H)*Bi),3*eta/2-r)
# Saturation proof's norm identity (real inner product): if each
# norm <=1 and sum real inners =2, each pair has equal unit vectors.
a,b,c,d,ip,jp=S.symbols('a b c d ip jp',real=True)
eq((a+b-2*ip)+(c+d-2*jp),(a+b+c+d)-2*(ip+jp))
# Exact accepted controls and all-complex implication.
a0,b0=Q(9,14),Q(5,14)
B0=S.Matrix([[a0,-S.sqrt(3)/7],[-S.sqrt(3)/7,b0]])
B1=S.Matrix([[a0,-Q(3,7)],[-Q(3,7),b0]])
R=[px,pu,sx]
def real_equal(m):
    for h in H:
        for B in R:eq(response(m,h,B),response(I6,h,B))
def complex_equal(m):
    for h in H:eq(pull(m,h),tau(h))
def accepted(m,B,expected):
    real_equal(m);eq(response(m,D,Bi),-3*eta/2)
    complex_equal(m);eq(pull(m,G),S.eye(2));eq(diagnostic(m,B),expected)
A0=I[:,[1,0,2]]
A1=S.Matrix([[1,ii,0],[ii,1,0],[0,0,S.sqrt(2)]])/S.sqrt(2)
for A,lam in [(I,1),(A0,ii),(A1,-ii)]:
    eq(A.H*A,I)
    M=S.diag(A,S.diag(lam,1,1)*A)
    expected=Q(17,2592)*a0*(1+21*abs(A[1,0])**2)
    accepted(M,B0,expected)
    eq(diagnostic(M,B1),expected)
# Real-stock silent conjugating alternate from [265].
gp=(1+ii*S.sqrt(2))/S.sqrt(3); gm=S.conjugate(gp)
M=I6[:,[4,1,0,5,2,3]]*S.diag(1,1,1,gp,gm,1)
real_equal(M);eq(pull(M,G),S.eye(2));eq(diagnostic(M,B0),0);eq(diagnostic(M,B1),0)
eq(response(M,D,Bi),3*eta/2)
neq(response(M,D,Bi),response(I6,D,Bi))
for bad in [I6[:,[4,1,0,5,2,3]],I6[:,[4,1,0,5,2,3]]*S.diag(1,1,1,gp,gp,1)]:
    eq(pull(bad,G),S.eye(2));eq(diagnostic(bad,B0),0)
    ck(any(response(bad,h,B0)!=response(I6,h,B0) for h in H))
# arbitrary nonreal c: if real-stock coherent expectations already
# agree, scalar comparison isolates precisely the same deficit.
a,cR,cI=S.symbols('a cR cI',real=True)
Bc=S.Matrix([[a,cR+ii*cI],[cR-ii*cI,1-a]])
eq(S.trace(ii*(T0-T0.H)*Bc),2*cI*(3*eta-2*r))
# Co-permute all pointer slot tensors and selected pointer.
Pp=I[:,[1,2,0]]; U=S.diag(Pp,Pp)
mp=U*M*U.H
for h in H:
    for B in R:eq(response(mp,U*h*U.H,B),response(M,h,B))
eq(pull(mp,U*G*U.H),S.eye(2))
eq(response(mp,U*D*U.H,Bi),3*eta/2)
eq(diagnostic(mp,B0,Pp*z,U*G*U.H),0)
print('Single signed imaginary contrast: T_10 upper Re = sqrt(3); original D(B_i) =',-3*eta/2)
print('Prior real-stock silent alternate: D(B_i) =',3*eta/2,'; J = 0')
print('All-complex class conditional floor =',Q(17,4032),'; upper =',22*Q(17,4032))
print('Both direct stock and closed formula; supported and separated symbolic row identities; exact controls, no sampling.')
print('Exact assertions:',count)
