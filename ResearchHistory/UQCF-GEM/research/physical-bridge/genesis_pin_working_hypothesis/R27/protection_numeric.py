"""Direct numerical replay on the original token and pointer."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer
import numpy as np
V,S,A,B=[np.array(m,dtype=complex) for m in make_writer()]
P=V@V.conj().T
u,v,w=8/9,1/24,5/72
J=np.hstack([S@V/np.sqrt(u),A@V/np.sqrt(v),B@V/np.sqrt(w)])
I=np.eye(27)
M=P+S
def sector(z):
    return np.trace((J.conj().T@z@J).reshape(3,3,3,3),axis1=1,axis2=3)
sig=sector(M)/6
vals,vec=np.linalg.eigh(sig)
vals[0]=0
cols=[sum(np.sqrt(vals[i])*np.kron(vec[:,i],np.eye(3)[:,(i+j)%3])
          for i in range(3)) for j in range(3)]
W=J@np.column_stack(cols)
state=W@W.conj().T/3
rng=np.random.default_rng(2718)
D=np.diag([1,1j,1])
roles=np.column_stack([np.eye(3),[np.sqrt(u),np.sqrt(v),np.sqrt(w)]])
err=[np.linalg.norm(sector(state)-sig)]
for _ in range(512):
    Q,R=np.linalg.qr(rng.normal(size=(3,3)))
    Q=Q@np.diag(np.sign(np.diag(R)))
    Q[:,0]*=np.linalg.det(Q)
    U=D@Q@D.conj().T
    T=I+J@np.kron(U-np.eye(3),np.eye(3))@J.conj().T
    out=T@state@T.conj().T
    gap=np.trace(M@(state-out))
    assert gap.real>1e-12
    rays=T@J@np.kron(roles,np.eye(3))
    err.extend([abs(gap-np.linalg.norm(sig-sector(out))**2),
                np.linalg.norm(rays.conj().T@rays-np.kron(roles.T@roles,np.eye(3))),
                np.linalg.norm(T.conj().T@T-I)])
assert max(err)<1e-12
print('PASS: 512 rotations, maximum residual',max(err))
