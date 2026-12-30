"""Exact checks for source-supported closure sufficiency; SymPy 1.14.0, no RNG."""
import json
import sympy as s
R=s.Rational
I=s.I
eye=s.eye(3)
z,x,u=[eye[:,j] for j in range(3)]
def pr(v): return v*v.H
def simp(a): return a.applyfunc(s.simplify) if isinstance(a,s.MatrixBase) else s.simplify(a)
def eq(a,b):
    if isinstance(a,s.MatrixBase): assert simp(a-b)==s.zeros(*a.shape), (a,b)
    else: assert s.simplify(a-b)==0, (a,b)
def mass(K,rho): return simp(s.trace(K*rho*K.H))
d=(x+u)/s.sqrt(2)
n=(z+x+u)/s.sqrt(3)
Q=eye-pr(z)
P1=eye-pr((z+x)/s.sqrt(2))
P2=eye-pr(n)
C=Q*P2*P1*Q
legs=[pr(z),(eye-P1)*Q,(eye-P2)*P1*Q,(eye-Q)*P2*P1*Q,C]
eq(sum((k.H*k for k in legs),s.zeros(3)),eye)
S=z.row_join(d)
eq(S.H*S,s.eye(2))
rates=[R(0),R(1,4),R(1,6),R(25,72),R(17,72)]
eq(sum(rates),1)
for j,k in enumerate(legs):
    target=s.diag(1,0) if j==0 else s.diag(0,rates[j])
    eq(S.H*k.H*k*S,target)
    if j: eq(k*z,s.zeros(3,1))
    else: eq(k*d,s.zeros(3,1))
# Independent symbolic compression of the whole CP instrument, all four matrix units.
for a in range(2):
    for b in range(2):
        e=s.zeros(2);e[a,b]=1
        for j,k in enumerate(legs):
            target=(k*z)*(k*z).H if (j,a,b)==(0,0,0) else ((k*d)*(k*d).H if j and a==b==1 else s.zeros(3))
            eq(k*S*e*S.H*k.H,target)
# Reading geometry on the support, including full Hermitian real and imaginary directions.
t,c,h=s.symbols("t c h",real=True)
rho=S*s.Matrix([[1-t,c-I*h],[c+I*h,t]])*S.H
read=lambda r:[simp(s.trace(p*r)) for p in (Q,P1,P2)]
ys=read(rho)
eq(ys[0],t)
eq(ys[1],R(1,2)+t/4-c/s.sqrt(2))
eq(ys[2],R(4,3)*ys[1]-R(2,3)*t)
# Literal source x,n and u,z, A A* from upstream.py; original I_2/2 prior.
kron=s.kronecker_product
L=kron(x,n).row_join(kron(u,z))
eq(L.H*L,s.eye(2))
B=s.Matrix([[9,-s.sqrt(12)],[-s.sqrt(12),5]])/14
assert B.det()>0 and B[0,0]>0
raw=L*B*L.H
def old(joint):
    return simp(sum((joint[3*j:3*j+3,3*j:3*j+3] for j in range(3)),s.zeros(3)))
def calc(q):
    eq(q.H*q,s.eye(1))
    K=(eye+pr(q))/s.sqrt(2)
    E=(eye+3*pr(q))/2
    eq(K.H*K,E)
    local=kron(K,eye)
    un=simp(local*raw*local.H)
    den=simp(s.trace(un))
    r=simp(old(un)/den)
    # Independent coefficient formula via effect on the two named pointer columns.
    A=s.Matrix(2,2,lambda a,b:B[a,b]*E[b+1,a+1])
    N=n.row_join(z)
    direct=simp(N*A*N.H)
    eq(s.trace(direct),den)
    eq(r,direct/den)
    eq(S*S.H*r,r)
    eq(s.trace(r),1)
    weights=[mass(k,r) for k in legs]
    pp=mass(kron(pr(z),Q),un)/den
    cc=mass(kron(pr(z),C),un)/den
    eq(pp,simp(B[0,0]*pr(q)[0,0]*pr(q)[1,1]/3/den))
    eq(cc,simp(B[0,0]*pr(q)[0,0]*pr(q)[1,1]*R(17,216)/den))
    return den,r,read(r),weights,simp(pp),simp(cc)
rays={"quiet_anchor":z,"open":z/s.sqrt(2)+(x+I*u)/2,
      "open_conjugate":z/s.sqrt(2)+(x-I*u)/2,
      "quiet_plane":(x+I*u)/s.sqrt(2),
      "archived_focus":(x+z)/s.sqrt(2)}
results={label:calc(q) for label,q in rays.items()}
base=results["quiet_anchor"]
for label in ("open","open_conjugate","quiet_plane"):
    a=results[label]
    eq(s.Matrix(a[2]),s.Matrix(base[2]))
    eq(s.Matrix(a[3]),s.Matrix(base[3]))
    for k in legs: eq(k*a[1]*k.H,k*base[1]*k.H)
eq(results["open"][4],R(3,98))
eq(results["open"][5],R(17,2352))
eq(results["open_conjugate"][5],R(17,2352))
eq(results["quiet_plane"][5],0)
eq(base[5],0)
eq(base[3][-1],R(17,168))
eq(results["archived_focus"][3][-1],R(17,132))
eq(s.Matrix(results["archived_focus"][2]),s.Matrix([R(6,11),R(4,11),R(4,33)]))
coh={label:simp((S.H*a[1]*S)[1,0]) for label,a in results.items()}
eq(coh["open"],3*s.sqrt(2)/14-3*I*s.sqrt(2)/49)
eq(coh["quiet_plane"],3*s.sqrt(2)/14-3*I*s.sqrt(2)/35)
# Exact inverse for the supplied event density and two old readings on this source.
for label,a in results.items():
    den,_,(t0,y1,_),_,_,jc=a
    ex=R(7,3)*den*t0
    eu=R(14,5)*den*(2*y1-t0)
    ax=(2*ex-1)/3; au=(2*eu-1)/3
    az=1-ax-au
    eq(ax,pr(rays[label])[1,1]);eq(au,pr(rays[label])[2,2])
    eq(jc,R(17,336)*ax*az/den)
# Complete equal-reading fiber: |qx|^2=|qu|^2=a, Re(qx*conj(qu))=0.
a0=s.symbols("a0", real=True)
D=(1+3*a0)/2
j=R(17,336)*a0*(1-2*a0)/D
crit=(s.sqrt(10)-2)/6
eq(s.diff(j,a0).subs(a0,crit),0)
eq(j.subs(a0,0),0);eq(j.subs(a0,R(1,2)),0)
maximum=R(17,216)-17*s.sqrt(10)/756
eq(j.subs(a0,crit),maximum)
# Direct support-state proof: on the family A_11=9/14, A_22=5/14,
# and purely imaginary A_12, so all three readings are independent of a0.
eq(ys[0].subs(t,R(3,7)),R(3,7))
eq(ys[1].subs({t:R(3,7),c:3*s.sqrt(2)/14}),R(11,28))
eq(ys[2].subs({t:R(3,7),c:3*s.sqrt(2)/14}),R(5,21))
# Global isometry preserves scalar product of input columns; no claim selected K is TP.
W=s.Matrix.vstack(*legs)
eq(W.H*W,eye)
for k in legs:
    eq(k*results["open"][1]*k.H,k*results["open_conjugate"][1]*k.H)
# Distinct old densities, but related by unitary within the supported plane.
a=coh["open"]
phase=simp(s.conjugate(a)/a)
U=pr(z)+phase*pr(d)+eye-S*S.H
eq(U.H*U,eye)
eq(U*results["open"][1]*U.H,results["open_conjugate"][1])
assert simp(W*(results["open"][1]-results["open_conjugate"][1])*W.H)!=s.zeros(15)
# Premise removal: equal first read, different active direction, different closure;
# even the entire three readings can collide outside S as in section 5.6.3.
eq(read(pr(x))[0],read(pr(u))[0])
eq(mass(C,pr(x)),R(1,4));eq(mass(C,pr(u)),R(5,9))
H=s.Matrix([[0,R(1,2),-R(1,2)],[R(1,2),-1,0],[-R(1,2),0,1]])
rp=eye/3+H/12;rm=eye/3-H/12
eq(s.Matrix(read(rp)),s.Matrix(read(rm)))
eq(mass(C,rp)-mass(C,rm),R(11,216))
# Simultaneous frame permutation is a change of coordinates, not receiver selection.
V=s.Matrix([[0,1,0],[0,0,1],[1,0,0]])
for q in (results["open"][1],base[1]):
    for k in legs: eq(V*k*q*k.H*V.H,(V*k*V.H)*(V*q*V.H)*(V*k*V.H).H)
out={"scope":"exact source-envelope theorem; diagnostic rays, not new physical occurrences",
     "active_rates":[str(v) for v in rates[1:]],
     "equal_reading_joint_closure_max":str(maximum),"maximizing_pointer_population":str(crit),
     "supplied_density_inverse_verified":True,
     "cases":{label:{"density":str(v[0]),"old_coherence_dz":str(coh[label]),
                     "old_readings":[str(x) for x in v[2]],"stopped_weights":[str(x) for x in v[3]],
                     "joint_p0":str(v[4]),"joint_closure":str(v[5])} for label,v in results.items()},
     "controls":{"all_support_matrix_units":4,"all_stopped_legs":5,"unitary_matched_coherence":True,
                 "global_isometry_preserves_distinction":True,"full_domain_collision_gap":"11/216",
                 "same_y0_outside_support_closure":["1/4","5/9"],"simultaneous_permutation":True}}
print(json.dumps(out,indent=2,sort_keys=True))
