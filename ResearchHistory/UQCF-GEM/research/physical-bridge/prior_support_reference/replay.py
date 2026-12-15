"""Conditional support-reference benchmark for the pinned weak ray rule."""
import numpy as np
from itertools import permutations
from collections import Counter
I=np.eye(3,dtype=complex); z,x,u=I
P=lambda v:np.outer(v,v.conj())
D=lambda a:a.conj().T
norm=lambda v:v/np.linalg.norm(v)
K=lambda q:(I+P(q))/np.sqrt(2)
F=np.zeros(27,complex)
for perm in permutations(range(3)):
    inv=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
    F[np.ravel_multi_index(perm,(3,3,3))]=(-1)**inv/np.sqrt(6)
A=P(F); counts=Counter(); err=0.
def ck(key,a,b):
    global err
    d=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    assert d<1e-10,(key,d);err=max(err,d);counts[key]+=1
rng=np.random.default_rng(20261214)
def trace(a):return np.trace(a).real
# Two reference copies + posterior; unnormalized outcome includes native density.
for _ in range(80):
    U=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
    a,b,n=U.T; S=P(a)+P(b); lam=rng.uniform(.01,.99)
    rho=lam*P(a)+(1-lam)*P(b)
    for q in (norm(rng.normal(size=3)+1j*rng.normal(size=3)),norm(a+b),n):
        k=K(q); tau=k@rho@k
        p=trace(A@np.kron(np.kron(rho,rho),tau)); t=trace(S@P(q)); d=trace(tau)
        ck('exact witness',p,lam*(1-lam)*trace(P(n)@tau)/3)
        ck('opening probability',trace(P(n)@tau),.5*(1-t)*trace(rho@P(q)))
        ck('quiet or active',p,0 if t<1e-12 or t>1-1e-12 else lam*(1-lam)*(1-t)*trace(rho@P(q))/6)
        # More general correlated prior record on S tensor S, not independent copies.
        v=norm(rng.normal(size=4)+1j*rng.normal(size=4)); basis=np.kron(U[:,:2],U[:,:2]); R=P(basis@v)
        antis=norm(np.kron(a,b)-np.kron(b,a)); w=trace(P(antis)@R)
        ck('correlated prior product with posterior',trace(A@np.kron(R,tau)),w*trace(P(n)@tau)/3)
        ck('density positive',min(np.linalg.eigvalsh(tau)),min(np.linalg.eigvalsh(tau).clip(0)))
    # Compression identity holds for arbitrary three-register correlations.
    C=np.kron(np.kron(S,S),I); antis=norm(np.kron(a,b)-np.kron(b,a))
    ck('correlated compression',C@A@C,np.kron(P(antis),P(n))/3)
    ck('common frame invariance',np.kron(np.kron(U,U),U)@A@D(np.kron(np.kron(U,U),U)),A)
# One prior copy, even with fixed q known: quiet support products span all C^3 tensor C^3.
q=z
planes=[np.column_stack([z,x]),np.column_stack([z,u]),np.column_stack([z,norm(x+u)]),np.column_stack([z,norm(x+1j*u)]),np.column_stack([x,u])]
cols=np.column_stack([np.kron(a,b) for S in planes for a in S.T for b in S.T]);ck('one-copy quiet span',np.linalg.matrix_rank(cols,tol=1e-10),9)
# Explicit full rank quiet mixture: positive effect zero on all implies zero operator.
quiet=sum(np.kron(S@D(S)/2,K(q)@(S@D(S)/2)@K(q)) for S in planes)
assert np.linalg.eigvalsh(quiet).min()>1e-3
# Actual archived focused input and density (source paired.py).
rho=np.array([[0,0,0],[0,9/14,-np.sqrt(12)/14],[0,-np.sqrt(12)/14,5/14]],complex)
q=norm(z+x);tau=K(q)@rho@K(q);d=trace(tau);S=P(x)+P(u)
det=np.linalg.det(rho[1:,1:]).real;outside=trace(P(z)@tau);prob=trace(A@np.kron(np.kron(rho,rho),tau))
ck('focus density',d,55/56);ck('focus determinant',det,33/196);ck('focus outside',outside,9/112);ck('focus witness',prob/d,99/21560)
# Pure antisymmetric prior reference for known support: same fixed comparison.
w=norm(np.kron(x,u)-np.kron(u,x));p=trace(A@np.kron(P(w),tau))/d;ck('pure wedge focus',p,3/110)
# Product of identical pure references has no antisymmetric weight.
ck('identical pure refs quiet',trace(A@np.kron(P(np.kron(x,x)),tau)),0)
print('checks',sum(counts.values()),'max residual',err)
print(dict(counts));print('focused density',d,'conditional outside',outside/d,'conditional two-copy witness',prob/d,'pure wedge conditional witness',p)
print('one-copy quiet minimum eigenvalue',np.linalg.eigvalsh(quiet).min())
