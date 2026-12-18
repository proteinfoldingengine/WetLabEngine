"""Direct full-space replay for selection.md. Requires NumPy, SciPy and SymPy."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer
import numpy as np
from scipy.linalg import expm
V,S,A,B=[np.array(m,dtype=complex) for m in make_writer()]
P=V@V.conj().T
def pair(alpha):
    plus,minus=[(S+np.exp(1j*alpha)*A+sgn*1j*B)@V for sgn in (1,-1)]
    return (plus@plus.conj().T-minus@minus.conj().T)/3
D=pair(0)
def gap(e,x): return np.trace(e@x).real
target=pair(np.pi/2)
err=[abs(gap(P,target)-5/432),abs(gap(A,target))]
err.append(np.linalg.norm(expm(1j*np.pi*A/2)@D@expm(-1j*np.pi*A/2)-target))
T=2*np.pi/np.sqrt(23/24)
bs=[1,-17/6,-1,2,-11/6,35/18]
for s in np.linspace(0,T,129):
    row=[]
    for b in bs:
        U=expm(-1j*s*(P-b*A))
        z=U@D@U.conj().T
        ga,gp=gap(A,z),gap(P,z)
        om=np.sqrt((1-b)**2+4*b*23/24)
        err.extend([abs(gp-b*ga),abs(ga-5*np.sin(om*s)/(432*om)),
                    abs(np.linalg.norm(z)-np.linalg.norm(D))])
        row.append((ga,gp,np.linalg.norm(z-D)))
    err.append(abs(row[0][0]-row[1][0]))
    if s==T:
        assert row[0][2]<1e-12 and row[1][2]>0.01
        print('Original balanced period: signed A, signed P, joint Frobenius residual',row[:2])
assert max(err)<1e-12
print('PASS 774 full-space points, max residual',max(err))
