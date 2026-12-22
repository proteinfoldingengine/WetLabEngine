"""Exact checks of raw marginal witness; no numerical sweep."""
import sympy as s
from functools import reduce
Q=s.Rational
I=s.eye(3); z,x,u=[I[:,i] for i in range(3)]
ket=lambda v:v*v.conjugate().T
tensor=s.kronecker_product
n=(z+x+u)/s.sqrt(3)
A=s.Matrix.hstack(tensor(x,n),tensor(u,z))
a,b=Q(9,14),Q(5,14); c0,c1=-s.sqrt(12)/14,-Q(6,14)
B=lambda d,c:s.Matrix([[d,c],[s.conjugate(c),1-d]])
B0,B1,B2=B(a,c0),B(a,c1),B(Q(1,2),0)
Bim=B(a,s.I/7); Bdiag=B(a,0)
O=s.Matrix([[0,0,0],[0,Q(1,4),-Q(1,6)],[0,-Q(1,6),Q(5,9)]])
P=tensor(ket(z),I); J=tensor(ket(z),O); T=tensor(I,ket(n))
F=lambda d:d*ket(n)+(1-d)*ket(z)
p=Q(1,8); q=p/3
D=lambda R:s.Matrix(3,3,lambda i,j:s.simplify(sum(R[3*i+k,3*j+k] for k in range(3))))
C=lambda R:s.Matrix(3,3,lambda i,j:s.simplify(sum(R[3*k+i,3*k+j] for k in range(3))))
tr=lambda E,R:s.simplify(s.trace(E*R))
count=0
def eq(l,r):
    global count
    if isinstance(l,s.MatrixBase) or isinstance(r,s.MatrixBase):
        assert l.shape==r.shape
        assert all(s.simplify(v)==0 for v in l-r),(l,r)
    else: assert s.simplify(l-r)==0,(l,r)
    count+=1
def yes(v):
    global count
    assert v; count+=1
eq(A.conjugate().T*A,s.eye(2))
eq(O*z,s.zeros(3,1))
eq(tr(O,ket(n)),Q(17,108))
for M in [B0,B1,B2,Bim,Bdiag]:
    yes(M.det()>0)
eq((c1-c0),(-6+s.sqrt(12))/14)
# tau: weighted sum of five explicit product rays, with no z-pointer closure.
terms=[(Q(1,3),tensor(z,z))]
for v in (x,u):
    terms.extend([(a/2,tensor(v,n)),((b-Q(1,3))/2,tensor(v,z))])
yes(all(w>0 for w,_ in terms))
eq(sum(w for w,_ in terms),1)
tau=sum((w*ket(v) for w,v in terms),s.zeros(9))
eq(D(tau),I/3); eq(C(tau),F(a)); eq(tr(J,tau),0)
# Kraus operators / coherent flagged isometry: store input in replacement branch.
Ks=[s.sqrt(1-p)*A]
for w,v in terms:
    for k in range(2):
        Ks.append(s.sqrt(p*w)*v*s.eye(2)[k,:])
V=s.Matrix.vstack(*Ks)
eq(V.conjugate().T*V,s.eye(2))
def silent(M):
    return sum((K*M*K.conjugate().T for K in Ks),s.zeros(9))
def source(M):
    R=A*M*A.conjugate().T
    return (1-p)*R+p*tensor(I,C(R))/3
for M in [B0,B1,Bim,Bdiag]:
    S,N=silent(M),source(M)
    eq(S,(1-p)*A*M*A.conjugate().T+p*s.trace(M)*tau)
    eq(D(S),D(N)); eq(C(S),C(N)); eq(C(S),F(a))
    eq(tr(P,S),q); eq(tr(J,S),0); eq(tr(J,N),Q(17,4032))
    eq(V.conjugate().T*(V*M*V.conjugate().T)*V,M)
# Identity and population-changing control: third prior's old marginal breaks silent match.
eq(tr(J,A*B0*A.conjugate().T),0); eq(tr(P,A*B0*A.conjugate().T),0)
eq(D(silent(B2)),D(source(B2)))
eq(C(silent(B2))-C(source(B2)),p*(F(a)-F(Q(1,2))))
yes(C(silent(B2))!=C(source(B2)))
# Affine inverse on real symmetric 2x2 probes, independently via a linear-system solve.
probes=[B0,B1,B2]
design=s.Matrix([[M[0,0],M[1,1],2*M[0,1]] for M in probes])
yes(design.det()!=0)
h0,h1,hx,hy=s.symbols('h0 h1 hx hy',real=True)
H=s.Matrix([[h0,hx+s.I*hy],[hx-s.I*hy,h1]])
read=s.Matrix([tr(H,M) for M in probes])
sol=design.inv()*read
eq(sol,s.Matrix([h0,h1,hx]))
mid=(c1*read[0]-c0*read[1])/(c1-c0)
eq(Q(7,2)*mid-Q(5,2)*read[2],h0)
eq(Q(9,2)*read[2]-Q(7,2)*mid,h1)
coeff=design.inv()[0,:]
amp=sum(abs(w) for w in coeff)
eq(amp,(19+7*s.sqrt(3))/2)
# Source calibration recovered from three actual calculated probe marginals.
oldn=s.Matrix([tr(T,source(M)) for M in probes])
oldz=s.Matrix([tr(tensor(I,ket(z)),source(M)) for M in probes])
mass=s.Matrix([tr(P,source(M)) for M in probes])
eq(design.inv()*oldn,s.Matrix([1,Q(1,3),0]))
eq(design.inv()*oldz,s.Matrix([Q(1,3),1,0]))
eq(design.inv()*mass,s.Matrix([q,q,0]))
# Exact J when old marginals for the two mathematical columns are pure n,z.
eq(a*q*tr(O,ket(n)),Q(17,4032))
# Only one tag scalar retained: other column can carry x instead of z under orthogonal flags.
v=s.sqrt(q)*z+s.sqrt(1-q)*x
W0=tensor(v,n); W1=tensor(v,x)
L0=s.Matrix.hstack(W0,s.zeros(9,1))
L1=s.Matrix.hstack(s.zeros(9,1),W1)
eq(L0.conjugate().T*L0+L1.conjugate().T*L1,s.eye(2))
for i,M in enumerate(probes):
    R=L0*M*L0.conjugate().T+L1*M*L1.conjugate().T
    eq(tr(T,R),oldn[i]); eq(tr(P,R),mass[i])
    eq(tr(J,R),q*(M[0,0]*Q(17,108)+M[1,1]*Q(1,4)))
    yes(tr(J,R)>M[0,0]*q*Q(17,108))
# Uniform error envelope: explicit rational error allowance 1/1000 gives a positive certificate.
delta=Q(1,1000); error=amp*delta
alpha=q-error; kappa=Q(2,3)
yes(alpha>0); yes(s.simplify(kappa*alpha-error)>0)
eq(s.simplify((kappa/(1+kappa))*q),Q(1,60))
# Same-source relabeling, including a phase: all scalar and full marginal relations transport.
U=s.Matrix([[0,0,s.I],[1,0,0],[0,1,0]]); Z=s.Matrix([[0,1,0],[0,0,s.I],[1,0,0]])
R=tensor(U,Z); eq(R.conjugate().T*R,s.eye(9))
for M in [B0,B1]:
    Sm=R*silent(M)*R.conjugate().T; Nm=R*source(M)*R.conjugate().T
    eq(D(Sm),D(Nm)); eq(C(Sm),C(Nm)); eq(tr(R*J*R.conjugate().T,Sm),0)
    eq(tr(R*J*R.conjugate().T,Nm),Q(17,4032))
print("fixed-diagonal countermodel: full pointer and old marginals match; J=0 vs 17/4032")
print("three real probes: independent; column tag overlaps recovered; pointer mass=1/24")
print("one-tag-only control: same scalar calibration, different positive J")
print("error amplification =",amp,"; simultaneous error 1/1000 sufficient")
print("exact assertions:",count)
