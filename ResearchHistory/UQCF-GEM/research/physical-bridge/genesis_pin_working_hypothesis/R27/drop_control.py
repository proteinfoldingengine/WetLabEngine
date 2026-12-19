"""Numerical replay, using six unconstrained angles and a direct SVD."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    import drop
import numpy as np
from scipy.optimize import root
target=np.array([3844.,4770,3490,3490,4770,3844])
edges=np.triu_indices(4,1)
def solve(t,h,step):
    weights=np.tile([64.,3,5],(4,1))
    L=target.copy()
    if h<6:L[h]+=step
    else:
        i,j=divmod(h-6,2)
        weights[i,0]-=step
        weights[i,j+1]+=step
    def rays(a):
        return np.sqrt(weights)*np.exp(1j*np.pad(a.reshape(3,2),((1,0),(1,0))))
    def residual(a):
        Q=rays(a)
        return abs((Q.conj()@Q.T)[edges])**2-L
    u=root(residual,t,tol=1e-12).x
    assert max(abs(residual(u)))<1e-8 and max(abs(u-t))<0.01
    M=rays(u).T
    c=np.linalg.svd(M,full_matrices=True)[2][-1].conj()
    assert max(abs(M@c))<1e-11
    return abs(c)**2
err=[]
for box in drop.cert.seen:
    b=np.array([(x+y)/(2*drop.cert.B) for x,y in box])
    q,r=np.angle(b[::2]+1j*b[1::2]).reshape(2,2)
    t=np.r_[q+r,q,r]
    for h,row in enumerate(drop.derivatives(box)):
        step=1e-3 if h<6 else 1e-5
        diff=(solve(t,h,step)-solve(t,h,-step))/(2*step)
        a=np.array([float(v.mid) for v in row])
        err.extend(abs(diff/a-1))
print('derivatives',len(err),'maximum relative discrepancy',max(err))
assert len(err)==896 and max(err)<1e-4
