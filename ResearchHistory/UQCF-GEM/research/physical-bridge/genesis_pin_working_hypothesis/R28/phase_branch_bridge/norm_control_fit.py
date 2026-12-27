from bridge_fit import stable
from mpmath import mp
from calibration import terms
import numpy as np
from scipy.optimize import minimize
v=7/8
B,g,*_=stable(v)
X=np.linalg.inv(B)
B0,*_=terms(mp)
B0[2,3],B0[3,2]=mp.mpc(1,8)/9,mp.mpc(1,-8)/9
B0=np.array(B0.tolist(),complex)
target=(np.vdot(g,B0@g)+np.trace(B0@B0@B0-B@B@B)/3).real
a=g[2:].copy()
a[0]*=(3-4j)/5
def round_z(x):
    return np.round(x,4)
def pack(x):
    return np.r_[x[:2]+1j*x[2:],a]
def value(x):
    return np.vdot(pack(x),B@pack(x)).real-target
def slack(x):
    return 1-np.vdot(pack(x),X@pack(x)).real
seed=B[:2,2:]@np.linalg.solve(B[2:,2:],a)
s=np.r_[seed.real,seed.imag]
for sign in [1,-1]:
    r=minimize(lambda x:sign*value(x),s,constraints=[{'type':'ineq','fun':lambda x:slack(x)-.02}],method='SLSQP',options={'maxiter':100})
    z=round_z(r.x)
    print(z, value(z), slack(z))
