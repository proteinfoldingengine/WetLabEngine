"""Exact pretransport record sufficiency audit; SymPy 1.14.0; no RNG."""
import json
import sympy as s
R=s.Rational
I=s.eye(3); z,x,u=[I[:,i] for i in range(3)]
P=lambda a:a*a.H
k=s.kronecker_product
def clean(A): return A.applyfunc(s.simplify)
def eq(A,B): assert clean(A-B)==s.zeros(*A.shape), (A,B)
def sc(v): return s.simplify(v)
def tr(A,r): return sc(s.trace(A*r))
def act(A,r): return clean(A*r*A.H)
def old(r): return s.Matrix(3,3,lambda a,b:sc(sum(r[3*i+a,3*i+b] for i in range(3))))
def ptr(r): return s.Matrix(3,3,lambda a,b:sc(sum(r[3*a+i,3*b+i] for i in range(3))))
def poly(A): return [sc(v) for v in A.charpoly().all_coeffs()]
def positive(A):
    eq(A,A.H)
    assert all(sc(A[:i,:i].det())>0 for i in range(1,A.rows+1))
d=(x+u)/s.sqrt(2); n1=(z+x)/s.sqrt(2); n2=(z+x+u)/s.sqrt(3)
Z=P(z); S=I-Z; T=Z+P(d); E=k(S,T)+k(Z,I)
p0=S; p1=I-P(n1); p2=I-P(n2)
K2=clean((I-p2)*p1*p0); L=clean(p0*p2*p1*p0); L2=clean(L.H*L)
eq(K2,n2*u.H/s.sqrt(3))
eq(L2,s.Matrix([[0,0,0],[0,R(1,4),-R(1,6)],[0,-R(1,6),R(5,9)]]))
F=k(Z,K2.H*K2); J0=k(Z,p0); JL=k(Z,L2)
Y0=k(I,p0); W2=k(I,K2.H*K2)
eq(E*(F-W2+(Y0-J0)/6)*E,s.zeros(9))
# Direct independent matrix-unit expectations and conditional reference contractions.
frame=[k(a,b) for a,b in [(z,z),(z,x),(z,u),(x,z),(x,d),(u,z),(u,d)]]
for a in frame:
    for b in frame:
        m=a*b.H
        assert tr(F,m)==tr(W2,m)-(tr(Y0,m)-tr(J0,m))/6
eq(k(I,T)*(F-J0/6)*k(I,T),s.zeros(9))
# Actual source reconstruction from normalized encoding row frame, not supplied outputs.
v=s.Matrix([s.sqrt(3),s.sqrt(2),s.sqrt(6)])/s.sqrt(11)
enc=s.Matrix.hstack(k(z,n1),k(x,n2),k(u,z))
prec=act(enc,(I-P(v))/2)
raw0=act(k(S,I),prec); assert sc(s.trace(raw0))==R(7,11)
raw=raw0/R(7,11)
rho0=old(raw)
eq(rho0,R(9,14)*P(n2)+R(5,14)*Z)
def selected(q):
    a=act(k((I+P(q))/s.sqrt(2),I),raw)
    return clean(a/s.trace(a))
focus=selected((z+x)/s.sqrt(2)); quiet1=selected((x+u)/s.sqrt(2)); quiet2=selected((z+u)/s.sqrt(2))
unread=clean(R(7,8)*raw+k(I/3,rho0)/8)
cases={}
for name,r in dict(precursor=prec,no_writer=raw,focus=focus,quiet_inside=quiet1,quiet_perp=quiet2,complex=selected((z+s.I*x+u)/s.sqrt(3)),unread=unread).items():
    eq(E*r,r)
    a,b,c,h=map(lambda O:tr(O,r),(J0,Y0,W2,F))
    assert h==c-(b-a)/6
    cases[name]=[str(q) for q in (a,b,c,h)]
assert cases['focus'][-1]=='1/110' and cases['unread'][-1]=='1/336'
assert cases['precursor'][-1]=='0' and cases['precursor'][0]=='2/11'
assert tr(JL,prec)==R(1,22)
assert 0<tr(J0,prec)<1 and 0<tr(JL,prec)<1 and 0<tr(W2,prec)<1
# Perturbation: all linear recorded quantities vanish on Delta.
Delta=s.Matrix([[0,-6+s.I*s.sqrt(66),17],[-6-s.I*s.sqrt(66),12,-11],[17,-11,-12]])
eq(Delta,Delta.H)
for O in (I,p0,p1,p2,L2,rho0): assert tr(O,Delta)==0
assert Delta.det().simplify()==0
assert poly(Delta)==[1,0,-656,0]
assert tr(K2.H*K2,Delta)==-4
D=R(5,42)*(I-3*Z); mid=clean(rho0+D)
assert tr(mid,Delta)==0 and tr(mid**2,Delta)==0
assert tr(D,Delta)==0 and tr(D**2,Delta)==0
positive(mid-I/12)
a=R(1,1000)
plus=clean(mid+a*Delta); minus=clean(mid-a*Delta)
positive(plus); positive(minus)
assert poly(plus)==poly(minus)
# Same full old spectrum and distance to fixed old prior (Hermitian differences).
assert poly(plus-rho0)==poly(minus-rho0)
rplus=k(Z,plus); rminus=k(Z,minus)
eq(E*rplus,rplus); eq(E*rminus,rminus); eq(ptr(rplus),ptr(rminus))
assert poly(rplus)==poly(rminus)
effects=[k(I,V) for V in (p0,p1,p2,L2)]+[k(Z,I),J0,JL]
same=[tr(O,rplus) for O in effects]
assert same==[tr(O,rminus) for O in effects]
hits=[tr(F,r) for r in (rplus,rminus)]
assert hits[1]-hits[0]==R(1,125)
assert hits[0]>0
for r in (rplus,rminus): assert tr(F,r)==tr(W2,r)-(tr(Y0,r)-tr(J0,r))/6
# Covariance in a deliberately complex coordinate frame and distinct factor relabelings.
V=s.Matrix([[0,1,0],[0,0,s.I],[1,0,0]])
W=s.Matrix([[0,0,1],[1,0,0],[0,-s.I,0]])
U=k(V,W); eq(U.H*U,s.eye(9))
eq((U*E*U.H)*(U*(F-W2+(Y0-J0)/6)*U.H)*(U*E*U.H),s.zeros(9))
for r,h in zip((rplus,rminus),hits): assert tr(U*F*U.H,act(U,r))==h
# Domain-removal control: x⊗u gives actual G=0, signed formula 1/6.
outside=P(k(x,u)); assert tr(F,outside)==0
assert tr(W2,outside)-(tr(Y0,outside)-tr(J0,outside))/6==R(1,6)
# Same individual marginals without association: quiet false click.
mis=k(ptr(quiet2),old(quiet2)); assert tr(F,mis)==R(5,1849)
print(json.dumps(dict(E_rank=E.rank(),matrix_units_checked=49,
    cases_order=['joint_P0','raw_old_P0','raw_old_K2','target_G'],cases=cases,
    precursor_joint_L=str(tr(JL,prec)),precursor_old_K2=str(tr(W2,prec)),
    collision_record_order=['old_P0','old_P1','old_P2','old_L','pointer_Z','joint_P0','joint_L'],
    collision_records=list(map(str,same)),collision_hits=list(map(str,hits)),
    collision_gap=str(hits[1]-hits[0]),old_shared_characteristic=list(map(str,poly(plus))),
    difference_to_original_prior_shared_characteristic=list(map(str,poly(plus-rho0))),
    perturbation_characteristic=list(map(str,poly(Delta))),midpoint_strictly_above='1/12',
    outside_E_signed_estimate='1/6',outside_E_actual='0',mispaired_quiet='5/1849'),sort_keys=True,indent=2))
