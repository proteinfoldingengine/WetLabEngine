"""Numerical replay from certified coordinates. No completeness role."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 import finite as cert
import numpy as np
from scipy.optimize import root
def rays(t):
 q,r=t[:2],t[2:]
 a=np.array([[0.,0.],q+r,q,r])
 return np.sqrt([64,3,5])*np.exp(1j*np.c_[np.zeros(4),a])
def links(t):
 Q=rays(t)
 return abs((Q.conj()@Q.T)[np.triu_indices(4,1)])**2
def weights(t):
 Q=rays(t)
 c=np.linalg.svd(Q.T,full_matrices=True)[2][-1].conj()
 assert np.linalg.norm(Q.T@c)<1e-11
 return abs(c)**2
def fit(t,h):
 target=[3844+h,4770,3490,3490,4770,3844+h]
 sol=root(lambda a:(links(a)-target)[[0,1,2,5]],t,tol=1e-12)
 assert max(abs(links(sol.x)-target))<1e-9
 return weights(sol.x)
for box in cert.seen:
 v=np.array([(float(a)+float(b))/(2*cert.B) for a,b in box])
 t=np.angle(v[::2]+1j*v[1::2])
 p=fit(t,0)
 assert max(abs(p-p[[1,0,3,2]]))<1e-12
 assert round(p[0]*1e9) in cert.labels
 h=0.001
 diff=(fit(t,h)-fit(t,-h))/(2*h)
 assert abs(diff[0])>.0003
 print('root',round(p[0],9),'slope',round(diff[0],9))
