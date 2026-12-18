"""Direct 27-dimensional replay. Requires NumPy, SciPy and SymPy."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer
import numpy as np
from scipy.linalg import expm
V,S,A,B = [np.array(m,dtype=complex) for m in make_writer()]
P = V@V.conj().T
Q = np.eye(27)-P
D = Q@(A+B)@Q
M = A+S/24
L = A-3*S/64
err = []
for a,b in [(1,1),(1,0),(0,1),(1,-2),(2,3)]:
    for s in np.linspace(0,8,31):
        U = expm(-1j*s*(a*P-b*A))
        X,Y = [U@(S+A+sign*1j*B)@V for sign in (1,-1)]
        delta = (X@X.conj().T-Y@Y.conj().T)/3
        gap = lambda E: np.trace(E@delta)
        err.extend([np.linalg.norm(np.trace(delta.reshape(9,3,9,3),axis1=0,axis2=2)),
                    abs(a*gap(P)-b*gap(A))])
        if a==b==1:
            r = np.sqrt(23/24)
            err.extend([abs(gap(M)+gap(D)),abs(gap(L)+5*np.sin(r*s)*(1-np.cos(r*s))/(432*r**3))])
        if a*b==0:
            err.append(abs(gap(L)))
assert max(err)<1e-12
print("155 full-space comparisons passed. Largest residual",max(err))
