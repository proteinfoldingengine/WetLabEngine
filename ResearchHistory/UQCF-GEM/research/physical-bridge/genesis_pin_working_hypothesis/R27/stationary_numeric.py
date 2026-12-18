"""Direct static 27-dimensional checks for STATIONARY.md."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer
import numpy as np
V,S,A,B=[np.array(m,dtype=complex) for m in make_writer()]
P=V@V.conj().T
I=np.eye(27)
u,v,w=8/9,1/24,5/72
h=2*np.sqrt(v*(1-v))
C=1j*(P@A-A@P)/h
E=4*C@C
W=I-2*E
J=np.hstack([A@V/np.sqrt(v),(S+B)@V/np.sqrt(1-v),
             (np.sqrt(w/u)*S-np.sqrt(u/w)*B)@V/np.sqrt(1-v)])
def lift(m):return I+J@(m-np.eye(9))@J.conj().T
states=[(S+alpha*A+sgn*1j*B)@V for alpha in (1,1j) for sgn in (1,-1)]
def rho(M):return M@M.conj().T/3
def push(U,m):return U@m@U.conj().T
rng=np.random.default_rng(2712)
def unitary(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
err=[]
for _ in range(64):
    q=unitary(3)
    R=lift(np.kron(np.eye(3),q))
    enc=np.eye(3,dtype=complex)
    enc[:2,:2]=unitary(2)
    T=lift(np.kron(enc,np.eye(3)))
    for O in (P,A,C):
        err += [np.linalg.norm(push(R,O)-O),np.linalg.norm(push(W,O)-O)]
    for m in states:
        M=T@m
        err += [np.linalg.norm(R@M-M@q),np.linalg.norm(push(R,rho(M))-rho(M))]
        reflected=push(W,rho(M))
        dist=np.linalg.norm(reflected-rho(M),ord='nuc')/2
        err += [abs(dist-np.sqrt(1-(461/621)**2))]
        for O in (P,A,C):
            err.append(abs(np.trace((reflected-rho(M))@O)))
for O in (P,A):
    err.append(np.linalg.norm(push(2*O-I,C)+C))
# Check a preserved spectator explicitly for the identity and distinguish a rotation.
psi=states[0].reshape(-1)/np.sqrt(3)
assert abs(np.vdot(psi,np.kron(R,np.eye(3))@psi))<0.999
err.append(np.linalg.norm(np.kron(I,np.eye(3))@psi-psi))
assert max(err)<1e-12
print('PASS: 64 frames x 4 states; maximum residual',max(err))
print('full-state distance under invisible reflection',np.sqrt(1-(461/621)**2))
