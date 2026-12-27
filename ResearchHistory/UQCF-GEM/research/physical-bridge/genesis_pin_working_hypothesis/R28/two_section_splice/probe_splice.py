"""Prospectively bounded deterministic affine-splice diagnostic."""
import json
import numpy as np
from scipy.optimize import brentq
from mpmath import mp
from pathlib import Path
from calibration import fixture
mp.dps = 38
ROOT=Path(__file__).parent
RIGHT=np.array(json.loads((ROOT/'coeff.txt').read_text()))/1e6
wide=json.loads((ROOT/'wide_coeff.json').read_text())
KNOTS=np.array([x for x,_ in wide])/1024
LEFT=np.array([a for _,a in wide])/1e6

def charts(v):
    left=np.array([np.interp(v,KNOTS,c) for c in LEFT.T])
    right=np.array([np.interp(v,np.arange(len(RIGHT))/16,c) for c in RIGHT.T])
    return left,right

def model(v):
    p,q,z,ratio,l,ya,yb,za,zb,u,piv,H,j,A,sig,e,Q,K=fixture(mp,mp.mpf(v))
    B=np.array([[1,q,l,l],[q,1,za,zb],[l,mp.conj(za),1,u],[l,mp.conj(zb),mp.conj(u),1]],complex)
    g=np.array([p,z,mp.conj(ya),mp.conj(yb)],complex)
    tau=float(np.vdot(g,B@g).real-2*float(e))
    inv=np.linalg.inv(B)
    def col(r,shape):
        a,b,c,h=shape
        T=v*(1-v)*r
        tang=np.array([-a*g[1]+1j*b,a*g[0]+1j*c])
        n=np.vdot(tang,tang).real / np.vdot(g[:2],g[:2]).real
        out=g.copy()
        out[:2]=((1-n*T*T)*g[:2]+2*T*tang)/(1+n*T*T)
        out[2]*=(1+1j*h*T)/(1-1j*h*T)
        return out
    def point(shape):
        def err(r):
            u=col(r,shape)
            return np.vdot(u,B@u).real-tau
        if err(.5)*err(1.5)>0: return None
        r=brentq(err,.5,1.5,xtol=1e-14)
        u=col(r,shape)
        return [r,1-np.vdot(u,inv@u).real]
    return point

def segment(point,first,last):
    rows=[point(first+(last-first)*k/64) for k in range(65)]
    ok=[x for x in rows if x is not None]
    return [len(ok), min((x[1] for x in ok),default=None), min((x[0] for x in ok),default=None), max((x[0] for x in ok),default=None)]

if __name__=='__main__':
    for k in [48]+[i for i in range(32,53) if i!=48]:
        v=k/64
        left,right=charts(v)
        point=model(v)
        print(json.dumps([k, segment(point,left,right), point(left),point(right)]))
        if k==48:
            center=np.array([-.532549,-.706160,-.519471,0.])
            print(json.dumps(['switch',segment(point,left,center),segment(point,center,right),point(center)]))
