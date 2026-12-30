from pathlib import Path
import numpy as np
import pandas as pd
stem=Path('Tmp/TOE/bridge_dark_sector_proxy_output/bridge_dark_sector_proxy_v4_seed_sweep')
a={}
exec(stem.with_suffix('.py').read_text().split('rows = []')[0],a)
runs=pd.read_csv(stem.with_suffix('.csv'))
dt=.01
def norm(x): return np.linalg.norm(x,axis=1)
def base(x): return a['baseline_acc'](x,1.,.08,.02,6.)[0]
def memory(x,prev,s,f,b):
    now=base(x)
    acc,s,f,_,_=a['bridge_acc'](x,now,prev,s,f,.03,.25,b,1e-8,.02,6.,1.,.08)
    return acc,now,s,f
def simple(x,b,w):
    # w replaces both the fast fraction and the second branch coefficient.
    _,mass=a['enclosed_mass'](x,.02,6.,extra_weight=np.full(len(x),b*w))
    ret=a['radial_acc_from_mass'](x,mass-6.,1.,.08,power=1.)
    if np.ndim(w): w=w[:,None]
    return (1-w)*base(x)+w*ret
def features(x,v):
    r=norm(x)
    rank=np.argsort(np.argsort(r))/len(x)
    vr=(x*v).sum(1)/r
    vt=(x[:,0]*v[:,1]-x[:,1]*v[:,0])/r
    return np.stack([np.ones(len(r)),r/(r+2),rank,vr,abs(vr),vt],axis=1)
fit=[]
def evolve(b,seed,law):
    x,v=a['sample_disk'](300,2.,6.,6.,1.,seed)
    prev=base(x)
    s=f=np.zeros(len(x))
    track=[]
    for k in range(301):
        if law=='history':
            acc,prev,s,f=memory(x,prev,s,f,b)
            if seed in (11,22,33) and k:
                fit.append((features(x,half),f/(s+f+1e-8)))
        elif law=='local':
            acc=simple(x,b,np.clip(features(x,v if not k else half)@coef,0.,1.))
        elif law=='clock':
            slow,fast=1-.97**k,1-.75**k
            acc=simple(x,b,fast/(slow+fast)) if k else simple(x,0.,1.)
        else: acc=simple(x,b,law)
        if k:
            v=half+.5*dt*acc
            track.append(norm(x))
        if k==150 and law=='history':
            # At the same x,v,prev, compare the stored state to a zero-state restart.
            reset=memory(x,prev,np.zeros_like(s),np.zeros_like(f),b)[0]
            next_r=lambda u:norm(x+dt*(v+.5*dt*u))
            continued=next_r(acc)
            jump=abs(continued-next_r(reset))
        if k<300:
            half=v+.5*dt*acc
            x=x+dt*half
    if law=='history':

        assert np.array_equal(track[150],continued)
        return np.array(track),jump
    return np.array(track)
ref={}
for row in runs.itertuples():
    key=row.beta_bridge,row.seed
    ref[key],jump=evolve(*key,'history')
    # Record each archived intermediate disk position without changing the force.
    calls=[]
    orig=a['bridge_acc']
    def collect(x,*args):
        calls.append(norm(x))
        return orig(x,*args)
    a['bridge_acc']=collect
    saved=a['run'](*key)
    a['bridge_acc']=orig
    assert abs(row.outer_ratio-saved['outer_ratio'])<1e-9
    assert np.array_equal(ref[key],np.array(calls[1:]))
    print('restart',*key,(jump>1e-10).sum(),jump.max())
train=[k for k in ref if k[1] in (11,22,33)]
test=[k for k in ref if k not in train]
def metrics(keys,law):
    err=np.stack([evolve(*k,law)-ref[k] for k in keys])
    target=np.stack([ref[k] for k in keys])
    rms=lambda x:np.sqrt(np.mean(x*x))
    return np.array([rms(err),rms(err)/rms(target),rms(err[:,-1]),abs(err).max(),rms(np.median(target+err,axis=2)-np.median(target,axis=2))])
coef=np.linalg.lstsq(np.vstack([x for x,y in fit]),np.concatenate([y for x,y in fit]),rcond=None)[0]
print('local coefficients',coef)
grid=np.linspace(0,1,21)
scores=np.array([metrics(train,w)[0] for w in grid])
best=grid[scores.argmin()]
print('training RMSE',scores.round(6))
print('test: trajectory RMSE, relative RMS, endpoint RMSE, max, median-track RMSE')
for w in [0.,.5,best,'local','clock']:
    print(w,metrics(test,w).round(7))
