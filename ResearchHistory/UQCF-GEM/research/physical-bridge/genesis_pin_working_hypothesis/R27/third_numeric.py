"""Full 27-dimensional static checks with NumPy and SymPy."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer
import numpy as np
V,S,A,B=[np.array(m,dtype=complex) for m in make_writer()]
P=V@V.conj().T
u,v,w=8/9,1/24,5/72
r=np.sqrt(1-v)
h=2*r*np.sqrt(v)
C=1j*(P@A-A@P)/h
J=np.hstack([A@V/np.sqrt(v),(S+B)@V/r,(np.sqrt(w/u)*S-np.sqrt(u/w)*B)@V/r])
W=[(S+ph*A+sgn*1j*B)@V for ph in (1,1j) for sgn in (1,-1)]
frame=np.hstack(W)
def vec(m):
    a,b=[np.trace(k.conj().T@m)/3 for k in [J[:,:3],J[:,3:6]]]
    return np.array([2*(a.conjugate()*b).real,2*(a.conjugate()*b).imag,abs(a)**2-abs(b)**2])
data=np.stack([vec(m) for m in W])
errs=[]
def test(U):
    out=(np.eye(27)+J@np.kron(U-np.eye(3),np.eye(3))@J.conj().T)@frame
    errs.append(np.linalg.norm(out.conj().T@out-frame.conj().T@frame))
    vals=np.array([[np.trace(m.conj().T@op@m).real/3 for op in (A,P,C)]
                   for m in np.split(out,4,axis=1)])
    y,p,z=vals.T
    errs.append(max(0,((z[0]-z[1])/2)**2-max(np.minimum(y*(1-y),p*(1-p))[:2])))
    return vals
rng=np.random.default_rng(27)
mx,mz=2*np.sqrt(v)*u/r,v-(u**2+w**2)/r**2
M=np.array([[mz,mx],[mx,-mz]])/np.hypot(mz,mx)
for k in range(256):
    q,_=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
    pair=[]
    for m in (q,q.conj()@M):
        U=np.eye(3,dtype=complex)
        U[:2,:2]=m
        vals=test(U)
        pair.append(vals)
        axes=np.linalg.solve(data[:3],2*vals[:3,:2]-np.linalg.norm(data[:3],axis=1)[:,None])
        axis=np.cross(axes[:,0],axes[:,1])/h
        errs.append(np.max(abs(data@axis/2-vals[:,2])))
    errs.extend([np.max(abs(pair[0][:2,:2]-pair[1][:2,:2])),
                 np.max(abs(pair[0][:2,2]+pair[1][:2,2]))])
free=[test(np.array([[0,np.sqrt(u)/r,np.sqrt(w)/r],
                     [0,g*np.sqrt(w)/r,-g*np.sqrt(u)/r],[1,0,0]])) for g in (1,-1)]
errs.append(np.max(abs(free[0][:,:2]-free[1][:,:2])))
errs.append(np.max(abs(free[0][:,2]+free[1][:,2])))
assert abs(free[0][0,2]-free[0][1,2])>0.49
assert max(errs)<1e-12
print('PASS 256 matched pairs and unrestricted control, max residual',max(errs))
