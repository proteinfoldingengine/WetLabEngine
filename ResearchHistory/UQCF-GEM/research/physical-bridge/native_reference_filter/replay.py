"""Native two-face reference filter and a coherence-activation test.
Run OPENBLAS_NUM_THREADS=1 python replay.py from this directory.
Original helper and previous replay are hash-pinned; original source rebuilt.
"""
import hashlib, runpy, contextlib, io
from pathlib import Path
import sys
from math import sqrt, acos, pi
import numpy as np
import sympy as sy

root=Path(__file__).resolve().parents[1]
def pin(path,sha):
    b=path.read_bytes()
    assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==sha
prior=root/"relational_reference_filter"/"replay.py"
pin(prior,"e550fe419a50340cf0931fc275f36e9d8b9136f6")
with contextlib.redirect_stdout(io.StringIO()):
    base=runpy.run_path(str(prior))
source=Path(__file__).resolve().parent/"stock"/"atomic_actualization.py"
pin(source,"3861dcad6b21d5f29a2888603fa94bb32e6d3c2c")
sys.path.insert(0,str(source.parent))
from atomic_actualization import minimal_face_path
I=base["I"]; d,i,j=base["d"],base["i"],base["j"]; n=base["n"]
p0,p2=base["p0"],base["p2"]; V,Vw=base["V"],base["Vw"]
L,Lw=base["L"],base["Lw"]; F=base["F"]; Qplus=base["Qplus"]
s=1/sqrt(3); eta=1-s; r=sqrt((1-s)/(1+s))
P=lambda x:np.outer(x,x.conj())
dg=lambda X:X.conj().T
k=np.kron
tr=lambda X:np.trace(X).real
prob=lambda x:np.vdot(x,x).real
apply=lambda A,X:A@X@dg(A)
checks=0; err=0.
def ck(a,b):
    global checks,err
    e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    assert e<1e-11,e
    checks+=1;err=max(err,e)
def sx(a,b):
    global checks
    assert sy.simplify(a-b)==0,(a,b)
    checks+=1
# Exact symbolic algebra: two positive, nonprojective survival factors.
S=1/sy.sqrt(3); T=1-S*S
A=(sy.sqrt(33)-1)/8; B2=2*(1-A)/(A+2); H=(9-sy.sqrt(33))/12
den=A*S*S+T
sx(1-B2,A/den)
sx(A*A,(1-A)*den)
sx(A*A*T/den,H)
sx(T*(1-A),H)
a=float(A); b=sqrt(float(B2)); h=float(H)
Ad,Jd=minimal_face_path(p0,1-a)
An,Jn=minimal_face_path(p2,1-b)
K=An@Ad
ck(Ad,I-(1-a)*P(d));ck(An,I-(1-b)*P(n))
ck(dg(Ad)@Ad+dg(Jd)@Jd,I)
ck(dg(An)@An+dg(Jn)@Jn,I)
ck(np.vdot(K@n,K@d),0)
ck([prob(K@n),prob(K@d)],[h,h])
# Exact original optimal filter can call the generic helper if a NEW Q+ is supplied.
Fnew,Jnew=minimal_face_path(I-Qplus,1-r)
ck(Fnew,F);ck(dg(Fnew)@Fnew+dg(Jnew)@Jnew,I)
# Check relation to canonical F on the span (not the full qutrit).
Espan=np.column_stack([d,(n-s*d)/sqrt(1-s*s)])
ck(dg(Espan)@dg(K)@K@Espan,(h/eta)*dg(Espan)@dg(F)@F@Espan)
# Coherent three-outcome dilation, no information loss when flag retained.
D=np.vstack([Jd,Jn@Ad,K])
ck(dg(D)@D,I)
# One face on either input ray cannot orthogonalize both nonzero success states.
for p in (p0,p2):
    for lam in (.01,.2,.5,.9,1):
        op,_=minimal_face_path(p,1-lam)
        ck(np.vdot(op@n,op@d),lam*lam*s)
# Dephase only the logical record labels, NOT the internal n and d rays.
# Compute sharp activation bounds on both actual reached coefficient matrices.
t=2/sqrt(15)
sx((sy.sqrt(12)/14)**2/(sy.Rational(9,14)*sy.Rational(5,14)),sy.Rational(4,15))
sx(sy.Rational(24,605)/(sy.Rational(9,11)*sy.Rational(2,11)),sy.Rational(4,15))
for V0,L0 in ((V,L),(Vw,Lw)):
    Delta=np.diag(np.diag(L0))
    rho=apply(V0,L0); diag=apply(V0,Delta)
    red=lambda x: np.einsum("aiaj->ij",x.reshape(3,3,3,3))
    ck(red(rho),red(diag))
    for C in (L0,Delta):
        for op,p in ((K,h),(F,eta)):
            joint=k(I,op); W=joint@V0/sqrt(p)
            ck(dg(W)@W,np.eye(2))
            ck(dg(V0)@dg(joint)@joint@V0,p*np.eye(2))
            out=apply(joint,apply(V0,C))
            ck(tr(out),p)
            ck(dg(W)@out@W/p,C)
    # Compare retained flag dilation for coherence and no coherence.
    # Both traces and joint Hilbert--Schmidt inner products are preserved.
    DD=k(I,D)
    ck(dg(DD)@DD,np.eye(9))
    ck(np.linalg.norm(apply(DD,rho)-apply(DD,diag)),
       np.linalg.norm(rho-diag))
    inv=np.diag(1/np.sqrt(np.diag(Delta).real))
    X=inv@L0@inv
    ck(np.linalg.eigvalsh(X),[1-t,1+t])
    vals,vecs=np.linalg.eigh(X)
    for ii in range(2):
        z=inv@vecs[:,ii];z/=np.linalg.norm(z)
        E=P(z)
        ck(tr(E@L0)/tr(E@Delta),vals[ii])
    rng=np.random.default_rng(391)
    for _ in range(48):
        Z=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        E=Z@dg(Z); E/=np.linalg.eigvalsh(E).max()
        c=tr(E@L0); q=tr(E@Delta)
        assert (1-t)*q-1e-12<=c<=(1+t)*q+1e-12
        checks+=1
# Whole chart, operands AND apparatus rotated together: no new orientation.
for U in base["Us"]:
    p0u=apply(U,p0);p2u=apply(U,p2)
    D1,J1=minimal_face_path(p0u,1-a)
    D2,J2=minimal_face_path(p2u,1-b)
    K2=D2@D1
    ck(K2,apply(U,K))
    ck(np.vdot(K2@U@n,K2@U@d),0)
    ck([prob(K2@U@n),prob(K2@U@d)],[h,h])
    ck(dg(D1)@dg(D2)@D2@D1+dg(D1)@dg(J2)@J2@D1+dg(J1)@J1,I)
# Optimal equal-success orthogonalization must preserve norm of n-d.
minus=(n-d)/sqrt(2*(1-s))
ck(prob(minus),1)
ck(prob(F@minus),1)
ck(prob(K@minus),h/eta)
for op in (Ad,An):
    assert prob(op@minus)<1-1e-7; checks+=1
# Optional unitary full-sign reflections of the two record rays. Algebraic
# obstruction (proved in note): bisector not in their finite projective orbit.
theta=acos(s)
R0=I-2*P(d);R2=I-2*P(n)
ck(dg(R0)@R0,I);ck(dg(R2)@R2,I)
ck(2*np.cos(2*theta),-2/3)
print("inherited base checks",base["checks"])
print("a,b",a,b,"two-face equal success",h)
print("optimal symmetric",eta,"two-face relative efficiency",h/eta)
print("coherence ratio",t,"coherence-only lower false flag at optimal target",eta/(1+t))
print("additional checks",checks,"max residual",err)
