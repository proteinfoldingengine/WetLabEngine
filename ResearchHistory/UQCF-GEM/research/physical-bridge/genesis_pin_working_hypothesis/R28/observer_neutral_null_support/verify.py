"""NNSC, scope reserved #284 comment 8154543842. Diagnostic only."""
from fractions import Fraction as F
import numpy as np
from hashlib import sha256

def proj(x):
    return np.outer(x,x.conj())

def dist(a,b):
    return np.abs(np.linalg.eigvalsh(a-b)).sum()/2

def root(a):
    w,u=np.linalg.eigh(a)
    assert w.min()>-1e-10 and w.max()<1+1e-10
    return (u*np.sqrt(np.maximum(w,0)))@u.conj().T

def flagged(a,b,e):
    return sum(dist(k@a@k,k@b@k) for k in (root(e),root(np.eye(5)-e)))

def check(a,b):
    assert np.allclose(a,b,atol=1e-9,rtol=0),(a,b)

I=np.eye(5,dtype=complex)
r,h,j=I[:,0],I[:,3],I[:,4]
R=np.diag([1,1,1,0,0])
H=I-R
count=0
rows=[]
for t in [F(-3,4),F(-1,2),F(-1,4),F(1,4),F(1,2),F(3,4),F(1),F(2),F(3),F(-2),F(-3)]:
    x=(1-t*t)/(3*(1+t*t))
    y=2*t/(3*(1+t*t))
    assert x*x+y*y==F(1,9)
    for q in [F(1,3),F(3,8),F(2,5),F(1,2),F(3,5)]:
        s=(1-q)**2-(x-q)**2-y*y
        if s<=0: continue
        exact=2*q*s/(1-x*x-y*y)
        assert 0<exact<1
        qq=float(q); g=complex(float(x),float(y))
        b=np.sqrt(qq)*r+np.sqrt(1-qq)*h
        z=np.sqrt(qq)*r+(g-qq)/np.sqrt(1-qq)*h+np.sqrt(float(s)/(1-qq))*j
        B,Z=proj(b),proj(z)
        M=np.column_stack([b,z])
        P=M@np.linalg.inv(M.conj().T@M)@M.conj().T
        Q=I-P
        check(Q@Q,Q); check(Q@M,0); check(np.vdot(b,z),g)
        db=R@B@R+H@B@H; dz=R@Z@R+H@Z@H
        check(np.trace(Q@db),float(exact)); check(np.trace(Q@dz),float(exact))
        D=dist(B,Z); check(D,np.sqrt(1-abs(g)**2))
        # Q plus complement preserves complete coherent-pair contrast.
        check(flagged(B,Z,Q),D)
        # All scalar multiples of Q remain zero-false-positive and bounded.
        for f in [0,.25,.5,1]:
            check(np.trace(f*Q@db),f*float(exact))
            check(flagged(B,Z,f*Q),D)
        # General lossless neutral effect can have cross-support terms.
        v=Q@r; v=v/np.linalg.norm(v)
        E=.4*P+.6*Q+.1*(np.outer(b,v.conj())+np.outer(v,b.conj()))
        check(M.conj().T@E@M,.4*M.conj().T@M)
        check(flagged(B,Z,E),D)
        # Neutral non-scalar compression: equal Helstrom diagonals, nonzero off diagonal.
        w,U=np.linalg.eigh(B-Z); plus,minus=U[:,-1],U[:,0]
        E=.5*I+.2*(np.outer(plus,minus.conj())+np.outer(minus,plus.conj()))
        check(np.trace(E@(B-Z)),0)
        assert flagged(B,Z,E)<D-1e-8
        # Sector-scalar informative flag has strict cost.
        E=.8*R+.2*H
        check(np.trace(E@(B-Z)),0)
        assert flagged(B,Z,E)<D-1e-8
        # Sector-local null effect cannot detect the dephased alternatives.
        E=R-proj(r)
        check(np.trace(E@B),0);check(np.trace(E@Z),0)
        check(np.trace(E@db),0);check(np.trace(E@dz),0)
        # Swap target labels and conjugate the full representation.
        check(np.trace(Q.conj()@db.conj()),float(exact))
        check(flagged(Z,B,Q),D)
        rows.append(f"{q},{x},{y},{exact}")
        count+=1
assert count>0
print("NNSC diagnostic projected-pair contexts:",count)
print("All exact rational support probabilities and numerical matrix controls PASS")
print("Canonical rows SHA256:",sha256(("\n".join(rows)+"\n").encode()).hexdigest())
print("No physical dephasing, record invocation or historical event inferred.")
