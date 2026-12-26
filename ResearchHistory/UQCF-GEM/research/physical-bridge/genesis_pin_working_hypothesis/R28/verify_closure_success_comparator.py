"""Exact finite-QM controls; no randomness; Python/SymPy."""
import json
import sympy as S

Q=S.Rational
sqrt=S.sqrt
I=S.eye(3)
z,x,u=I[:,0],I[:,1],I[:,2]
D=lambda v:v*v.conjugate().T
P0=I-D(z)
n1=(z+x)/sqrt(2)
n2=(z+x+u)/sqrt(3)
P1=I-D(n1)
P2=I-D(n2)
B=P0*P2*P1*P0
C=S.simplify(B.T*B)
G=D(u)/3
d=(x+u)/sqrt(2)
h=(x+4*u)/sqrt(17)
dm=(x-u)/sqrt(2)
K2=(I-P2)*P1*P0
checks=0
def eq(a,b):
    global checks
    diff=a-b
    if isinstance(diff,S.MatrixBase):
        assert all(S.simplify(v)==0 for v in diff),diff
    else:
        assert S.simplify(diff)==0,diff
    checks+=1
def expectation(E,v):
    return S.simplify((v.conjugate().T*E*v)[0])
def density(E,rho):
    return S.simplify(S.trace(E*rho))
def U_from_pairs(a,b,aa,bb):
    # Real orthonormal pairs and oriented perpendicular basis.
    U=aa*a.T+bb*b.T+aa.cross(bb)*a.cross(b).T
    U=S.simplify(U)
    eq(U.T*U,I)
    eq(U*a,aa)
    eq(U*b,bb)
    return U
eq(B,S.Matrix([[0,0,0],[0,Q(1,2),-Q(1,3)],[0,0,Q(2,3)]]))
eq(C,S.Matrix([[0,0,0],[0,Q(1,4),-Q(1,6)],[0,-Q(1,6),Q(5,9)]]))
eq(K2.T*K2,G)
eq(P0*n2,sqrt(Q(2,3))*d)
eq(B*n2,sqrt(Q(17,108))*h)
eq(B*d,sqrt(Q(17,72))*h)
eq(B*x,x/2)
eq(B*z,S.zeros(3,1))
eq(P0*z,S.zeros(3,1))
eq(expectation(C,h),Q(281,612))
eq(expectation(C,d),Q(17,72))
eq(expectation(C,x),Q(1,4))
eq(expectation(G,d),Q(1,6))
# Arbitrary positive paired old block in span(n2,z): both images depend only on a.
a,b,r,j=S.symbols('a b r j',real=True)
old=a*D(n2)+b*D(z)+(r+S.I*j)*n2*z.T+(r-S.I*j)*z*n2.T
eq(P0*old*P0,2*a*D(d)/3)
eq(B*old*B.T,17*a*D(h)/108)
# Minimum t from positivity envelope.  Factorization uses exact fractions.
t=S.symbols('t',real=True)
gap=Q(281,612)-Q(1,4)
eq((gap-Q(11,36)*t)**2-t*(1-t)/9,(17*t-16)*(4505*t-1024)/374544)
t0=Q(1024,4505)
assert 0<t0<Q(9,34)<Q(16,17)
assert gap-Q(11,36)*t0>0
checks+=2
eq(Q(1,4)+Q(11,36)*t0+sqrt(t0*(1-t0))/3,Q(281,612))
p0=S.simplify(Q(17,96)*t0)
eq(p0,Q(32,795))
# Sharp real unitary with precursor silence, not necessarily x closure repeat.
H=(59*x-32*u)/sqrt(4505)
X=(sqrt(265)*x+4*sqrt(201)*z)/59
Uu=(sqrt(17)*H-X)/4
eq(X.T*X,S.ones(1))
eq(Uu.T*Uu,S.ones(1))
eq(X.T*Uu,S.zeros(1))
U=U_from_pairs(x,u,X,Uu)
eq(U*h,H)
eq(expectation(G,U*x),0)
eq(expectation(C,U*h),Q(281,612))
eq(expectation(G,U*h),t0/3)
eq(expectation(G,U*d),p0)
eq(expectation(G,U*h),Q(32,17)*expectation(G,U*d))
eq(Q(3,55)*p0,Q(32,14575))
# Removing precursor silence: preserve the h scalar with d silent under one unitary.
DD=(5*sqrt(265)*x+sqrt(337)*z)/(59*sqrt(2))
MM=(5*DD-sqrt(34)*H)/3
V=U_from_pairs(d,dm,DD,MM)
eq(V*h,H)
eq(expectation(C,V*h),Q(281,612))
eq(expectation(G,V*d),0)
assert expectation(G,V*x)>0
checks+=1
# Remove retained h scalar, retain precursor and all global information.
swap=z*u.T+u*z.T+D(x)
eq(swap.T*swap,I)
eq(expectation(G,swap*x),0)
eq(expectation(G,swap*d),0)
eq(expectation(C,swap*h),Q(1,68))
# Silent capacity is exactly [0,1/4]; explicit endpoint unitaries and interior.
for c in (0,Q(1,16),Q(1,8),Q(1,4)):
    Hs=sqrt(4*c)*x+sqrt(1-4*c)*z
    Horth=Hs.cross(u)
    hx=(x+4*u)/sqrt(17)
    hxorth=(4*x-u)/sqrt(17)
    W=U_from_pairs(hx,hxorth,Hs,Horth)
    for ray in (x,d,h):eq(expectation(G,W*ray),0)
    eq(expectation(C,W*h),c)
# Common channel cannot be dropped: choose map for h alone as identity.
eq(expectation(C,h),Q(281,612))
eq(expectation(G,swap*d),0)
# With X fixed, exact weighted same-reader relation for arbitrary Hermitian
# output matrix elements on the source plane. Avoid assuming a real map.
aa,bb,rr,ii=S.symbols('aa bb rr ii',real=True)
M=S.Matrix([[aa,rr+S.I*ii],[rr-S.I*ii,bb]])
dn=S.Matrix([1,1])/sqrt(2)
hn=S.Matrix([1,4])/sqrt(17)
eq(17*expectation(M,hn)-32*expectation(M,dn)+15*aa,-24*rr)
# Direct density/Kraus control on a nonunitary global isometry:
# channel mixture of identity, reversible swap, phase flip.
phase=D(z)+D(x)-D(u)
for w,v in ((Q(1,2),0),(Q(1,4),Q(1,4)),(0,Q(1,2)),(0,1),(1,0)):
    ks=[sqrt(w)*I,sqrt(v)*phase,sqrt(1-w-v)*swap]
    eq(sum((k.T*k for k in ks),S.zeros(3)),I)
    phi=lambda ray:sum((k*D(ray)*k.T for k in ks),S.zeros(3))
    eq(phi(x),D(x))
    rd,rh=phi(d),phi(h)
    s=S.simplify((17*density(C,rh)-32*density(C,rd)+15*Q(1,4))/4)
    eq(s,w-v)
    eq(density(G,rh),Q(32,17)*density(G,rd))
    eq(density(G,rd),(w+v)/6)
    assert S.simplify(density(G,rd)-s*s/6)>=0
    checks+=1
# Affine contrast sharpness at positive/negative/interior overlap, including imaginary phase.
for a in (-1,-Q(3,5),0,Q(3,5),1):
    b=sqrt(1-a*a)
    F=U_from_pairs(x,u,x,a*u+b*z)
    s=S.simplify((17*expectation(C,F*h)-32*expectation(C,F*d)+15*expectation(C,F*x))/4)
    eq(s,a)
    eq(expectation(G,F*d),a*a/6)
# Simultaneous change of basis (complex rephase/permutation) leaves readings and exact ratio.
R=S.Matrix([[0,S.I,0],[0,0,1],[1,0,0]])
eq(R.conjugate().T*R,I)
for ray in (x,d,h):
    for E in (C,G):
        eq(expectation(R*E*R.conjugate().T,R*U*ray),expectation(E,U*ray))
print(json.dumps(dict(
    checks=checks,
    source=dict(paired_p0_weight="3/55",paired_closure_weight="17/1320",
                h_reading="281/612",d_reading="17/72",x_reading="1/4",
                raw_n2_to_h_weight="17/108",d_to_h_weight="17/72"),
    minimal=dict(t_h=str(t0),focus_G=str(p0),weighted_if_J_retained="32/14575",
                 silent_C_threshold="1/4",identity_focus_G="1/6"),
    controls=dict(precursor_removed_focus_G="0",precursor_removed_h_C="281/612",
                  h_scalar_removed_focus_G="0",silent_h_C="1/68",
                  affine_identity="s=1",affine_sharp="p=s^2/6",reference_basis="invariant")
),sort_keys=True,indent=2))
