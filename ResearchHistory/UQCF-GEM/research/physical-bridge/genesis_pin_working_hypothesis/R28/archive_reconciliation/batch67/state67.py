from pathlib import Path
import numpy as np
import pandas as pd
root=Path('Tmp/TOE/bridge_dark_sector_proxy_output/bridge_dark_sector_proxy_v4_seed_sweep')
a={}
exec(root.with_suffix('.py').read_text().split('rows = []')[0],a)
def base(x): return a['baseline_acc'](x,1.,.08,.02,6.)[0]
def force(x,s,f,b):
    den=s+f+1e-8
    lam=s/den
    _,mass=a['enclosed_mass'](x,.02,6.,extra_weight=b*(f/den))
    ret=a['radial_acc_from_mass'](x,mass-6.,1.,.08,power=1.)
    return lam[:,None]*base(x)+(1-lam)[:,None]*ret
def step(state,b):
    x,v,s,f=state
    half=v+.005*force(x,s,f,b)
    z=x+.01*half
    u=np.linalg.norm(base(z)-base(x),axis=1)
    slow=.97*s+.03*u
    fast=.75*f+.25*u
    return z,half+.005*force(z,slow,fast,b),slow,fast
orig=a['bridge_acc']
def capture(*args):
    out=orig(*args)
    history.append((args[0],out[1],out[2]))
    return out
a['bridge_acc']=capture
for row in pd.read_csv(root.with_suffix('.csv')).itertuples():
    b=row.beta_bridge
    history=[]
    result=a['run'](b,row.seed)
    assert abs(result['outer_ratio']-row.outer_ratio)<1e-9
    state=(*a['sample_disk'](300,2.,6.,6.,1.,row.seed),np.zeros(300),np.zeros(300))
    for k in range(300):
        state=step(state,b)
        for u,v in zip((state[0],state[2],state[3]),history[k+1]):
            assert np.array_equal(u,v)
    print(b,row.seed,'90000 positions and trace pairs identical')
# Two-output differential check. Each rank contributes a 2 x 2 diagonal block.
def gradient(r,s,f,b,eps):
    rho=np.sqrt(r*r+.08**2)
    B=(6+.02*np.arange(1,301))*r/rho**3
    den=s+f+eps
    q=s/den
    C=np.cumsum(.02*(1+b*f/den))*r/rho**2
    D=B-C
    L=(1-q)*.02*b*r/rho**2
    H=D-L
    return B,(f*H+eps*D)/den**2,(-s*H+eps*L)/den**2
r=np.linspace(.10,.12,300)
for b in (3.2,3.4):
    for eps in (1e-8,0.):
        one=np.ones_like(r)
        B,P,Q=gradient(r,one,one,b,eps)
        B2=gradient(2*r,one,one,b,eps)[0]
        drive=B-B2
        _,R,T=gradient(2*r,.97+.03*drive,.75+.25*drive,b,eps)
        J=P*.75*T-Q*.97*R
        assert np.all(J>0)
        print(b,eps,'min drive, min block determinant, min slope 1, max slope 2',
              np.round([drive.min(),J.min(),min(-Q/P),max(-.75*T/(.97*R))],7))
