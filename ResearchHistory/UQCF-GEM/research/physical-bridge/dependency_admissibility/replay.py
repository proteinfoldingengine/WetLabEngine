"""Native downstream eligibility and the record-preserving interaction algebra.

Run OPENBLAS_NUM_THREADS=1 python replay.py here. Prior native filter is
hash-pinned and replayed unchanged. No new native invocation asserted.
"""
from pathlib import Path
import contextlib,io,hashlib,runpy
from math import sqrt
import numpy as np
import sympy as sy

root=Path(__file__).resolve().parents[1]
prior=root/"native_reference_filter"/"replay.py"
b=prior.read_bytes()
assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="424fc2d67853207e9ec6e524d0063374983acd14"
with contextlib.redirect_stdout(io.StringIO()):
    x=runpy.run_path(str(prior))
base=x["base"]
I,d,n=x["I"],x["d"],x["n"]
V,Vw,L,Lw=[x[k] for k in ("V","Vw","L","Lw")]
K,F,D,h,eta,s=[x[k] for k in ("K","F","D","h","eta","s")]
p0,p1,p2=x["p0"],base["p1"],x["p2"]
k=np.kron; dg=lambda M:M.conj().T
P=lambda v:np.outer(v,v.conj())
tr=lambda M:np.trace(M).real
rank=lambda M:int(np.linalg.matrix_rank(M,tol=1e-10))
def td(a,b):return np.abs(np.linalg.eigvalsh(a-b)).sum()/2
checks=0; residual=0.
def ck(a,b):
    global checks,residual
    r=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    assert r<1e-11,r
    checks+=1;residual=max(residual,r)
def sx(a,b):
    global checks
    assert sy.simplify(a-b)==0
    checks+=1

# Derive exact positive formerly forbidden branch probabilities after successful K.
a=(sy.sqrt(33)-1)/8
b=sy.sqrt(2*(1-a)/(a+2))
p=(9-sy.sqrt(33))/12
new_d0=a*a*(1-b)**2*sy.Rational(2,9)/p
new_n2=(1-a)/3
cd=float(new_d0);cn=float(new_n2)
cn_r=1-cn;cd_r=1-cd
# Actual fully sharp uses of unchanged stock face-path helper.
events={}
for j,Pj in enumerate((p0,p1,p2)):
    A,B=x["minimal_face_path"](Pj,1)
    ck(A,Pj);ck(B,I-Pj)
    events["P"+str(j)]=A
    events["N"+str(j)]=B
for label,C,rate in (("before",I,1),("two_face",K,h),("optimal",F,eta)):
    for V0,C0 in ((V,L),(Vw,Lw)):
        W=k(I,C)@V0/sqrt(rate)
        ck(dg(W)@W,np.eye(2))
        full=0
        results=[]
        for j,A in events.items():
            M=k(I,A)@W
            E=dg(M)@M
            ck(E,np.diag(np.diag(E)))
            vals=np.linalg.eigvalsh(E)
            q=max(0.,float(vals[0]))
            if rank(M)==2:
                full+=1
                # Mathematical optimum common-success left inverse, not a
                # native recovery invocation. Acts on arbitrary encoded qubit.
                R=sqrt(q)*np.linalg.pinv(M)
                ck(R@M,sqrt(q)*np.eye(2))
                ck(np.linalg.svd(R,compute_uv=False)[0],1)
                for Gamma in (C0,np.diag(np.diag(C0)),np.array([[.5,.5j],[-.5j,.5]])):
                    ck(R@M@Gamma@dg(M)@dg(R),q*Gamma)
                # External reference EPR state preserved on recovery branch.
                bell=np.array([1,0,0,1])/sqrt(2)
                ck(k(R@M,np.eye(2))@bell,sqrt(q)*bell)
            else:
                ck(q,0)
            results.append((j,rank(M),np.diag(E).real.tolist(),q))
        ck(full,4 if label=="before" else 6)
        if V0 is V:
            print(label,results)
        if label=="two_face":
            ck(dg(k(I,p0)@W)@(k(I,p0)@W),np.diag([cd_r,cd]))
            ck(dg(k(I,p2)@W)@(k(I,p2)@W),np.diag([cn,cn_r]))
        # Marginal support on C is unchanged, even though the joint code
        # has different outcome ranks. Compare with logical dephasing.
        rho=W@C0@dg(W)
        delta=W@np.diag(np.diag(C0))@dg(W)
        red=lambda R:np.einsum("aiaj->ij",R.reshape(3,3,3,3))
        ck(red(rho),red(delta));ck(rank(red(rho)),2)
        Eplane=np.column_stack([d,(n-s*d)/sqrt(1-s*s)])
        Q=Eplane@dg(Eplane)
        ck(Q@red(rho)@Q,red(rho))
        # Any fixed C-only PSD effect killing the plane has zero probability.
        ck(tr((I-Q)@red(rho)),0)
        assert min(np.linalg.eigvalsh(dg(Eplane)@red(rho)@Eplane))>1e-10
        checks+=1
# Fixed-interface control algebra: [H,P_c]=0 for both rays.
pauli=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])]
Eplane=np.column_stack([d,(n-s*d)/sqrt(1-s*s)])
def comm_dim(u,v):
    cov=[P(dg(Eplane)@u),P(dg(Eplane)@v)]
    columns=[]
    for H in pauli:
        z=np.concatenate([(H@Q-Q@H).reshape(-1) for Q in cov])
        columns.append(np.r_[z.real,z.imag])
    return 4-rank(np.column_stack(columns))
ck(comm_dim(n,d),1)
x_n=K@n/sqrt(h);x_d=K@d/sqrt(h)
ck(comm_dim(x_n,x_d),2);ck(np.vdot(x_n,x_d),0)
# Same conclusion for optimum F and common rotations of the carrier/apparatus.
ck(comm_dim(F@n/sqrt(eta),F@d/sqrt(eta)),2)
# Derived C-only nondemolition read using generic native face helper:
# Q_n is NEW, determined by output rays, not present at old caller.
Qn=P(x_n); Qd=P(x_d)
M0,M1=x["minimal_face_path"](Qn,1)
ck(M0@x_n,x_n);ck(M0@x_d,np.zeros(3))
ck(M1@x_n,np.zeros(3));ck(M1@x_d,x_d)
# Explicit arbitrary receiver example, new controller (not source gate):
# identity for n; flip for d, exact carrier unchanged.
IR=np.eye(2);X=np.array([[0,1],[1,0]])
U=k(I-Qd,IR)+k(Qd,X)
ck(dg(U)@U,np.eye(6))
for psi in (np.array([1,0]),np.array([0,1]),np.array([1,1j])/sqrt(2)):
    ck(U@k(x_n,psi),k(x_n,psi))
    ck(U@k(x_d,psi),k(x_d,X@psi))
# Same physical reader/interaction before transformation cannot implement
# the exact target. Input overlap implies receiver exact orthogonal
# targets from the same probe are forbidden by contractivity.
probe=np.array([1,0])
u0=k(n,probe);u1=k(d,probe)
ck(td(P(u0),P(u1)),sqrt(1-s*s))
ck(td(P(probe),P(X@probe)),1)
# Dilation and discarded flags: global input overlap conserved; first
# failure ray common; each C-only unread state positive on the same plane.
ck(np.vdot(D@n,D@d),s)
Jd=x["Jd"]
ck(rank(np.column_stack([Jd@n,Jd@d])),1)
assert np.linalg.norm(Jd@n)>0 and np.linalg.norm(Jd@d)>0
checks+=1
unread=[]
for v in (n,d):
    Y=(D@v).reshape(3,3).T
    rho=Y@dg(Y);unread.append(rho)
    ck(rank(rho),2);ck(tr(rho),1)
    ck((I-Eplane@dg(Eplane))@rho,np.zeros((3,3)))
ck(rank(np.column_stack(unread)),2)
assert td(unread[0],unread[1])<1-1e-10
checks+=1
# Rotation controls: mutual overlap and pre-control commutant invariant.
for Uc in base["Us"]:
    ck(np.vdot(Uc@n,Uc@d),s)
    ck(np.vdot(Uc@x_n,Uc@x_d),0)
    W=k(I,Uc)@V
    W2=k(I,Uc@K)@V/sqrt(h)
    for op,before_rank in ((p0,1),(p2,1)):
        op2=Uc@op@dg(Uc)
        ck(rank(k(I,op2)@W),before_rank)
        ck(rank(k(I,op2)@W2),2)
print("inherited checks",base["checks"]+x["checks"])
print("new previously impossible P0|d and P2|n",cd,cn)
print("joint success K, event, optimum common recovery",h*cd,h*cn)
print("unread C trace distance",td(unread[0],unread[1]))
print("new checks",checks,"max residual",residual)
