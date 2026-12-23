"""Exact anchor-witness independence; conditional six-slot model.
Direct inherited 27D stock reconstruction plus exact compressed identities.
No random samples. See ANCHOR_INDEPENDENCE_SCOPE.md.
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

def anchor_family(t, compensate_phase=True, compensate_gram=True):
    c=S.sqrt(1-t); s=S.sqrt(t); A=S.sqrt(a/b); B=S.sqrt(b/a)
    beta=eta*c+ii*A*s
    gamma=eta*c+ii*B*s
    zr=eta*(1+Q(14,15)*t)
    zi=S.sqrt(Q(38,45)*t-Q(196,675)*t*t)
    zz=zr+ii*zi
    g0=simp(S.Matrix([zz/S.conjugate(beta)]))[0]
    h0=simp(S.Matrix([S.conjugate((2*eta-zz)/gamma)]))[0]
    # Simplify moduli via the exact triangle independently.
    eq(S.simplify(S.expand_complex(zz*S.conjugate(zz))),S.simplify(S.expand_complex(beta*S.conjugate(beta))))
    eq(S.simplify(S.expand_complex((2*eta-zz)*S.conjugate(2*eta-zz))),S.simplify(S.expand_complex(gamma*S.conjugate(gamma))))
    # rationalize complex denominators for exact matrix tests
    g0=S.simplify(S.expand_complex(g0))
    h0=S.simplify(S.expand_complex(h0))
    if not compensate_phase:g0=h0=S.Integer(1)
    Lx=1+Q(88,9)*t; Lu=1-Q(88,5)*t
    c0=S.sqrt((1+22*t)/(1+44*t));s0=S.sqrt(22*t/(1+44*t))
    if not compensate_gram:Lx=Lu=S.Integer(1);c0=S.Integer(1);s0=S.Integer(0)
    zero=S.zeros(1,3)
    rows=[(c0*S.sqrt(Lx)*z.T,ii*s0*S.sqrt(Lu)*z.T),
          (c*x.T,ii*s*A*u.T),
          (g0*u.T,zero),
          (ii*s0*S.sqrt(Lx)*z.T,c0*S.sqrt(Lu)*z.T),
          (zero,h0*x.T),
          (ii*s*B*x.T,c*u.T)]
    M=S.Matrix.vstack(*[r.row_join(q) for r,q in rows])
    return M
def actual(M):
    for h in H:
        for B in (B0,B1):eq(response(M,h,B),response(I6,h,B))
def harmonics(M):
    for k in (3,7,11):
        for h in (H[k]-H[k+1],H[k+2]-H[k+3]):eq(pull(M,h),tau(h))
def verify(M,t):
    actual(M);harmonics(M);eq(pull(M,G),S.eye(2))
    eq(response(M,P[1]-P[5],px),1-Q(14,9)*t)
    eq(S.simplify(S.expand_complex(M.det()*S.conjugate(M.det()))),(1+Q(88,9)*t)*(1-Q(88,5)*t))
    R=[S.Matrix.hstack(M[i,:3].T,M[i,3:].T) for i in range(6)]
    Wp=S.Matrix.hstack(*R); C0=simp(Wp.H*Wp)
    ck(C0.rank()==3);ck(C0[:6,:6].rank()==3)
    for i in range(6):
        for j in range(6):eq(C0[2*i:2*i+2,2*j:2*j+2],pull(M,e(i,j)))
    for B in (B0,B1):
        for v in (z,x,u):ck(diagnostic(M,B,v).is_positive)
    return C0
t=Q(1,100)
M=anchor_family(t);verify(M,t)
eq(response(M,P[1]-P[5],px),Q(443,450))
ck(M.det()!=0)
Mzero=anchor_family(S.Integer(0));eq(Mzero,I6);verify(Mzero,S.Integer(0))
# Pointer relabeling common to both logical blocks preserves full equations.
U=I[:,[1,2,0]]
verify(M*kron(S.eye(2),U),t)
# No phase compensation: Gram passes, but signed Kxu and a stock ray fail.
Pbad=anchor_family(t,compensate_phase=False)
eq(pull(Pbad,G),S.eye(2))
neq(pull(Pbad,K),tau(K))
# Direct actual stocks include real Kxu, so some stock ray also fails.
neq(response(Pbad,H[11],B0),response(I6,H[11],B0))
# Remove complementary adjustment: full signed phases still pass, Gram rejected.
Gbad=anchor_family(t,compensate_gram=False)
harmonics(Gbad);neq(pull(Gbad,G),S.eye(2))
# Prior silent controls: adversarial, not admitted.
gp=(1+ii*S.sqrt(2))/S.sqrt(3);gm=S.conjugate(gp)
M0=I6[:,[4,1,0,5,2,3]]*S.diag(1,1,1,gp,gm,1)
actual(M0);eq(pull(M0,G),S.eye(2));eq(diagnostic(M0,B0),0);neq(pull(M0,K),tau(K))
Sswap=S.Matrix([[0,S.sqrt(a/b)],[S.sqrt(b/a),0]])
bad=M0*kron(Sswap,I);actual(bad);harmonics(bad)
eq(diagnostic(bad,B0),0);eq(pull(bad,G),S.diag(b/a,a/b))
print("Actual two faithful priors, fifteen direct 27D stock effects, all signed phase matrices and global Gram retained.")
print("At t=1/100 anchor witness=443/450 < 1; full coefficient rank; tag0 pointer rank 3 (not silent).")
print("Identity t=0, co-permuted pointer, phase-uncompensated and Gram-uncompensated, prior M0 and weighted swap controls.")
print("Exact assertions:",count)

