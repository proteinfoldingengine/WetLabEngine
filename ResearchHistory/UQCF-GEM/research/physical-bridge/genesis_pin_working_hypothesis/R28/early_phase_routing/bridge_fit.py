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

if __name__ == "__main__":
    import sys
    end=int(sys.argv[1]) if len(sys.argv)>1 else 256
    mode=sys.argv[2] if len(sys.argv)>2 else "positive"
    den=1024
    if mode=="positive":
        old=json.load(open('coeff.txt'))
        first=[-0.1747,-0.0576,3.3657,0.125]
        last=np.array(old[4])/1e6
        path=range(end-2,-1,-2)
        bound=[(-12,12)]*3+[(0.005,12)]
    else:
        old=json.load(open('wide_coeff.json'))
        first=[-.1,-.4891,0,-.125]
        last=np.array(old[-1][1])/1e6
        path=range(898,1025,2)
        bound=[(-14,14)]*3+[(-14,-0.005)]
    initial=end if mode=="positive" else 896
    table={initial:last}
    last_metrics=None
    for i in path:
        v=i/den
        status=stable(v)
        fun=lambda x,r=1:surface(3,v,x,r,status)
        def objective(x):
            dev=np.array(x)-last
            return -fun(x)[1]+0.1*np.dot(dev,dev)+0.0005*np.dot(x,x)
        solutions=[]
        for seed in [last,first]:
            fit=minimize(objective,seed,method='SLSQP',bounds=bound,
                constraints=[{'type':'eq','fun':lambda x:fun(x)[0]},
                  {'type':'ineq','fun':lambda x:-(fun(x,1.0001)[0]-fun(x,.9999)[0])/.0002-.09}],
                options={'ftol':1e-10,'maxiter':100})
            val,slack=fun(fit.x)
            if abs(val)<1e-7:
                solutions.append((objective(fit.x),slack,fit.x))
        if not solutions:
            print("stalled",i,flush=True)
            break
        _,slack,last=min(solutions,key=lambda k:k[0])
        if i%16==0 or slack<.004:
            print(i, round(slack,8), np.round(last,5),flush=True)
        table[i]=last
        last_metrics=slack
    print("last",i,last_metrics,flush=True)
    with open(mode+'_extension.json','w') as f:
        json.dump([[i,[round(float(z)*1e6) for z in x]] for i,x in sorted(table.items())],f)
