"""Exact PR365 branch equivalence. SymPy 1.14.0; no RNG."""
import json
import sympy as s
from itertools import product
R=s.Rational
I=s.eye(3); z,x,u=[I[:,i] for i in range(3)]
P=lambda a:a*a.H
k=s.kronecker_product
def clean(A): return A.applyfunc(s.simplify)
def eq(A,B): assert clean(A-B)==s.zeros(*A.shape), (A,B)
def sc(a): return s.simplify(a)
def prob(A,r): return sc(s.trace(A*r*A.H))
def act(A,r): return clean(A*r*A.H)
def ptr(r): return s.Matrix(3,3,lambda a,b:sc(sum(r[3*a+i,3*b+i] for i in range(3))))
def old(r): return s.Matrix(3,3,lambda a,b:sc(sum(r[3*i+a,3*i+b] for i in range(3))))
def rot(a,b):
    # exact stock q p - p q formula, with projection onto orthonormalized plane
    c=sc((a.H*b)[0]); v=clean((b-c*a)/s.sqrt(1-c*c))
    return clean(I+(c-1)*(P(a)+P(v))+s.sqrt(1-c*c)*(v*a.H-a*v.H))
def ctl(blocks): return s.diag(*blocks)
d=(x+u)/s.sqrt(2); n1=(z+x)/s.sqrt(2); n2=(z+x+u)/s.sqrt(3)
p0=I-P(z); p1=I-P(n1); p2=I-P(n2)
legs=[I-p0,(I-p1)*p0,(I-p2)*p1*p0,(I-p0)*p2*p1*p0,p0*p2*p1*p0]
K2=clean(legs[2]); eq(K2,n2*u.H/s.sqrt(3))
L=legs[-1]; eq(sum((a.H*a for a in legs),s.zeros(3)),I)
Uold=ctl([rot(n1,z),rot(n2,z),I])
Ucal=clean(ctl([I,rot(d,x),rot(d,x)])*Uold)
eye9=s.eye(9)
S=P(x)+P(u); T=P(z)+P(d); D=P(z)+P(x)
E=k(S,T)+k(P(z),I)
Q6=k(S,T)+k(P(z),D)
G=k(P(z),K2); C=k(I,K2)*Ucal
eq(Ucal.H*Ucal,eye9); eq(C*E,G*E)
assert E.rank()==7 and Q6.rank()==6
eq(3*C.H*C,eye9-Q6); eq(E*(C.H*C-G.H*G)*E,s.zeros(9))
frame=[k(a,b) for a,b in [(z,z),(z,x),(z,u),(x,z),(x,d),(u,z),(u,d)]]
# independently generate restricted map via seven coordinate columns and 49 outer products
out=k(z,n2)/s.sqrt(3)
for j,v in enumerate(frame):
    eq(C*v,out if j==2 else s.zeros(9,1))
    for l,w in enumerate(frame):
        eq(act(C,v*w.H), P(out) if j==l==2 else s.zeros(9))
# Actual full precursor from independently traced source row-space projector.
v=s.Matrix([s.sqrt(3),s.sqrt(2),s.sqrt(6)])/s.sqrt(11)
enc=s.Matrix.hstack(k(z,n1),k(x,n2),k(u,z))
prec=act(enc,(I-P(v))/2)
assert sc(s.trace(prec))==1
eq(E*prec,prec)
raw0=act(k(S,I),prec); assert sc(s.trace(raw0))==R(7,11)
raw=raw0/R(7,11)
B=s.Matrix([[9,-2*s.sqrt(3)],[-2*s.sqrt(3),5]])/14
source_cols=s.Matrix.hstack(k(x,n2),k(u,z))
eq(raw,act(source_cols,B))
def selected(q):
    f=k((I+P(q))/s.sqrt(2),I); a=act(f,raw)
    return clean(a/s.trace(a))
def compare(r):
    eq(E*r,r); eq(act(C,r),act(G,r))
    return str(prob(G,r))
focus=selected((z+x)/s.sqrt(2)); quiet_in=selected((x+u)/s.sqrt(2)); quiet_perp=selected((z+u)/s.sqrt(2))
complex_q=selected((z+s.I*x+u)/s.sqrt(3))
unread=clean(R(7,8)*raw+k(I/3,old(raw))/8)
cases={name:compare(r) for name,r in dict(precursor=prec,no_writer=raw,focus=focus,quiet_inside=quiet_in,quiet_perp=quiet_perp,complex=complex_q,unread=unread).items()}
assert cases['focus']=='1/110' and cases['unread']=='1/336'
assert all(cases[n]=='0' for n in ['precursor','no_writer','quiet_inside','quiet_perp'])
# Existing P0 and L coincidence statistics on T only; both fail full precursor silence.
for r in (raw,focus,quiet_in,quiet_perp,complex_q,unread):
    assert prob(k(P(z),p0),r)==6*prob(G,r)
    assert prob(k(P(z),L),r)==R(17,12)*prob(G,r)
p0pre=prob(k(P(z),p0),prec); lpre=prob(k(P(z),L),prec)
assert p0pre>0 and lpre>0
# Actual quiet supports plus full precursor fill Q6.
quiet_rays=[selected(x),quiet_in,quiet_perp,prec]
gram=clean(sum(quiet_rays,s.zeros(9)))
assert gram.rank()==6; eq(Q6*gram,gram)
# Compare alternative supplied routes on the exact same source.
routes={'archived': Uold,'partial':ctl([I,rot(d,x),rot(d,x)]),
        'optimal':ctl([rot(d,u),rot(d,x),rot(d,x)]),
        'idle':ctl([rot(d,x)]*3),'identity':eye9}
route_results={}
for name,V in routes.items():
    A=k(I,K2)*V
    route_results[name]={'focus':str(prob(A,focus)),'quiet_inside':str(prob(A,quiet_in)),
        'precursor':str(prob(A,prec)),'unread':str(prob(A,unread)),
        'whole_branch_equal_on_E':clean((A-G)*E)==s.zeros(9)}
assert route_results['partial']['whole_branch_equal_on_E']
assert route_results['archived']['quiet_inside']=='7/522'
# A different trace-three calibrated map preserves all effect statistics but not joint pointer output.
swap=s.Matrix([[0,1,0],[1,0,0],[0,0,1]])
Cmix=k(I,K2)*k(swap,I)*Ucal
eq(Cmix.H*Cmix,C.H*C)
assert act(Cmix,focus)!=act(C,focus)
eq(old(act(Cmix,focus)),old(act(G,focus)))
# Independent mismatched pair on quiet ray yields false coincidence.
mismatch=k(ptr(quiet_perp),old(quiet_perp))
false=prob(G,mismatch); assert false>0
# Outside E where calibration's additional bright directions live.
outside=k(x,(x-u)/s.sqrt(2)); assert sc((outside.H*E*outside)[0])==0
assert prob(C,P(outside))==R(1,3) and prob(G,P(outside))==0
# Product effect premise removal: P_z tensor P0/6 is a different effect
# with same compression on selected/unread support I tensor T only.
EF=k(I,T); F=G.H*G; alt=k(P(z),p0/6)
eq(EF*(F-alt)*EF,s.zeros(9))
assert clean(E*(F-alt)*E)!=s.zeros(9)
# A local effect cannot reproduce target: identical pointer z but old z/u;
# identical old d but pointer z/x. These are admitted E states.
assert prob(G,P(k(z,z)))==0 and prob(G,P(k(z,u)))==R(1,3)
assert prob(G,P(k(x,d)))==0 and prob(G,P(k(z,d)))==R(1,6)
# Covariance, simultaneous arbitrary permutation and phase on both named objects.
perm=k(swap,s.Matrix([[0,0,1],[1,0,0],[0,1,0]])*s.diag(1,s.I,-1))
eq(perm*C*E*perm.H,perm*G*E*perm.H)
# Wrong record, dropped source component, and mismatched old leg cannot stand in.
assert clean((k(P(x),K2)-G)*E)!=s.zeros(9)
assert clean((k(P(z),legs[1])-G)*E)!=s.zeros(9)
print(json.dumps({'domain_rank':E.rank(),'quiet_span_rank':gram.rank(),'matrix_units_checked':49,
    'selected_and_unread':cases,'routes':route_results,
    'precursor_existing_p0':str(p0pre),'precursor_existing_closure':str(lpre),
    'mismatched_quiet':str(false),'outside_domain_calibrated':'1/3',
    'outside_domain_product':'0','label_permuted_output_unequal':True,
    'product_nonunique_without_full_z_block':True},sort_keys=True,indent=2))

