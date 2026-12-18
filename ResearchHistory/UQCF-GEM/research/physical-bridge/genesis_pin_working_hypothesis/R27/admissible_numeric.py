"""Check two admissibility choices on the same 27-dimensional lift."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer
import numpy as np
V,S,A,B=[np.array(m,dtype=complex) for m in make_writer()]
P=V@V.conj().T
u,v,w=8/9,1/24,5/72
h=2*np.sqrt(v*(1-v))
d=2*w*np.sqrt(v/(1-v))
C=1j*(P@A-A@P)/h
J=np.hstack([A@V/np.sqrt(v),(S+B)@V/np.sqrt(1-v),
             (np.sqrt(w/u)*S-np.sqrt(u/w)*B)@V/np.sqrt(1-v)])
eye=np.eye(27)
def sector(z):
    return np.trace((J.conj().T@z@J).reshape(3,3,3,3),axis1=1,axis2=3)
def lift(U):
    return eye+J@(np.kron(U,np.eye(3))-np.eye(9))@J.conj().T
def norm(m): return np.linalg.norm(m)
p=np.array([np.sqrt(v),np.sqrt(1-v),0])
s=np.array([0,np.sqrt(u),np.sqrt(w)])/np.sqrt(1-v)
b=np.array([0,np.sqrt(w),-np.sqrt(u)])/np.sqrt(1-v)
sig=sector(P+S)/6
vals,vec=np.linalg.eigh(sig)
vals[0]=0
cols=[sum(np.sqrt(vals[i])*np.kron(vec[:,i],np.eye(3)[:,(i+j)%3])
          for i in range(3)) for j in range(3)]
W=J@np.column_stack(cols)
state=W@W.conj().T/3
err=[norm(W.conj().T@W-np.eye(3)),norm(sector(state)-sig)]
U=lift(np.eye(3)-2*np.outer(p-s,p-s)/norm(p-s)**2)
after=U@state@U.conj().T
td=np.linalg.norm(after-state,ord='nuc')/2
err.extend([abs(td-1/3),norm(sector(after)-sig)])
for op in (P,S,A,C):
    err.append(abs(np.trace(op@(after-state))))
rng=np.random.default_rng(27)
for q in (np.array([1,0,0]),b):
    plane=np.linalg.qr(np.column_stack([p,q]))[0]
    for i in range(256):
        R=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
        U=lift(np.eye(3)+plane@(R-np.eye(2))@plane.T)
        after=U@state@U.conj().T
        diff=np.trace((P+S)@(state-after))
        assert diff.real>1e-12
        err.append(abs(diff-norm(sig-sector(after))**2))
assert max(err)<1e-12
print('PASS 512 samples, swap trace distance',td,'max residual',max(err))
