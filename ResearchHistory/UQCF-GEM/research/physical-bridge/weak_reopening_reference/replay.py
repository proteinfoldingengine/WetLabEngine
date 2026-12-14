"""Conditional algebraic reconstruction of archived stopped and weak writers.
Python 3 + numpy. No unchanged runtime import or derived invocation.
"""
import numpy as np
from collections import Counter
from math import sqrt
I=np.eye(3,dtype=complex); z,x,u=I
P=lambda v: np.outer(v,v.conj()); dag=lambda a:a.conj().T
p0,p1,p2=[I-P(v/np.linalg.norm(v)) for v in (z,z+x,z+x+u)]
K=[I-p0,(I-p1)@p0,(I-p2)@p1@p0,(I-p0)@p2@p1@p0,p0@p2@p1@p0]
act=lambda a,r:a@r@dag(a)
counts=Counter(); maxerr=0.
def ck(label,a,b):
    global maxerr
    err=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    assert err<2e-12,(label,err,a,b)
    maxerr=max(maxerr,err);counts[label]+=1

def td(a):return np.linalg.svd(a,compute_uv=False).sum()/2
ck('stopped completeness',sum(dag(k)@k for k in K),I)
# Exact source marginal after archived raw->unread->idle->surviving stop.
# Raw x,u pointer sectors have weights 9/14 and 5/14. Idle sends n2=(z+x+u)/sqrt(3) to (z+sqrt(2)x)/sqrt(3).
old=(9/14)*P((z+sqrt(2)*x)/sqrt(3))+(5/14)*P(z)
r=sum(act(K[j],old) for j in (0,1,3,4));r0=np.diag(np.diag(r))
ck('source trace',np.trace(r),1);ck('source zx',r[0,1],3/28)
W=np.vstack(K);g=-3/56
# First guard, unnormalized. No selected outcome in the probability accounting.
G=np.array([[np.trace(K[i]@r@dag(K[j])) for j in (0,3)] for i in (0,3)])
G0=np.diag(np.diag(G))
ck('source guard',G,np.array([[44,-3],[-3,3]])/56)
ck('guard dephase',np.array([[np.trace(K[i]@r0@dag(K[j])) for j in (0,3)] for i in (0,3)]),G0)
# Stock 9-slot weak writer, pinned paired.py, at eta=1/2 and controls.
F=[I/sqrt(3),np.diag([1,-1,0])/sqrt(2),np.diag([1,1,-2])/sqrt(6)]
for i,j in ((0,1),(0,2),(1,2)):
    H=np.outer(I[i],I[j]);F.extend([(H+dag(H))/sqrt(2),1j*(H-dag(H))/sqrt(2)])
F=np.array(F)
def writer(eta):
    kap=(sqrt(1+2*eta)-sqrt(1-eta))**2/12
    return np.array([sqrt(3*(1-3*kap)+kap)*F[0],*[sqrt(kap)*f for f in F[1:]]]),kap
# Full joint isometry: R1, E, R2, C; includes all 5 first & second outcomes.
# On the reached source first tag2 is zero. Treat all second outcomes including hit.
def seq(M):return np.vstack([K[j]@m@K[i] for i in range(5) for m in M for j in range(5)])
def record_guard(J,n):
    # select R1,R2 in {0,3}, trace C; reorder (R1,R2,E).
    T=J.reshape(5,n,5,3,5,n,5,3)
    A=np.einsum('aejcbfkc->aejbfk',T)
    ids=[(i*n+e)*5+j for i in (0,3) for j in (0,3) for e in range(n)]
    return A.reshape(25*n,25*n)[np.ix_(ids,ids)]
# simpler direct extraction of guard blocks with same carrier trace
# full symmetric/antisymmetric comparison of both record tags
v=np.array([0,1,-1,0],complex)/sqrt(2); a=P(v); sy=np.eye(4)-a

def contracted(R,E,n):
    return np.einsum('ij,jaib->ab',E,R.reshape(4,n,4,n))

def twirled(R,n):
    return np.kron(sy/3,contracted(R,sy,n))+np.kron(a,contracted(R,a,n))

for eta in [0,.1,.25,.5,.75,1.]:
    M,k=writer(eta);n=len(M);V=np.vstack(M)
    ck('weak completeness',dag(V)@V,I)
    out=sum(act(m,P(z)) for m in M)
    ck('weak unread',out,(1-3*k)*P(z)+k*I)
    ck('reopen',1-out[0,0],2*k)
    ck('native next K2',np.trace(act(K[2],out)),k/3)
    wz=np.array([(m@z)[0] for m in M]);wx=np.array([(m@z)[1] for m in M]);wu=np.array([(m@z)[2] for m in M]);w3=-wx/2-wu/3
    ck('orthogonal weak vectors',np.vdot(wz,w3),0)
    ck('w0 squared',np.vdot(wz,wz),1-2*k)
    ck('w3 squared',np.vdot(w3,w3),13*k/36)
    # D on common U(2) twirl of the two guard records, with weak record retained.
    S=seq(M);ck('two writes complete',dag(S)@S,I)
    R=record_guard(act(S,r-r0),n)
    X=g*np.outer(w3,wz.conj()); Y=(X+dag(X))/2
    ck('antisymmetric block',contracted(R,a,n),-Y)
    ck('symmetric block',contracted(R,sy,n),Y)
    ck('no weak record antisymmetric contrast',np.trace(Y),0)
    ck('native basis weak record blind',np.diag(Y),0)
    D=abs(g)*sqrt((1-2*k)*13*k/36)
    ck('common-frame trace distance',td(twirled(R,n)),D)
    # If guard record is resolved before contact, delta vanishes identically.
    for ki in K:ck('first resolved branch blind',act(ki,r-r0),0)
    # Equal full resolved stopped words (whether intermediate weak result retained or not).
    for m in M:
        for ki in K:
            for kj in K:ck('resolved words blind',act(kj@m@ki,r-r0),0)
    # arbitrary common U(2) rotation on guard records preserves binary effects.
    if eta==.5:
        rng=np.random.default_rng(20261214)
        for _ in range(20):
            U=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0];U2=np.kron(U,U)
            ck('common guard frame',act(U2,a),a)
        print('eta',eta,'kappa',k,'reopen',float((1-out[0,0]).real),'next K2',float(np.trace(act(K[2],out)).real))
        print('guard-block common-frame distance',D,'single antisymmetric plus optimized weak effect contrast',D/2)
        print('weak record discarded contrast',float(np.trace(Y).real))
# Strict event-selective quietness obstruction. On the first guard output,
# C=z in both arms. The same O-free guard density has the same full support.
# Relative PSD domination bounds any event on the guard and independent ancilla.
e=np.diag(1/np.sqrt(np.diag(G0).real));rel=e@G@e
c=3/sqrt(44*3)
ck('relative eigenvalues',np.linalg.eigvalsh(rel),[1-c,1+c])
rng=np.random.default_rng(42)
for _ in range(100):
    A=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));F0=A@dag(A);F0/=np.linalg.eigvalsh(F0)[-1]
    q=np.trace(F0@G0).real;p=np.trace(F0@G).real
    assert (1-c)*q-2e-12<=p<=(1+c)*q+2e-12
    counts['relative probability bound']+=1
print('event probability multiplier',1-c,1+c)
print('checks',sum(counts.values()),'max residual',maxerr)
print(dict(counts))
