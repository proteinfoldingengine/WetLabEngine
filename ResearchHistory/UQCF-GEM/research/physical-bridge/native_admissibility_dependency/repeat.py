"""Exploratory test of repeated unitary completion, no intermediate reset."""
import reversible as r
import numpy as np
from collections import Counter
from reversible import I,G,ready,ket,phase,root,err,lift,D,S,T
def count(s):
    rows=r.rows(s)
    n=0
    for i,row in enumerate(rows):
        for x in row[1:]:
            try: r.a.atomic((-1,0,0),rows,i,x)
            except ValueError as e:
                assert str(e)=='same union'
            else: n+=1
    return n
n=np.array([count(s) for s,e in D])
def law(y):
    return np.array([np.sum(abs(y[n==k])**2) for k in (0,2,4)])
A=ket((3,3),0)
B=sum(ket(s,0) for s in S if count(s)==2)/2
F=np.stack([A,B],axis=1)
M=lift(1/root,1/root)
Q=I-(ready-M)@(ready-M).T
assert err(Q@F-np.stack(phase,axis=1))<1e-12
P=(I+G[0])@(I+G[1])/4
rank=lambda z: np.linalg.matrix_rank(z,tol=1e-10)
L=P@(I-M@M.T)
assert err(L@L-L)<1e-12 and err(L-L.T)<1e-12
print('invariant dimension, remaining, projected ranks 0/2/4',rank(P),rank(L),[rank(L[n==k,:]) for k in (0,2,4)])
assert rank(L[n==0,:])==0
for sign in (1,-1):
    V=lift(1/root,sign/root)
    U=I-(ready-V)@(ready-V).T
    assert err(U@U@ready-ready)<1e-12
    print('matched repetition',sign,law(U@U@A))
for theta in (0,np.pi/4,np.pi/2):
    c,s=np.cos(theta),np.sin(theta)
    R=np.array([[c,-s],[s,c]])
    U=(I+F@(R-np.eye(2))@F.T)@Q
    assert max(err(U.T@U-I),err(U@ready-M),*(err(U@g-g@U) for g in G))<1e-12
    assert err(U@U@F-F@R)<1e-12
    print('angle/pi',theta/np.pi,'laws 0/2/4',*[law(U@U@f).round(9) for f in (A,B)])
    assert err(law(U@phase[0])-np.array([0,s*s,c*c]))<1e-12
dephased=sum(law(Q@(phase[0]*np.array([t==z for t,e in D]))) for z in T)
print('endpoint dephased 0/2/4',dephased)
assert dephased[0]>1e-8
mixture=sum(law(Q@y) for y in phase)/2
assert err(mixture-np.array([0,.5,.5]))<1e-12
print('same/split dephased 0/2/4',mixture)
# Extra tag fixed by both swaps
def ext(u,v):
    return np.block([[u,np.zeros((27,9))],[np.zeros((9,27)),v]])
V4=np.vstack([M,np.zeros((9,9))])
J4=np.vstack([ready,np.zeros((9,9))])
a4=np.r_[A,np.zeros(9)]
t4=np.r_[np.zeros(27),[.5 if t in T else 0 for t in S]]
W=(np.eye(36)-np.outer(a4-t4,a4-t4))@ext(Q,np.eye(9))
assert err(W.T@W-np.eye(36))<1e-12 and err(W@J4-V4)<1e-12
for g in G:
    g4=ext(g,ready.T@g@ready)
    assert err(g4@W-W@g4)<1e-12
assert err(W@W@a4-t4)<1e-12
print('fourth tag terminal probability',round(float((t4@W@W@a4)**2),10))
assert err(I@ready-M)>.1
bad=Q.copy();bad[:,0]=0
assert err(bad.T@bad-I)>.1
print('wrong first map and broken unitarity rejected')
