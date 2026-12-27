"""Bounded deterministic fit at v=3/4, rounded output is only a proposal."""
from probe_splice import charts
from calibration import fixture
import json
import numpy as np
from scipy.optimize import minimize
from mpmath import mp

v=0.75
p,q,z,ratio,l,ya,yb,za,zb,u,piv,H,j,A,sig,e,Q,K=fixture(mp,mp.mpf(v))
B=np.array([[1,q,l,l],[q,1,za,zb],[l,mp.conj(za),1,u],[l,mp.conj(zb),mp.conj(u),1]],complex)
g=np.array([p,z,mp.conj(ya),mp.conj(yb)],complex)
inverse=np.linalg.inv(B)
tau=np.vdot(g,B@g).real-2*float(e)
def obj(x,h):
    a,b,c=x
    T=v*(1-v)
    tan=np.array([-a*g[1]+1j*b,a*g[0]+1j*c])
    size=np.vdot(tan,tan).real/np.vdot(g[:2],g[:2]).real
    out=g.copy()
    out[:2]=((1-size*T*T)*g[:2]+2*T*tan)/(1+size*T*T)
    out[2]*=(1+1j*h*T)/(1-1j*h*T)
    return np.vdot(out,B@out).real-tau,1-np.vdot(out,inverse@out).real

left,right=charts(v)
switch=np.array([-.532549,-.706160,-.519471,0.])
def continue_to(a,b):
    last=a[:3]
    path=[a.tolist()]
    meters=[]
    for i in range(1,64):
        t=i/64
        h=(1-t)*a[3]+t*b[3]
        nominal=(1-t)*a[:3]+t*b[:3]
        target=last+(b[:3]-last)/(65-i)
        sols=[]
        for x0 in (target,nominal,last,b[:3]):
            sol=minimize(lambda x:-obj(x,h)[1]+.15*np.sum((x-target)**2),x0,
                method="SLSQP",bounds=[(-14,14)]*3,
                constraints=[{"type":"eq","fun":lambda x:obj(x,h)[0]}],
                options={"maxiter":96,"ftol":1e-12})
            err,slack=obj(sol.x,h)
            if abs(err)<1e-9 and slack>0:
                sols.append((float(np.linalg.norm(sol.x-target)),sol.x))
        if not sols:
            return path,{"first_failed_knot":i,"h":float(h)}
        last=min(sols,key=lambda x:x[0])[1]
        meters.append(float(obj(last,h)[1]))
        path.append([*last,float(h)])
    path.append(b.tolist())
    return path,{"minimum_sampled_slack":min(meters)}
for label,pair in (("left_to_switch",(left,switch)),("switch_to_left",(switch,left)),("left_to_right",(left,right))):
    path,info=continue_to(*pair)
    print(json.dumps([label,info,[[round(x*1e6) for x in row] for row in path]]))
