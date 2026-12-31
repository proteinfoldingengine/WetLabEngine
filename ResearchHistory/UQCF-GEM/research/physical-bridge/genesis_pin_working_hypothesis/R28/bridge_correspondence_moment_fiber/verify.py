import sympy as s
from itertools import product
I=s.eye(2); X=s.Matrix([[0,1],[1,0]]); Y=s.Matrix([[0,-s.I],[s.I,0]]); Z=s.diag(1,-1)
R=s.Matrix([[1,-1],[1,1]])/s.sqrt(2)
k=s.kronecker_product
simp=lambda a:a.applyfunc(s.expand) if isinstance(a,s.MatrixBase) else s.expand(a)
checks={}
def eq(a,b,key):
    assert simp(a-b)==(s.zeros(*a.shape) if isinstance(a,s.MatrixBase) else 0), (key,a,b)
    checks[key]=checks.get(key,0)+1

def phase(t):
    c=(1-t*t)/(1+t*t); d=2*t/(1+t*t)
    return c,d,(I-s.I*t*X)*R/s.sqrt(1+t*t)

def unitary(ts):
    m=len(ts); U=s.zeros(2*m); cs=[]; ds=[]
    for j,t in enumerate(ts):
        c,d,V=phase(t); cs.append(c);ds.append(d)
        E=s.zeros(m);E[j,j]=1;U+=k(V,E)
    return U,s.diag(*cs),s.diag(*ds)

def test(ts,weights):
    m=len(ts); M=s.eye(m); W=s.diag(*weights); Om=k(I/2,W)
    U,C,D=unitary(ts); XX=k(X,M); ZZ=k(Z,M); YY=k(Y,M); xp=simp(U*XX*U.H)
    eq(U*U.H,s.eye(2*m),'unitarity');eq(U*Om*U.H,Om,'density');eq(U*ZZ*U.H,XX,'designated_match')
    eq(xp,-k(Z,C)+k(Y,D),'native_expansion');eq(C*C+D*D,M,'circle')
    c=simp(s.trace(W*C));d=simp(s.trace(W*D));eq(-s.trace(Om*ZZ*xp),c,'mixed_c');eq(s.trace(Om*YY*xp),d,'mixed_d')
    lo=max(s.S(0),2*max(weights)-1); r2=simp(c*c+d*d);assert r2>=lo*lo and r2<=1;checks['annulus'] = checks.get('annulus',0)+1
    if r2==1:
        eq(C,c*M,'outer_C');eq(D,d*M,'outer_D')
    # exact state-weighted map error against a selected rational direction
    c0,d0,V0=phase(s.Rational(1,2));target=-c0*ZZ+d0*YY
    eq((xp-target)**2,2*k(I,M-c0*C-d0*D),'map_error_operator')
    eq(s.trace(Om*(xp-target)**2),2*(1-c0*c-d0*d),'map_error_weighted')
    return U,Om,XX,YY,ZZ,xp,c,d

T=list(map(s.Rational,[-1,0,1]))
for t in T:test([t],[s.S(1)])
for w in [s.Rational(3,4),s.Rational(1,2),s.Rational(2,3)]:
    for ts in product(T,repeat=2):test(ts,[w,1-w])
# Boundary radius with opposite directions and several orientations
for w in [s.Rational(3,4),s.Rational(1,2),s.Rational(2,3)]:
    for t in [s.Rational(1,2)]:
        *_,c,d=test([t,-1/t],[w,1-w]);eq(c*c+d*d,(2*w-1)**2,'inner_radius')
# Exact fixed-state witness at c=3/5, d=4/5
U,Om,XX,YY,ZZ,xp,c,d=test([s.Rational(1,2)]*2,[s.Rational(3,4),s.Rational(1,4)])
eq(c,s.Rational(3,5),'witness');eq(d,s.Rational(4,5),'witness')
V=k(I,s.diag(1,-1)); Ualt=U*V
for a in [XX,YY,ZZ]:eq(U*a*U.H,Ualt*a*Ualt.H,'silent_native')
eq(Ualt*Om*Ualt.H,Om,'silent_density')
# Relabel all matrices simultaneously with the same fixed permutation
L=s.eye(4)[[2,0,3,1],:];eq(-s.trace((L*Om*L.H)*(L*ZZ*L.H)*(L*xp*L.H)),c,'relabel');eq(s.trace((L*Om*L.H)*(L*YY*L.H)*(L*xp*L.H)),d,'relabel')
# Nonstationary control: same native correspondence, but multiplicity swap changes W
bad=U*k(I,X); assert simp(bad*Om*bad.H-Om)!=s.zeros(4); checks['nonstationary_rejected']=1
assert ZZ!=XX;checks['identity_fails_designated_map']=1
changed=0; phase_changed=0
for i,j in product(range(4),repeat=2):
    E=s.zeros(4);E[i,j]=1
    eq(s.eye(4)*E*s.eye(4),E,'pointwise_identity');eq(U.H*(U*E*U.H)*U,E,'inverse_recovery');eq(Ualt.H*(Ualt*E*Ualt.H)*Ualt,E,'alternate_inverse_recovery')
    changed+=simp(U*E*U.H-E)!=s.zeros(4)
    phase_changed+=simp(Ualt*E*Ualt.H-U*E*U.H)!=s.zeros(4)
assert changed>0 and phase_changed>0
print('checks',sorted(checks.items()));print('matrix units changed by selected correspondence',changed);print('matrix units distinguishing silent phase',phase_changed);print('PASS')
