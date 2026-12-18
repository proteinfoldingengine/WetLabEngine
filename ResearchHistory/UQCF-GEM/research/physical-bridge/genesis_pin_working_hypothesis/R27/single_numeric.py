"""Full-space isometric lifts. Run with Python, NumPy and SymPy."""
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
orig=(S+A+1j*B)@V
rho=orig@orig.conj().T/3
q=sector(rho)[:2,:2]
K=np.eye(2)-q/q.trace()
rng=np.random.default_rng(271)
errs=[]
for phase in np.linspace(0,2*np.pi,33):
    U=np.eye(3,dtype=complex)
    U[:2,:2]+=(np.exp(1j*phase)-1)*K
    errs.append(norm(lift(U)@orig-orig))
for k,t in [(0,0),(1,0),(1,5*d)]:
    O=P+S+t*C
    sig=(k*np.eye(3)+sector(O)/3)/(3*k+2)
    vals,vec=np.linalg.eigh(sig)
    # Three columns; each is a single coherent vector, with orthogonal shifts.
    cols=[sum(np.sqrt(max(0,vals[i]))*np.kron(vec[:,i],np.eye(3)[:,(i+j)%3])
              for i in range(3)) for j in range(3)]
    W=J@np.column_stack(cols)
    state=W@W.conj().T/3
    errs.extend([norm(W.conj().T@W-np.eye(3)),norm(sector(state)-sig),
                 norm(np.linalg.eigvalsh(state)-np.linalg.eigvalsh(rho))])
    if t:
        errs.append(abs(np.trace(C@(state-rho))))
    for _ in range(256):
        U=np.eye(3,dtype=complex)
        U[:2,:2]=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
        physical=lift(U)
        after=physical@state@physical.conj().T
        loss=np.trace(O@(state-after))
        assert loss.real>1e-10
        errs.append(abs(loss-(3*k+2)/2*norm(sig-sector(after))**2))
assert max(errs)<1e-12
print('PASS 33 fixed-state checks, 768 response checks. Maximum residual',max(errs))
