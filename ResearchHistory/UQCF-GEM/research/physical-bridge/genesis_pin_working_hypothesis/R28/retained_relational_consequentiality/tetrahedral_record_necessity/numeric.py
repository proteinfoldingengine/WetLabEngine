"""Numerical cross-check using the frozen original source supplied as an argument."""
import sys
import hashlib
from types import ModuleType
from itertools import permutations
from pathlib import Path
import numpy as np

BLOB = '44dfe458bfb620ca219c2351f4d4c5fc1d133613'
raw = Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob %d\0' % len(raw)+raw).hexdigest()==BLOB
src = ModuleType('frozen_history_algebra')
exec(compile(raw,'history_algebra.py','exec'),src.__dict__)
P = src.tetrahedral_projectors()
k = src.tetrahedral_weight()
I = np.eye(3)
N = [I-p for p in P]
z = np.exp(1j*np.arccos(0.25))
R = np.array([np.sqrt(k)*p for p in P])
U = np.array([(p+z*n)/2 for p,n in zip(P,N)])
tol=1e-11


def same(a,b):
    assert np.max(np.abs(a-b)) < tol


def superop(a):
    return np.kron(a,a.conj())


def applied(ops,x):
    return np.array([m @ x @ m.conj().T for m in ops])


def traceprob(ops,d):
    return np.trace(applied(ops,d),axis1=1,axis2=2).real


def env(ops,d):
    return np.array([[np.trace(m @ d @ n.conj().T) for n in ops] for m in ops])


# Work directly on 9x9 maps, without the Choi coefficients in exact.py.
S = sum(map(superop,R))
same(S,sum(map(superop,U)))
C = np.stack([superop(a).reshape(-1) for a in P+N+[I]],axis=1)
a = np.array([k]*4+[0]*5)
b = np.array([0]*4+[k]*4+[.5])
same(C@a,S.reshape(-1))
same(C@b,S.reshape(-1))
assert np.linalg.matrix_rank(C,tol)==8
_,_,vh=np.linalg.svd(C)
d=(a-b)/np.linalg.norm(a-b)
same(np.abs(vh[-1]@d),1.)
# Reconstruct the unitary change of basis by least squares.
W=np.linalg.lstsq(R.reshape(4,9).T,U.reshape(4,9).T,rcond=None)[0].T
same(W@W.conj().T,np.eye(4))
same(W@R.reshape(4,9),U.reshape(4,9))
same(W,((1-z)*np.eye(4)+(3*z/8)*np.ones((4,4)))/(2*np.sqrt(k)))
print('frozen original',BLOB)
print('9x9 channel equality, rank 8 coefficient system and 4x4 unitary mixing passed')

X={w:src.branch_state(I/3,P,w,k) for w in permutations(range(4),2)}
for i,j,h in permutations(range(4),3):
    x,y=X[j,i],X[h,i]
    d=x-y
    same(traceprob(U,x),np.ones(4)/4)
    same(traceprob(U,y),np.ones(4)/4)
    same(np.sum(abs(traceprob(R,d)))/2,.2)
    g=env(R,d)
    same(W@g@W.conj().T,env(U,d))
    eig,vec=np.linalg.eigh(g)
    same(eig,np.array([-1,0,0,1])*np.sqrt(35)/15)
    # Rotate the four amplitudes into a basis attaining the TV bound.
    Z=(vec.conj().T@R.reshape(4,9)).reshape(4,3,3)
    same(sum(map(superop,Z)),S)
    same(np.sum(abs(traceprob(Z,d)))/2,np.sqrt(35)/15)
    same(sum(applied(U,x)),sum(applied(R,x)))
print('24 ordered comparisons: blind and maximal readouts, same carrier map')
# A separate source-blind control on a maximally mixed register.
controlled=np.zeros((12,12),complex)
for j in range(4):
    controlled[3*j:3*j+3,3*j:3*j+3]=2*U[j]
same(controlled@controlled.conj().T,np.eye(12))
for x in [I/3]+list(X.values()):
    before=np.kron(np.eye(4)/4,x)
    after=controlled@before@controlled.conj().T
    blocks=after.reshape(4,3,4,3)
    same(np.trace(blocks,axis1=1,axis2=3),np.eye(4)/4)
    same(np.trace(blocks,axis1=0,axis2=2),sum(applied(R,x)))
    if np.max(abs(x-I/3))<tol:
        same(after,before)
    else:
        assert np.max(abs(after-before)) > .001
print('13 control inputs: uniform marginal, native carrier map, stationary uniform whole')
print('all numerical residual checks below 1e-11')
