"""Exact author checker, finite QM, no RNG or numerical campaign.

Reconstruct actual raw-pair state and original positive selected filter directly.
Use a separate coefficient-compression inverse, and compare exact probabilities.
"""
import json
import sympy as S

R=S.Rational
I=S.I
sq=S.sqrt
simpl=S.simplify
eye=S.eye(3)
z,x,u=[eye[:,i] for i in range(3)]
d=(x+u)/sq(2)
n=(z+x+u)/sq(3)
P=lambda v:v*v.H
M=lambda a:simpl(a)
def eq(a,b):
    if isinstance(a,S.MatrixBase):
        assert (a-b).applyfunc(simpl)==S.zeros(*a.shape),(a,b)
    else:
        assert simpl(a-b)==0,(a,b)
def kron(a,b): return S.kronecker_product(a,b)
def old(rho):
    return S.Matrix(3,3,lambda i,j:simpl(sum(rho[3*k+i,3*k+j] for k in range(3))))
B=S.Matrix([[9,-sq(12)],[-sq(12),5]])/14
L=S.Matrix.hstack(kron(x,n),kron(u,z))
rho0=L*B*L.H
old0=old(rho0)
N=S.Matrix.hstack(n,z)
T=S.Matrix.hstack(d,z)
Q=eye-P(z)
P1=eye-P((z+x)/sq(2))
P2=eye-P(n)
C=Q*P2*P1*Q
F=[P(z),(eye-P1)*Q,(eye-P2)*P1*Q,(eye-Q)*P2*P1*Q,C]
eq(sum((k.H*k for k in F),S.zeros(3)),eye)
eq((C*n).norm()**2,R(17,108))
eq(old0,N*S.diag(B[0,0],B[1,1])*N.H)
B0=T.H*old0*T
eq(B0[0,0],R(3,7))
eq(B0[0,1],3*sq(2)/14)
Jop=kron(P(z),C.H*C)
def trace(a):return simpl(S.trace(a))
def collect(q,eta=R(1,2),coef=B):
    eq(q.H*q,S.ones(1))
    k=sq(1-eta)*eye+(sq(1+2*eta)-sq(1-eta))*P(q)
    post=kron(k,eye)*L*coef*L.H*kron(k,eye).H
    D=trace(post)
    post=post.applyfunc(lambda f:simpl(f/D))
    oldstate=old(post)
    rt=(T.H*oldstate*T).applyfunc(simpl)
    prior=old(L*coef*L.H)
    delta2=simpl(trace((oldstate-prior)**2)/2)
    y=[trace(A*oldstate) for A in [Q,P1,P2]]
    J=trace(Jop*post)
    return dict(D=D,J=J,rho=oldstate,rt=rt,y=y,delta2=delta2,post=post)
def inverse(y,delta2):
    t,y1,y2=y
    r=sq(2)*(R(1,2)+t/4-y1)
    b2=simpl(delta2-(t-R(3,7))**2-(r-3*sq(2)/14)**2)
    f=R(7,3)*t
    h=R(14,5)*(2*y1-t)
    off2=R(49,2)*((r-t/sq(2))**2+b2)
    m=simpl((f+h-sq((f-h)**2+4*off2))/2)
    D=simpl(1/(2*m))
    px=simpl((2*D*f-1)/3)
    pu=simpl((2*D*h-1)/3)
    pz=simpl(1-px-pu)
    return D,simpl(R(17,336)*px*pz/D),b2
rays={
    "identity_selected":z,
    "matched_open":z/sq(2)+(x+I*u)/2,
    "matched_conjugate":z/sq(2)+(x-I*u)/2,
    "matched_quiet_upper":(x+I*u)/sq(2),
    "archived_focus":(x+z)/sq(2),
    "same_density_quiet":(3*u+z)/sq(10),
    "x":x,"u":u,
    "real_both":(z+x+u)/sq(3),
    "complex_nonmatched":(z+I*x+u)/sq(3),
}
out={}
allcase={}
for name,q in rays.items():
    c=collect(q)
    allcase[name]=c
    den,j,b2=inverse(c["y"],c["delta2"])
    eq(den,c["D"])
    eq(j,c["J"])
    eq(b2,S.im(c["rt"][0,1])**2)
    # Separate direct nonorthogonal coefficient matrix, entrywise inverse,
    # and characteristic eigenvalue proof for this exact ray.
    Nplus=(N.H*N).inv()*N.H
    H=(Nplus*c["rho"]*Nplus.H).applyfunc(simpl)
    G=S.Matrix(2,2,lambda a,b:simpl(H[b,a]/B[b,a]))
    E=(eye+3*P(q))/2
    eq(G,E[1:,1:]/c["D"])
    eq((G-eye[:2,:2]/(2*c["D"])).det(),0)
    eq(trace(G-eye[:2,:2]/(2*c["D"])),3*(abs(q[1])**2+abs(q[2])**2)/(2*c["D"]))
    out[name]={k:str(c[k]) for k in ["D","J","delta2"]}
for name in ["matched_open","matched_conjugate","matched_quiet_upper"]:
    c=allcase[name]
    eq(S.Matrix(c["y"]),S.Matrix(allcase["identity_selected"]["y"]))
    for leg in F:
        eq(leg*c["rho"]*leg.H,leg*old0*leg.H)
eq(allcase["matched_open"]["J"],R(17,2352))
eq(allcase["matched_conjugate"]["J"],R(17,2352))
eq(allcase["matched_quiet_upper"]["J"],0)
eq(allcase["identity_selected"]["J"],0)
eq(allcase["archived_focus"]["D"],R(55,56))
eq(allcase["archived_focus"]["J"],R(17,1320))
eq(allcase["archived_focus"]["delta2"],(9*sq(6)/154)**2)
eq(allcase["same_density_quiet"]["D"],allcase["archived_focus"]["D"])
eq(allcase["same_density_quiet"]["J"],0)
# Different stock strength, same normalized state and entire diagnostic:
# fixed B, eta=8/11 instead of eta=1/2, choose a=3/32.
changed=collect(sq(R(13,16))*z+sq(R(3,32))*(x+I*u),R(8,11))
a=allcase["matched_open"]
eq(changed["rho"],a["rho"])
eq(changed["delta2"],a["delta2"])
eq(changed["D"],R(21,44))
eq(changed["J"],R(221,12544))
assert changed["J"]!=a["J"]
# Missing calibration of B: change prior while retaining full old posterior.
changed_prior=collect((x+z)/sq(2),coef=S.diag(R(18,43),R(25,43)))
eq(changed_prior["rho"],old0)
assert changed_prior["J"]>0
# Matched-fiber sharp comparison: positive old-state effects can never
# provide a strict zero on the full-rank quiet state and positive open hit.
s=S.symbols("s",real=True,nonnegative=True)
H0=S.diag(B[0,0],B[1,1])
H=H0+S.Matrix([[0,I*B[0,1]*s],[-I*B[0,1]*s,0]])
lam=S.symbols("lambda",real=True)
g=simpl((H-lam*H0).det()/H0.det())
eq(g,(1-lam)**2-R(4,15)*s**2)
eq(H0.det(),R(45,196))
eq((T.H*old0*T).det(),R(15,98))
assert simpl(R(1)-2*R(3,5)/sq(15))>0
# Independent direct tensor representation of ratio bound at open ray.
rr=a["rt"]
eq((rr-lam*B0).det()/B0.det(),(1-lam)**2-R(4,15)*R(3,7)**2)
# Coordinate covariance: simultaneously relabel both subsystems and all operators.
U=eye[:,[2,0,1]]
UU=kron(U,U)
eq(old(UU*a["post"]*UU.H),U*a["rho"]*U.H)
eq(trace(UU*Jop*UU.H*UU*a["post"]*UU.H),a["J"])
eq(trace((U*(a["rho"]-old0)*U.H)**2)/2,a["delta2"])
# On the complete matched fiber, conjugate signs have equal distance,
# and positive effect expectation is affine in the signed imaginary parameter.
# Explicit real active output check already above, so this demonstrates
# nonlinearity of a distance as an expectation, without new supplied reader.
alpha=S.symbols("alpha",real=True)
rho_line=B0+S.Matrix([[0,I*alpha],[-I*alpha,0]])
eq((rho_line-B0)**2,S.eye(2)*alpha**2)
effect=S.Matrix([[S.symbols("e"),S.symbols("h")+I*S.symbols("k")],
                 [S.symbols("h")-I*S.symbols("k"),S.symbols("f")]])
eq(trace(effect*rho_line)+trace(effect*rho_line.subs(alpha,-alpha)),2*trace(effect*B0))
print(json.dumps({"cases":out,"prior_change":{"D":str(changed_prior["D"]),"J":str(changed_prior["J"])},
    "strength_removal":{"D":str(changed["D"]),"J":str(changed["J"]),"eta":"8/11"},
    "relative_effect_ratio":"1 +/- 2*s/sqrt(15), s=3*a/(1+3*a)",
    "method":"direct exact tensor matrices plus nonorthogonal inverse and 2x2 determinant; no RNG",
    "sympy":S.__version__},sort_keys=True,indent=2))
