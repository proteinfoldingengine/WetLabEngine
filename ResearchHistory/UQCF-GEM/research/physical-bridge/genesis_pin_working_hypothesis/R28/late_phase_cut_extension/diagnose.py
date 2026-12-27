"""Prospective fixed 17-node diagnostic. Not a proof."""
import numpy as np
from scipy.optimize import minimize
from mpmath import mp
from calibration import fixture
import json
mp.dps=50
def data(v):
    p,q,z,ratio,l,ya,yb,za,zb,u,piv,H,j,A,sig,e,Q,K=fixture(mp,mp.mpf(v))
    B=np.array([[1,q,l,l],[q,1,za,zb],[l,mp.conj(za),1,u],[l,mp.conj(zb),mp.conj(u),1]],complex)
    g=np.array([p,z,mp.conj(ya),mp.conj(yb)],complex)
    return B,g,np.vdot(g,B@g).real-2*float(e)
def solve(v):
    B,g,tau=data(v); C=np.linalg.inv(B); a=g[2:].copy(); a[0]*=(3-4j)/5
    s=np.vdot(g[:2],g[:2]).real
    def dual(x):
        l,m=x; J=B+m*C; H=J[:2,:2]+l*np.eye(2)
        if np.linalg.eigvalsh(H)[0]<=1e-8: return -1e4
        u=J[:2,2:]@a
        return (np.vdot(a,J[2:,2:]@a)-np.vdot(u,np.linalg.solve(H,u))).real-l*s-m-tau
    fixed=dual([-2.6,4/3]); sols=[]
    for x0 in ([-2.6,4/3],[-4.24,3.03]):
        opt=minimize(lambda x:-dual(x),x0,bounds=[(-12,12),(0,12)],method="Nelder-Mead",options={"maxiter":150})
        x=np.round(opt.x,3); sols.append((dual(x),list(x)))
    gap,pair=max(sols)
    return [v,fixed,gap,pair]
if __name__=="__main__":
    for k in range(17):
        print(json.dumps(solve(.75+k/128)))
