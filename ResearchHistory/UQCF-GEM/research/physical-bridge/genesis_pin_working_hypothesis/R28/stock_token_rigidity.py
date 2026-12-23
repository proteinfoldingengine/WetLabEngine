"""Exact deterministic controls for the stock-token rigidity theorem."""
import sympy as S
from itertools import combinations
Q=S.Rational
I=S.eye(3); z,x,u=[I[:,i] for i in range(3)]
n=(z+x+u)/S.sqrt(3); eta=1/S.sqrt(3)
cnt=0
def simp(A): return A.applyfunc(S.simplify)
def eq(A,B):
    global cnt
    d=A-B
    assert simp(d)==S.zeros(*d.shape) if isinstance(d,S.MatrixBase) else S.simplify(d)==0, (A,B)
    cnt+=1
def chk(p):
    global cnt
    assert bool(p); cnt+=1
def pr(v): return v*v.H
def pt(F): return S.Matrix(2,2,lambda i,j:S.trace(F[3*i:3*i+3,3*j:3*j+3]))
def kron(A,B):return S.kronecker_product(A,B)
E=S.eye(6); P=[pr(E[:,j]) for j in range(6)]
basis=[I/S.sqrt(3),S.diag(1,-1,0)/S.sqrt(2),S.diag(1,1,-2)/S.sqrt(6)]
for i,j in combinations(range(3),2):
    h=I[:,i]*I[:,j].T
    basis.extend([(h+h.H)/S.sqrt(2),S.I*(h-h.H)/S.sqrt(2)])
ks=[S.sqrt(Q(8,3))*basis[0]]+[v/S.sqrt(24) for v in basis[1:]]
W=S.Matrix.hstack(*[S.Matrix([k[p,i] for k in ks]) for i in (1,2) for p in range(3)])
ts=[n]*3+[z]*3
V=S.Matrix.hstack(*[kron(W[:,i],ts[i]) for i in range(6)])
G=simp(V.H*V)
eq(pt(G),S.eye(2));chk(G.det().is_positive)
def H_direct(q):
    t=S.Matrix([S.simplify(S.trace(f.H*(6*pr(q)-I)/(3*S.sqrt(3)))) for f in basis])
    eq((t.H*t)[0],1)
    return simp(18*V.H*kron(pr(t),I)*V)
def H_formula(q):
    F=I+pr(q)
    phi=[F[p,i] for i in (1,2) for p in range(3)]
    return simp(S.Matrix(6,6,lambda i,j:S.conjugate(phi[i])*phi[j]*(1 if i//3==j//3 else eta)))
rays=[z,x,u]
phase=[1,-1,S.I,-S.I]
H=[H_direct(q) for q in rays]
for q,h in zip(rays,H): eq(h,H_formula(q))
for i,j in combinations(range(3),2):
    for a in phase:
        q=(rays[i]+a*rays[j])/S.sqrt(2)
        h=H_direct(q);eq(h,H_formula(q));H.append(h)
# Coordinate/projector isolation; three coordinate rays and three pair averages.
Hz,Hx,Hu=H[:3]
Xa=(Hx+Hu-4*Hz); Xd=(Hx-Hu)/3
p1=(Xa+Xd)/2;p5=(Xa-Xd)/2
eq(p1,P[1]);eq(p5,P[5])
C=(Hz-p1-p5)/eta
eq(C,E[:,1]*E[:,5].T+E[:,5]*E[:,1].T)
avg=lambda start:sum(H[start:start+4],S.zeros(6))/4
p0=4*(avg(3)-Q(9,4)*p1-p5-Q(3,2)*eta*C)
p3=4*(avg(7)-p1-Q(9,4)*p5-Q(3,2)*eta*C)
p24=4*(avg(11)-Q(9,4)*(p1+p5+eta*C))
eq(p0,P[0]);eq(p3,P[3]);eq(p24,P[2]+P[4])
for f in (p0,p1,p3,p5):chk(pt(f) in (S.diag(1,0),S.diag(0,1)))
eq(pt(p24),S.eye(2));eq(pt(C),S.zeros(2))
# Balanced (x,u) phase differences, independently exact entry matrices.
def edge(i,j):return E[:,i]*E[:,j].T
K=Q(3,2)*(edge(1,2)+edge(4,5)+eta*(edge(4,1)+edge(5,2)))
eq(H[11]-H[12],K+K.H)
eq(H[13]-H[14],S.I*(K-K.H))
eq(pt(K),Q(3,1)*eta*edge(1,0)[:2,:2]) # K is c coefficient: lower cross logical
# Axial phase contrasts have original partial trace zero; verify exact edges and phases.
Kzx=Q(3,2)*edge(1,0)+eta*edge(5,0)
Kzu=Q(3,2)*edge(5,3)+eta*edge(1,3)
eq(H[3]-H[4],Kzx+Kzx.H)
eq(H[5]-H[6],-S.I*(Kzx-Kzx.H))
eq(H[7]-H[8],Kzu+Kzu.H)
eq(H[9]-H[10],-S.I*(Kzu-Kzu.H))
for k in (Kzx,Kzu):eq(pt(k),S.zeros(2))
print("15 exact direct compressed effects agree with closed formula; four isolated row projectors, pair sum, three complex phase contrasts.")
# Sufficiency: deliberately distinct common pointer gauges and independent z phase.
def M(A,phase):
    L=S.diag(phase,1,1)
    return S.diag(A,L*A)
def J(M,B):
    N=M*kron(B,pr(z))*M.H
    return S.simplify(Q(17,108)*S.trace(G[:3,:3]*N[:3,:3]))
a,b=Q(9,14),Q(5,14)
B0=S.Matrix([[a,-S.sqrt(3)/7],[-S.sqrt(3)/7,b]])
B1=S.Matrix([[a,-Q(3,7)],[-Q(3,7),b]])
Acomplex=S.Matrix([[Q(3,5),4*S.I/5,0],[4*S.I/5,Q(3,5),0],[0,0,1]])
Aswap=I[:,[1,0,2]]
Areverse=I[:,[2,1,0]]
for A,phase in [(I,1),(I,S.I),(Acomplex,-1),(Aswap,S.I),(Areverse,-S.I)]:
    m=M(A,phase);eq(m.H*m,E);eq(pt(m.H*G*m),S.eye(2))
    for h in H:eq(pt(m.H*h*m),pt(h))
    for B in (B0,B1):
        eq(J(m,B),Q(17,2592)*a*(1+21*abs(A[1,0])**2))
        if phase!=1:chk(simp(m*kron(B,I)*m.H)!=kron(B,I))
    # Co-permute pointer labels in both blocks, with physical tensors transported.
    R=S.diag(Aswap,Aswap)
    mr=R*m*R.H
    for h in H:eq(pt(mr.H*(R*h*R.H)*mr),pt(R*h*R.H))
eq(J(M(I,1),B0),Q(17,4032))
eq(J(M(Aswap,S.I),B1),22*Q(17,4032))
# A genuinely different all-three-direction effect resolves the remaining phase (not a stock reader).
q=(z+x+u)/S.sqrt(3)
h=H_formula(q)
m=M(I,-1);chk(pt(m.H*h*m)!=pt(h))
# [263] explicit endpoint: full rank normalized global image and silence, but stock failure.
w1=1+Q(2,193);w2=1-Q(44,193);w3=1+Q(44,261);w5=1-Q(2,261)
U=E.copy();U[0,0]=U[4,4]=0;U[4,0]=1;U[0,4]=-1
ms=U*S.diag(1,S.sqrt(w1),S.sqrt(w2),S.sqrt(w3),1,S.sqrt(w5))
eq(pt(ms.H*G*ms),S.eye(2));chk(S.simplify(ms.det()).is_positive)
eq(J(ms,B0),0);eq(J(ms,B1),0)
chk(pt(ms.H*Hz*ms)!=pt(Hz))
# Remove phase-sensitive comparisons: pure row weights are insufficient, swap symmetric slots.
swap=E[:,[0,1,4,3,2,5]]
for h in (Hz,Hx,Hu,avg(3),avg(7),avg(11)):
    eq(pt(swap.H*h*swap),pt(h))
eq(pt(swap.H*G*swap),S.eye(2));chk(pt(swap.H*H[11]*swap)!=pt(H[11]))
# Common pointer permutation moves selected x-sector input to tag1 slot 4; choose second selected row in tag1.
bad=swap*S.diag(I[:,[2,0,1]],I)
chk(pt(bad.H*Hz*bad)!=pt(Hz));chk(pt(bad.H*G*bad)!=S.eye(2))
A0=I[:,[2,1,0]]
msilent=swap*S.diag(A0,I)
for h in (Hz,Hx,Hu,avg(3),avg(7),avg(11)):eq(pt(msilent.H*h*msilent),pt(h))
eq(pt(msilent.H*G*msilent),S.eye(2));eq(J(msilent,B0),0);eq(J(msilent,B1),0)
chk(pt(msilent.H*H[11]*msilent)!=pt(H[11]))
print("Five exact gauge/phase models: all stock effects, global Gram, co-permutation and positive J; sharp endpoints 17/4032, 22*17/4032.")
print("Rejecting controls: signed-statistic silent endpoint fails Hz; six averaged effects admit silent isometry; non-stock three-direction contrast detects free phase.")
print(f"PASS {cnt} exact assertions. No physical reader, operation, or native occurrence derived.")
