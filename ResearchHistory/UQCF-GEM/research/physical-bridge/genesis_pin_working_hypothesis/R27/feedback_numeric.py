"""Direct 27-dimensional controls. No fitting or time differencing."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer
import numpy as np
from scipy.linalg import expm
V,S,A,B = [np.array(m,dtype=complex) for m in make_writer()]
P = V@V.conj().T
def lp(z): return -1j*(P@z-z@P)
def la(z): return 1j*(A@z-z@A)
def local(z):
    return np.kron(np.trace(z.reshape(9,3,9,3),axis1=1,axis2=3),np.eye(3)/3)
def rate(z): return la(lp(z)+la(z))
def quad(z):
    f,g = A@V,B@V
    return -(np.trace(f.conj().T@z@g)/(3/72*5/72)).real
err=[]
r=np.sqrt(23/24)
eps=1/8
min_eig=1
bad=0
for k in range(128):
    theta=2*np.pi*k/128
    U=expm(-1j*(P-A)*theta/r)
    plus,minus=[m@m.conj().T/3 for m in (U@(S+A+sgn*1j*B)@V for sgn in (1,-1))]
    z=plus-minus
    X=local(z)
    assert np.linalg.norm(la(X))<1e-12
    # Compare valid controls, erasing the local difference only.
    orig=[(1-eps)*np.eye(27)/27+eps*m for m in [plus,minus]]
    ctrl=[orig[0]-eps*X/2,orig[1]+eps*X/2]
    for m in orig+ctrl:
        min_eig=min(min_eig,np.linalg.eigvalsh(m)[0])
        assert abs(m.trace()-1)<1e-12
    if min(np.linalg.eigvalsh(plus-X/2)[0],np.linalg.eigvalsh(minus+X/2)[0])<-1e-12:
        bad+=1
    zz=ctrl[0]-ctrl[1]
    err += [np.linalg.norm(local(zz)),np.linalg.norm(zz-eps*(z-X)),
            np.linalg.norm(rate(orig[0]-orig[1])-rate(zz)-eps*la(lp(X)))]
    sn,cs=np.sin(theta),np.cos(theta)
    c=np.sqrt(138)*sn/414
    err += [abs(quad(rate(X))-c*(128+10*cs)/69),
            abs(quad(rate(z))-c*(64+20*cs))]
    if k not in [0,64]:
        assert quad(rate(X))*quad(rate(z))>0
assert min_eig>0 and bad==126 and max(err)<1e-12
print('128 checks, minimum eigenvalue',min_eig,'max residual',max(err))
print('unmixed midpoint control invalid',bad)
