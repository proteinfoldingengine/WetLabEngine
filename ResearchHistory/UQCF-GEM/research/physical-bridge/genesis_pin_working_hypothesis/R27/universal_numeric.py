"""Full-space replay for UNIVERSAL.md, no reduced-space imports."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer
import numpy as np
from scipy.linalg import expm
V,S,A,B=[np.array(m,dtype=complex) for m in make_writer()]
P=V@V.conj().T
I=np.eye(27)
v=1/24
h=2*np.sqrt(v*(1-v))
C=1j*(P@A-A@P)/h
E=4*C@C
N=I-E
D=(I-P)@(I-S)@(I-P)
states=[]
for alpha in [1,1j]:
    pair=[(S+alpha*A+sgn*1j*B)@V for sgn in (1,-1)]
    states.append([m@m.conj().T/3 for m in pair])
z,w=[s-t for s,t in states]
tests=[(A,z),(P,z),(A,w),(D,w),(S,z)]
def gaps(U):
    return np.array([np.trace(O@(U@M@U.conj().T-M)).real for O,M in tests])
err=[]
for j in range(128):
    U=expm(-2j*np.pi*j*C/128)
    for O in (A,P,C,S,D):
        err.append(abs(np.trace(O@(U@z@U.conj().T-z))))
    if j==32:
        assert abs(np.trace(A@(U@states[0][0]@U.conj().T-states[0][0])))>0.01
J=np.hstack((A@V/np.sqrt(v),(S+B)@V/np.sqrt(1-v)))
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
T=np.diag([1,-1])
lift=lambda u:J@np.kron(u,np.eye(3))@J.conj().T
basis=[lift(m)/2 for m in (X,Y,T)]+[E]
rates=np.array([[np.trace(1j*(K@O-O@K)@M).real for K in basis] for O,M in tests[:4]])
err.append(abs(abs(np.linalg.det(rates))-625/5997488832))
assert np.linalg.matrix_rank(rates)==4
for m in (np.eye(2),X,-1j*Y,T):
    for sign in [1,-1]:
        U=N+sign*lift(m)
        g=gaps(U)
        err.extend(abs(g[[0,1,2,4]]))
        assert (abs(g[3])<1e-12)==(np.linalg.norm(U-I)<1e-10)
rng=np.random.default_rng(27)
for j in range(256):
    u,_=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
    assert np.linalg.norm(gaps(N+lift(u)))>1e-8
assert max(err)<1e-12
print('PASS 128 blind angles, rank four, eight discrete cases, 256 generic controls, max residual',max(err))
