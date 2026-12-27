import numpy as np
from scipy.optimize import minimize
from bridge_fit import stable
from mpmath import mp
from calibration import terms,trace
def trial(v,q):
    B,g,_,_,_,_=stable(v)
    mat,g0,_,_=terms(mp)
    mat[2,3],mat[3,2]=mp.mpc(1,8)/9,mp.mpc(1,-8)/9
    B0=np.array(mat.tolist(),complex)
    C=np.linalg.inv(B)
    a=g[2:].copy()
    a[0]*=(1+1j*q)/(1-1j*q)
    S=np.vdot(g[:2],g[:2]).real
    target=(np.vdot(g,B0@g)+np.trace(B0@B0@B0-B@B@B)/3).real
    def dual(x):
        l,m=x
        J=B+m*C
        H=J[:2,:2]+l*np.eye(2)
        if np.linalg.eigvalsh(H)[0]<=0: return -1e4
        u=J[:2,2:]@a
        return (np.vdot(a,J[2:,2:]@a)-np.vdot(u,np.linalg.solve(H,u))).real-l*S-m-target
    opt=minimize(lambda x:-dual(x),[-2.74,1.44],bounds=[(-12,12),(0,12)],method="Nelder-Mead")
    return opt.x,dual(opt.x),dual(np.round(opt.x,3))
for v in [7/8, 29/32,15/16]:
    for q in [-1/2,-1/3,-1/4,-1/5]:
        print(v,q,trial(v,q))
