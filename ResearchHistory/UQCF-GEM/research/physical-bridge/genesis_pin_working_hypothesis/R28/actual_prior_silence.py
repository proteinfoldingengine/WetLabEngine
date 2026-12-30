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

# [268] anchor extremum: P1-P5 equals (Hx-Hu)/3.
eq((Hx-Hu)/3,P[1]-P[5])
delta=2-S.sqrt(2)*(1+2*S.sqrt(3)/21)
kappa=2*S.sqrt(3)/21
ck(delta.is_positive); ck(kappa<1)
def witness(M):
    return response(M,P[1]-P[5],px)
def check_positive(M):
    actual(M); harmonics(M); eq(pull(M,G),S.eye(2))
    eq(witness(M),1)
    eq(pull(M,P[1]),px);eq(pull(M,P[5]),pu)
    # independent frame formulation; use column-vector transpose of row segments
    rs=lambda i,j:M[i,3*j:3*j+3].T
    p0=rs(1,0);q0=rs(5,1);g0=rs(2,0)
    eq((p0.H*p0)[0],1);eq((q0.H*q0)[0],1)
    k=(p0.H*q0)[0]
    ck(S.simplify(kappa**2-S.Abs(k)**2)>=0)
    r=rs(0,0)
    if r==S.zeros(3,1):r=rs(0,1)
    ck(r!=S.zeros(3,1));r=r/S.sqrt((r.H*r)[0])
    eq((p0.H*r)[0],0);eq((q0.H*r)[0],0)
    s=simp((q0-k*p0)/S.sqrt(1-S.Abs(k)**2))
    eq((s.H*s)[0],1);eq((p0.H*s)[0],0);eq((r.H*s)[0],0)
    ck(S.simplify(S.Abs((s.H*g0)[0])**2-delta**2)>=0)
    F=simp(p(p0)+p(r)+p(g0))
    eq(F.det(),S.Abs((s.H*g0)[0])**2)
    ck(S.simplify(4-S.trace(F))>=0)
    # Sylvester's criterion verifies strict matrix lower bound directly.
    L=simp(F-delta**2/4*I)
    for j in range(1,4):ck(S.simplify(L[:j,:j].det()).is_positive)
    for B in (B0,B1):
        # smaller eigenvalue of the actual prior (faithful).
        l=S.simplify((1-S.sqrt(1-4*B.det()))/2)
        ck(l.is_positive)
        ck(S.simplify(diagnostic(M,B)-Q(17,2592)*l*delta**2/4).is_positive)
    return F
for n in (S.Integer(1),Q(1,25),S.Integer(0)):
    M=fam(n);check_positive(M)
    if n!=1:neq(pull(M,P[3]),tau(P[3]))
check_positive(I6)
# Prior [265] silent stock-preserving M0 has the new anchor witness, but fails oriented K.
gp=(1+ii*S.sqrt(2))/S.sqrt(3);gm=S.conjugate(gp)
M0=I6[:,[4,1,0,5,2,3]]*S.diag(1,1,1,gp,gm,1)
actual(M0);eq(pull(M0,G),S.eye(2));eq(witness(M0),1)
eq(diagnostic(M0,B0),0);eq(diagnostic(M0,B1),0);neq(pull(M0,K),tau(K))
# Signed-correct weighted swap remains silent but is not globally logical-isometric
# and fails the new real-anchor witness.
Sswap=S.Matrix([[0,S.sqrt(a/b)],[S.sqrt(b/a),0]])
bad=M0*kron(Sswap,I)
actual(bad);harmonics(bad)
eq(diagnostic(bad,B0),0);eq(pull(bad,G),S.diag(b/a,a/b));neq(witness(bad),1)
# Direct arbitrary common pointer relabeling (only input basis changes):
U=I[:,[1,2,0]]
M=fam(Q(1,25))*kron(S.eye(2),U)
check_positive(M)
# Singular row corruption gives actual and Gram violations rather than a valid silent example.
bad2=fam(Q(1,25));bad2[2,0]=0
neq(pull(bad2,G),S.eye(2));neq(pull(bad2,K),tau(K))
# Exact nonorthogonal frame test of determinant estimate, not an admissible M.
p0=x;r=u;k=ii*kappa;q0=k*p0+S.sqrt(1-kappa**2)*z
g0=S.sqrt(2)*p0+delta*z
eq((p0.H*q0)[0],k);eq((r.H*q0)[0],0)
F=simp(p(p0)+p(r)+p(g0))
eq(F.det(),delta**2)
# A direct Gram-moment identity: E_ij pullbacks factor into the pointer vectors.
M=fam(Q(1,25))
R=[S.Matrix.hstack(M[i,:3].T,M[i,3:].T) for i in range(6)]
W=S.Matrix.hstack(*R); C=simp(W.H*W)
ck(C.rank()==3);ck(C[:6,:6].rank()==3)
for i in range(6):
    for j in range(6):
        eq(C[2*i:2*i+2,2*j:2*j+2],pull(M,e(i,j)))
# Exact rank-two principal support for silent rejecting control, moment rank remains 3.
R0=[S.Matrix.hstack(M0[i,:3].T,M0[i,3:].T) for i in range(6)]
W0=S.Matrix.hstack(*R0); C0=simp(W0.H*W0)
ck(C0.rank()==3);ck(C0[:6,:6].rank()==2)
print("Single extremal real anchor contrast (Hx-Hu)/3 on Px; prior [267] counterfamily passes; old floor not restored.")
print("Full tag0 pointer rank forced under supplied anchor and signed constraints + Gram; positive bound delta^2/4 times 17 lambda_B/2592.")
print("Prior silent M0 meets anchor but fails signed contrast; weighted swap fails Gram/anchor.")
print("Exact direct 27D/closed effects, phase and Gram equalities, positive frame/minors, moment factor and relabeling controls.")
print("Exact assertions:",count)

