"""Full-space numerical replay of the static bounds, no evolution."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer
import numpy as np
V,S,A,B=[np.array(m,dtype=complex) for m in make_writer()]
P=V@V.conj().T
u,v,w=8/9,1/24,5/72
D=np.sqrt(1-(31/36)**2)
d=2*w*np.sqrt(v/(1-v))
c,h=2*v-1,2*np.sqrt(v*(1-v))
J=np.hstack([A@V/np.sqrt(v),(S+B)@V/np.sqrt(1-v),
    (np.sqrt(w/u)*S-np.sqrt(u/w)*B)@V/np.sqrt(1-v)])
W=[(S+phase*A+sign*1j*B)@V for phase in (1,1j) for sign in (1,-1)]
frame=np.hstack(W)
Y=np.array([[0,-1j],[1j,0]])
def align(H,T):
    return np.linalg.eigh(T)[1]@np.linalg.eigh(H)[1].conj().T
def embed(U):
    return np.eye(27)+J@np.kron(U-np.eye(3),np.eye(3))@J.conj().T
err=[]
def gaps(U):
    out=U@frame
    err.append(np.linalg.norm(out.conj().T@out-frame.conj().T@frame))
    X,Z=out[:,:3],out[:,3:6]
    diff=(X@X.conj().T-Z@Z.conj().T)/3
    return np.trace(P@diff).real,np.trace(A@diff).real
p=np.array([np.sqrt(v),np.sqrt(1-v),0])
project=np.outer(p,p)
a=np.diag([1,0,0])
z=np.array([np.sqrt(v),(u+1j*w)/np.sqrt(1-v),np.sqrt(u*w)*(1-1j)/np.sqrt(1-v)])
Z=np.outer(z,z.conj())-np.outer(z.conj(),z)
Delta=(W[0]@W[0].conj().T-W[1]@W[1].conj().T)/3
for theta in np.linspace(0,2*np.pi,360,endpoint=False):
    nz,nx=np.cos(theta),np.sin(theta)
    T=np.array([[nz,nx],[nx,-nz]])
    R=np.eye(3,dtype=complex)
    R[:2,:2]=align(Y,T)
    U=embed(R)
    x,y=gaps(U)
    err.extend([abs(y-d*nz),abs(x-d*(c*nz+h*nx)),
                np.linalg.norm(U@J[:,6:]-J[:,6:])])
    H=nx*project+nz*a
    x,y=gaps(embed(align(Z,H)))
    eig=np.linalg.eigvalsh(H)
    err.append(abs(nx*x+nz*y-D*(eig[-1]-eig[0])))
    x,y=gaps(align(Delta,nx*P+nz*A))
    eig=np.linalg.eigvalsh(nx*P+nz*A)
    err.append(abs(nx*x+nz*y-D*(eig[-1]-eig[0])))
print('360 restricted boundaries, 360 writer-span and 360 full support tests, max residual',max(err))
assert max(err)<1e-12
