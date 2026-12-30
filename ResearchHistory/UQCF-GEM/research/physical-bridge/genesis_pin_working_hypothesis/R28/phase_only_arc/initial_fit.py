from calibration import fixture
from mpmath import mp
from scipy.optimize import brentq, minimize
import numpy as np
mp.dps=32

def data(v):
    p,q,z,ratio,l,ya,yb,za,zb,u,piv,H,j,A,sig,e,Q,K=fixture(mp,mp.mpf(v))
    B=np.array([[1,q,l,l],[q,1,za,zb],[l,mp.conj(za),1,u],[l,mp.conj(zb),mp.conj(u),1]],complex)
    g=np.array([p,z,mp.conj(ya),mp.conj(yb)],complex)
    return B,g,float(2*e),float(sig)

def delta_t(g,k,t,v):
    a,b,c,d=v
    Z=np.array([-a*g[1].real+1j*b,a*g[0].real+1j*c])
    s=np.vdot(Z,Z).real/np.vdot(g[:2],g[:2]).real
    D=np.zeros(4,complex)
    D[:2]=(2*Z-2*t*s*g[:2])/(1+s*t*t)
    j=5-k
    D[j]=g[j]*2j*d/(1-1j*d*t)
    return D

def metrics(k,v,s,t):
    B,g,err,_=samples[v]
    f=v*(1-v)
    t*=f
    D=delta_t(g,k,t,s)
    c=np.linalg.solve(B,g)
    q=2*np.vdot(D,B@g).real+t*np.vdot(D,B@D).real
    slack=-2*np.vdot(c,D).real-t*np.vdot(D,np.linalg.solve(B,D)).real
    return err/f + (t/f)*q, slack

def actual(k, vec, v):
    def fun(t): return metrics(k,v,vec,t)[0]
    if fun(2)>0:
        return 2, fun(2),-2
    t=brentq(fun,0,2)
    return t,fun(t),metrics(k,v,vec,t)[1]

vs=[i/16 for i in range(17)]
sources=[.0000001 if i==0 else .9999999 if i==16 else v for i,v in enumerate(vs)]
samples={v:data(v) for v in sources}
start=np.array([-1/4,-3/5,-4/5,2/5])
for k in [3,2]:
    result=[]
    for v in sources:
        def residual(s): return metrics(k,v,s,1)[0]
        def slack(s): return metrics(k,v,s,1)[2]
        def slope(s): return (metrics(k,v,s,1.0001)[0]-metrics(k,v,s,.9999)[0])/.0002
        def solve(start):
            return minimize(lambda s:np.dot(s,s),start,method='SLSQP',
              constraints=[{'type':'eq','fun':residual},{'type':'ineq','fun':lambda s:slack(s)-.018},{'type':'ineq','fun':lambda s:-slope(s)-.12}],
              options={'ftol':1e-12,'maxiter':100})
        fit=solve(start)
        p=np.around(fit.x,6)
        result.append(p.tolist())
        print(k,v,residual(p),slack(p),slope(p),p)
        start=p
    print(k,result)
