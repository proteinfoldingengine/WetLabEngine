"""Orthogonalization of the actual pre-transport carrier records.
Run OPENBLAS_NUM_THREADS=1 python replay.py in this directory.
Uses the original event projector function, unchanged and hash checked.
"""
import hashlib
from pathlib import Path
import sys
from itertools import permutations
import numpy as np
from math import sqrt

source=Path(__file__).resolve().parents[1]/"defect_custody_transport"/"predictive_consumer.py"
raw=source.read_bytes()
assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()=="9ecbd92ccde7c8e60b245d5939551ed02e384ae0"
sys.path.insert(0,str(source.parent))
from predictive_consumer import active_event_projectors

I=np.eye(3,dtype=complex)
d,i,j=I
q=(d+i)/sqrt(2); n=(d+i+j)/sqrt(3)
P=lambda a:np.outer(a,a.conj())
dag=lambda a:a.conj().T
k=np.kron
p0,p1,p2=active_event_projectors()
s=1/sqrt(3); eta=1-s
checks=0; err=0.
def ck(a,b):
    global checks,err
    e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    assert e<1e-11,e
    checks+=1;err=max(err,e)
def td(a,b):return np.abs(np.linalg.eigvalsh(a-b)).sum()/2
def prob(a):return np.vdot(a,a).real
def tr(a):return np.trace(a).real
def norm(a):return a/sqrt(prob(a))
def apply(A,rho):return A@rho@dag(A)
def lift(A):return k(I,A)
def marginal_C(rho):return np.einsum("aiaj->ij",rho.reshape(3,3,3,3))
for op,v in ((p0,d),(p1,q),(p2,n)):
    ck(op,I-P(v))

# Reconstruct source loss-row encoding BEFORE transport, using unchanged helpers.
logical=I[:,1:]
rays=np.array([q,n,d])
losses=np.stack([(I-p1)@logical,(I-p2)@p1@logical,(I-p0)@p2@p1@logical])
rows=np.einsum("ki,kij->kj",rays.conj(),losses)
h=dag(rows)@rows
e,v=np.linalg.eigh(h)
encoding=rows@((v/np.sqrt(e))@dag(v))
blocks=np.einsum("ki,kj->kij",rays,encoding).reshape(9,2)
ck(dag(blocks)@blocks,np.eye(2))
V=np.column_stack([k(i,n),k(j,d)])
L=np.array([[9,-sqrt(12)],[-sqrt(12),5]])/14
pre=apply(k(p0,I),blocks@dag(blocks)/2)
ck(tr(pre),7/11)
rho=pre/tr(pre)
ck(rho,apply(V,L))
# Focused weak branch of source; token common, omitted here.
K=(I+P(q))/sqrt(2)
a=norm(K@i); b=j
Vw=np.column_stack([k(a,n),k(b,d)])
Lw=np.array([[9/11,-sqrt(24/605)],[-sqrt(24/605),2/11]])
weak=apply(k(K,I),rho)
ck(tr(weak),55/56)
weak/=tr(weak)
ck(weak,apply(Vw,Lw))
ck(dag(Vw)@Vw,np.eye(2))

# Original event projector P1: both columns survive and become orthogonal.
ck(p1@n,j/sqrt(3));ck(p1@d,(d-i)/2)
ck(np.vdot(p1@n,p1@d),0)
ck(prob(p1@n),1/3);ck(prob(p1@d),1/2)
ck(prob((I-p1)@n)*prob((I-p1)@d),s*s)
ck(tr(apply(lift(p1),rho)),11/28)
ck(tr(apply(lift(p1),weak)),4/11)
# The other two native projectors do not preserve both alternatives.
ck(prob(p0@d),0);ck(prob(p2@n),0)
# A composite chart-labelled reference, with success probability recorded.
A=p0@p1
ck(A@n,j/sqrt(3));ck(A@d,-i/2)
ck(tr(apply(lift(A),rho)),17/56)
ck(tr(apply(lift(A),weak)),7/22)
S=P(d)+np.outer(i,j.conj())+np.outer(j,i.conj())
ck(S@S,I);ck(S@n,n);ck(S@d,d)
ck(apply(lift(S),rho),rho);ck(apply(lift(S),weak),weak)
ck(prob(P((i-j)/sqrt(2))@q),1/4)
tau=apply(lift(A),weak);tau/=tr(tau)
tau_s=apply(lift(S),tau)
ck(td(tau,tau_s),1)
ck(td(tau,(tau+tau_s)/2),.5)

# Canonical symmetric filter built only from the two actual complementary
# projectors N0=P_d, N2=P_n. No P1 orientation.
E=(I-p0)+(I-p2)
Qplus=E@(E-(1-s)*I)/(2*s*(1+s))
ck(Qplus@Qplus,Qplus);ck(Qplus,P(norm(n+d)))
r=sqrt((1-s)/(1+s))
F=I-(1-r)*Qplus
J=sqrt(1-r*r)*Qplus
ck(dag(F)@F+dag(J)@J,I)
ck(prob(F@n),eta);ck(prob(F@d),eta)
ck(np.vdot(F@n,F@d),0)
ck(np.vdot(J@n,J@d),s)
ck(prob(J@n),s);ck(prob(J@d),s)
ck(S@F,F@S)
# Coherent success flag: probability independent of arbitrary code state,
# normalized output an exact isometry preserving the full coefficient matrix.
for B,C in [(V,L),(Vw,Lw)]:
    W=lift(F)@B/sqrt(eta)
    ck(dag(W)@W,np.eye(2))
    ck(dag(B)@lift(dag(F)@F)@B,eta*np.eye(2))
    ck(apply(lift(F),apply(B,C))/eta,apply(W,C))
    ck(dag(W)@apply(lift(F),apply(B,C))@W/eta,C)
    # Failure branch carries indistinguishable local rays but retains the code on B.
    ck(dag(B)@lift(dag(J)@J)@B,s*np.eye(2))
    # Retain rather than measure success/failure flag: global isometry.
    D=np.vstack([lift(F),lift(J)])
    ck(dag(D)@D,np.eye(9))
    ck(td(apply(D,apply(B,C)),apply(D,apply(B,np.eye(2)/2))),
       td(apply(B,C),apply(B,np.eye(2)/2)))
    ck(np.linalg.eigvalsh(dag(W)@W),[1,1])
# Inherited projections only: any nonempty single-outcome word begins with
# P0 or P2 which kills a ray, or N0 or N2 which coalesces both.
for X in (p0,p2,I-p0,I-p2):
    images=np.column_stack([X@n,X@d])
    assert np.linalg.matrix_rank(images,tol=1e-10)==1
    checks+=1
# All common coordinate permutations and general co-rotations of records
# AND apparatus recover the same identities. No fixed-apparatus all-ray claim.
rng=np.random.default_rng(20261214)
Us=[I[:,p] for p in permutations(range(3))]
Us += [np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0] for _ in range(24)]
for U in Us:
    nr,dr=U@n,U@d
    ps=[apply(U,X) for X in (p0,p1,p2)]
    Er=2*I-ps[0]-ps[2]
    Qr=Er@(Er-(1-s)*I)/(2*s*(1+s))
    Fr=I-(1-r)*Qr
    ck(Fr,apply(U,F))
    ck(np.vdot(Fr@nr,Fr@dr),0)
    ck([prob(Fr@nr),prob(Fr@dr)],[eta,eta])
    ck([prob(ps[1]@nr),prob(ps[1]@dr)],[1/3,1/2])
    ck(np.vdot(ps[1]@nr,ps[1]@dr),0)
    ck(ps[0]@ps[1]@nr,U@j/sqrt(3))
    ck(ps[0]@ps[1]@dr,-U@i/2)
print("source raw success",tr(pre),"source weak density",55/56)
print("native P1 success: n,d",1/3,1/2,"raw",11/28,"focused",4/11)
print("native projector word P0P1 raw",17/56,"focused",7/22)
print("symmetric reference filter success",eta,"failure",s)
print("chart swap target distance",td(tau,tau_s),"invariant target error bound",.5)
print("checks",checks,"max residual",err)
