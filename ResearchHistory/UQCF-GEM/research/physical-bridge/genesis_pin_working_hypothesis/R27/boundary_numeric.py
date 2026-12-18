"""Full 27-dimensional replay and neighborhood checks using NumPy and SymPy."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer
import numpy as np
V,S,A,B=[np.array(m,dtype=complex) for m in make_writer()]
P=V@V.conj().T
u,v,w=8/9,1/24,5/72
c,h,d=2*v-1,2*np.sqrt(v*(1-v)),2*w*np.sqrt(v/(1-v))
J=np.hstack([A@V/np.sqrt(v),(S+B)@V/np.sqrt(1-v)])
frame=np.hstack([(S+alpha*A+sgn*1j*B)@V for alpha in (1,1j) for sgn in (1,-1)])
err=[]
def test(nx,nz):
    ny=np.sqrt(1-nx**2-nz**2)
    target=np.array([[nz,nx-1j*ny],[nx+1j*ny,-nz]])
    Y=np.array([[0,-1j],[1j,0]])
    m=(np.eye(2)+target@Y)/np.sqrt(2+2*ny)
    U=np.eye(27)+J@np.kron(m-np.eye(2),np.eye(3))@J.conj().T
    out=U@frame
    err.append(np.linalg.norm(out.conj().T@out-frame.conj().T@frame))
    states=[s@s.conj().T/3 for s in np.split(out,4,axis=1)]
    vals=sorted(np.trace(P@s).real for s in states)
    assert min(np.diff(vals))>1e-4
    for s in states:
        token=np.trace(s.reshape(9,3,9,3),axis1=1,axis2=3)
        levels,counts=np.unique(np.round(np.linalg.eigvalsh(token),10),return_counts=True)
        assert min(levels)>0 and sorted(counts)==[1,3,5]
    delta=states[0]-states[1]
    x,y=[np.trace(m@delta).real for m in (P,A)]
    z=np.trace(1j*(P@A-A@P)@delta).real/h
    err.extend([abs(x-d*(c*nz+h*nx)),abs(y-d*nz),abs(z-d*ny)])
for nx in np.linspace(-0.02,0.02,21):
    for nz in np.linspace(0.58,0.62,21):
        test(nx,nz)
assert max(err)<1e-12
print('PASS 441 nearby encodings, maximum residual',max(err))
