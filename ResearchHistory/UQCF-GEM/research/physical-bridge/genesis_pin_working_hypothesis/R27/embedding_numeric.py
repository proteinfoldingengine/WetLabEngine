"""Independent direct fit of equal-population triples, plus full-Gram controls."""
import numpy as np
from scipy.optimize import least_squares
scale=np.sqrt([64/72,3/72,5/72])
def triple(x):
    return np.exp(1j*np.array([[0,0,0],[0,*x[:2]],[0,*x[2:]]]))*scale
def gram(V):return V.conj()@V.T
def extend(V):return np.vstack([V,V[1]+V[2]-V[0]])
ref=triple([0,np.pi,np.pi/2,0])
G=gram(ref)
def aligned(x):
    Q=triple(x)
    return Q*np.exp(1j*np.angle(G[0]/gram(Q)[0]))[:,None]
def residual(x):
    g=gram(aligned(x))-G
    return 100*np.r_[g.real.flatten(),g.imag.flatten()]
rng=np.random.default_rng(2720)
out=[]
for _ in range(80):
    f=least_squares(residual,rng.uniform(-np.pi,np.pi,4),gtol=1e-13,xtol=1e-14)
    if np.linalg.norm(f.fun)>1e-10:continue
    V=aligned(f.x)
    if any(np.linalg.norm(V-Z)<1e-6 for Z in out):continue
    out.append(V)
    F=extend(V)
    assert np.max(abs(gram(F)-gram(extend(ref))))<1e-11
    assert np.max(abs(abs(V)**2-scale**2))<1e-14
    print('fourth populations',abs(F[3])**2)
assert len(out)==6
