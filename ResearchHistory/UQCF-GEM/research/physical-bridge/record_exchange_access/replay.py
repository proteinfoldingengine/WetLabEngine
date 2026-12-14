"""Reconstruct the pinned stopped writer and test target-free guarded exchange.
Python 3 + NumPy only. This is a conditional algebraic replay, not a stock caller.
"""
import numpy as np
from collections import Counter
from math import sqrt, pi

I=np.eye(3); z,x,u=I
P=lambda v: np.outer(v,v.conj())
dg=lambda a:a.conj().T
p0,p1,p2=[I-P(v/np.linalg.norm(v)) for v in (z,z+x,z+x+u)]
K=[I-p0,(I-p1)@p0,(I-p2)@p1@p0,(I-p0)@p2@p1@p0,p0@p2@p1@p0]
W=np.vstack([np.kron(I,k) for k in K]) # R,O,C
L=[np.kron(I,k) for k in K]
act=lambda U,r:U@r@dg(U)
old=lambda r:np.einsum('aiaj->ij',r.reshape(3,3,3,3))
pool=lambda r:np.einsum('aiaj->ij',r.reshape(5,9,5,9))
# Source raw / unread / idle / surviving read, from origin.py.
n2=(z+x+u)/sqrt(3); d=(x+u)/sqrt(2)
v=np.array([sqrt(3),sqrt(2),sqrt(6)])
B=np.vstack([np.zeros((3,3)),np.outer(n2,x),np.outer(z,u)])
raw=act(B,I-P(v)/11);raw/=np.trace(raw)
rot=P(z)+np.outer(x,d)+np.outer(u,(u-x)/sqrt(2))
pre0=act(np.kron(I,rot),7*raw/8+np.kron(I/24,old(raw)))
pre=sum(act(L[j],pre0) for j in (0,1,3,4))
# Same carrier dephasing applied even if old pointer is retained.
deph=lambda r:sum(act(np.kron(I,P(v)),r) for v in I)
# R guard tags 0,3; polar map Jz=tag0, Jx=-tag3. Outside guard S=I.
ix=lambda r,o,c:9*r+3*o+c
S=np.eye(45,dtype=complex)
for o in range(3):
    a,b=ix(0,o,1),ix(3,o,0)
    S[a,a]=S[b,b]=0;S[a,b]=S[b,a]=-1
E=np.eye(5)[[0,3]].T
# N sectors (record bit + carrier bit), O as spectator or jointly mixed.
sectors=[[ix(r,o,c) for r in (0,3) for o in range(3) for c in (0,1)
          if int(r==3)+c==n] for n in range(3)]
counts=Counter();maxerr=0.
def ck(name,a,b):
    global maxerr
    e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    assert e<1e-10,(name,e)
    maxerr=max(maxerr,e);counts[name]+=1

def td(a):return np.sum(np.abs(np.linalg.eigvalsh((a+dg(a))/2)))/2

def unitary(n,rng):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]

ck('isometry',dg(W)@W,np.eye(9));ck('swap involution',S@S,np.eye(45))
ck('reached x population before surviving read',old(pre0)[1,1],3/7)
ck('reached carrier coherence',old(pre)[0,1],3/28)
ck('reached plane',pre,np.kron(I,p0+P(z)-P(u))@pre@np.kron(I,p0+P(z)-P(u)))
# Guard coherence before dephasing, in native labels.
D=act(W,pre-deph(pre))
ck('guard entry',sum(D[ix(0,o,0),ix(3,o,0)] for o in range(3)),-3/56)
# Independent positive preparations with arbitrary old-pointer correlations, on z,x.
rng=np.random.default_rng(20261214)
Q=np.kron(I,np.eye(3)[:,:2]);samples=[pre]
for _ in range(32):
    a=rng.normal(size=(6,6))+1j*rng.normal(size=(6,6));r=a@dg(a);r/=np.trace(r);samples.append(act(Q,r))
for r in samples:
    delta=r-deph(r);J=act(W,delta)
    A=delta.reshape(3,3,3,3)[:,0,:,1]/2
    for k in L:ck('original fine leg blind',act(k,delta),np.zeros((9,9)))
    for t in np.linspace(0,2*pi,17):
        U=np.exp(-1j*t)*(np.cos(t)*np.eye(45)+1j*np.sin(t)*S)
        f=-1j*np.exp(1j*t)*np.sin(t)
        expected=np.kron(f*A,np.outer(z,x))+np.kron(dg(f*A),np.outer(x,z))
        out=pool(act(U,J))
        ck('exact exchange formula',out,expected)
        for k in L:ck('post-exchange fine leg blind',act(k,out),np.zeros((9,9)))
    # arbitrary number-preserving unitary within guard, even with O mixing.
    V=np.eye(45,dtype=complex)
    for ids in sectors:V[np.ix_(ids,ids)]=unitary(len(ids),rng)
    out=pool(act(V,J))
    for k in L:ck('number-preserving guard fine leg blind',act(k,out),np.zeros((9,9)))
    # Any full writer target that keeps each record tag with its specified unitary.
    # Test a broader random tag-unitary family; applies to the calibrated target.
    T=np.vstack([unitary(9,rng)@k for k in L])
    ck('tag-preserving target isometry',dg(T)@T,np.eye(9))
    ck('tag-preserving target pooled blind',pool(act(T,delta)),np.zeros((9,9)))
    ck('tag-preserving target global contrast retained',td(act(T,delta)),td(delta))
# Sharp attained guard transfer on the pooled reached preparation.
full=pool(act(S,D));reduced=old(full)
ck('full swap trace distance',td(reduced),3/56)
ck('direct P1 contrast',np.trace(p1@reduced),-3/56)
# Positive control: all of the original incoming phase contrast survives globally.
ck('global incoming distance',td(pre-deph(pre)),3/28)
print('checks',sum(counts.values()),'max residual',maxerr)
print(dict(counts))
print('full swap receiver contrast',td(reduced),'direct P1 probability contrast',np.trace(p1@reduced).real)
print('pooled original incoming contrast',td(old(pre-deph(pre))))
