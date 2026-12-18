"""Direct full-space replay, independent of reduced coordinate scripts."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer
import numpy as np
from scipy.linalg import expm
V,S,A,B=[np.array(m,dtype=complex) for m in make_writer()]
P=V@V.conj().T
start=[(S+A+1j*sign*B)@V for sign in (1,-1)]
def rho(m): return m@m.conj().T/3
def token(z): return np.trace(z.reshape(9,3,9,3),axis1=1,axis2=3)
def distance(z): return np.abs(np.linalg.eigvalsh(z)).sum()/2
R=rho(start[0])-rho(start[1])
err=[]
for k in range(257):
    theta=k*np.pi/128
    U=expm(-1j*theta*(P-A)/np.sqrt(23/24))
    D=U@R@U.conj().T
    c=np.trace(R@D).real/np.trace(R@R).real
    err.append(abs(c-(1536*np.cos(theta)+5*np.cos(2*theta))/1541))
    for m in start:
        z=rho(U@m)-rho(m)
        d=distance(z)
        err.append(abs(d*d-(1-abs(np.trace(m.conj().T@U@m)/3)**2)))
        assert d*d<=66389429/217790208*(1-c)+1e-12
        if k==128:
            err.extend([distance(token(D)),abs(distance(token(z))-9440/42849)])
        if k==256:
            err.extend([d,np.linalg.norm(U@m-m)])
# Check the dark subspace and spanning condition for unequal coefficients.
for a,b in [(1,-1),(1,2),(0.5,1),(-3,2)]:
    H=a*P-b*A
    n=(5*S-64*B)@V
    assert np.linalg.matrix_rank(np.hstack((n,V,H@V)))==9
    for s in [0.25,1,3,9,45]:
        U=expm(-1j*s*H)
        err.extend([np.linalg.norm(U@n-n),np.linalg.norm(R@n-(80j/27)*V)])
assert max(err)<1e-11
print('PASS 257 balanced phases and 20 unequal checks, max error',max(err))
