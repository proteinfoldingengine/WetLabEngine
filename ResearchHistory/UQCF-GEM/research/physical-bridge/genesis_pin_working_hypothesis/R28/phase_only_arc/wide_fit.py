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

import json
# Exact endpoint functions are evaluated by analytic cancellation in v.
def stable(v):
    B,g,e,sigma=data(v)
    anchor=fixture(mp,mp.mpf(v))
    p,q,z,ratio,l,ya,yb,za,zb,u,piv,H,j,A,sig,e,Q,K=anchor
    G=__import__('calibration').calibration(mp)
    _, kk, _, _, _, tt, _, _, _, _, alpha2, beta,*_=G
    span=beta.real/(-beta.imag)-mp.mpf(1)/8
    kap=mp.mpf(1)/8+mp.mpf(v)*span
    dR=16*span/(1+kap*kap)
    sigma_rate=dR*tt*tt*kk**4*(1-8*alpha2*kap)/(32*piv)
    shift=2*dR*(beta.real+beta.imag/8)/9
    return B,g,np.linalg.inv(B[1:,1:]),float(sigma_rate),float(shift),np.array([A,ratio,0,0],complex)

def surface(k,v,s,root,status):
    B,g,U,rate,shift,c=status
    t=v*(1-v)*root
    D=delta_t(g,k,t,s)
    da=D[1:]
    tail=B[0,1:]@U@da
    m=-2*np.vdot(c,D).real-t*np.vdot(da,U@da).real-(1-v)*root*abs(D[0]-tail)**2/rate
    e=shift+root*(2*np.vdot(D,B@g).real+t*np.vdot(D,B@D).real)
    return e,m

vs=sorted(set([0,1]+[i/1024 for i in range(1,33)]+[i/256 for i in range(9,33)]+[i/64 for i in range(9,64)]))
seeds=[[ -.24,.25,6,-.625],[-1.53,.79,1.07,-3.18],[-.05,-.3,-.2,.3]]
pinned={v:stable(v) for v in vs}
allsol={}
for progression,sv in [(vs,seeds[0]),(vs[::-1],seeds[1]),(vs,seeds[2])]:
    for v in progression:
        data_v=pinned[v]
        def calc(x,r=1):return surface(3,v,x,r,data_v)
        result=minimize(lambda x:-calc(x)[1]+.0003*np.dot(x,x),sv,method='SLSQP',
            bounds=[(-10,10)]*4,
            constraints=[{'type':'eq','fun':lambda x:calc(x)[0]},
                         {'type':'ineq','fun':lambda x:-(calc(x,1.0001)[0]-calc(x,.9999)[0])/.0002-.10}],
            options={'ftol':4e-10,'maxiter':100})
        s=result.x
        err,margin=calc(s)
        if abs(err)<1e-7:
            sv=s
            if v not in allsol or margin>allsol[v][0]:
                allsol[v]=(margin,s)
for v in vs:
    if v not in allsol:
        print('missing',v)
    else:
        margin,a=allsol[v]
        if margin<.03: print('weak',v,margin,a)
missing=[v for v in vs if v not in allsol]
print('minimum knot slack',min(m for m,_ in allsol.values()),'missing',missing)
with open('wide_coeff.json','w') as f:
    json.dump([[round(v*1024),[round(float(z)*1e6) for z in allsol[v][1]]] for v in vs if v in allsol],f)
